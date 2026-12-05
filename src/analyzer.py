"""Zero-cost NLP and ATS resume analysis engine."""

from __future__ import annotations

import re
from dataclasses import dataclass

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.parser import detect_contact_and_links, detect_sections, extract_bullets
from src.roles import COMMON_TECH_SKILLS, SKILL_ALIASES, resolve_role_profile


STRONG_ACTION_VERBS: frozenset[str] = frozenset({
    "architected",
    "automated",
    "built",
    "created",
    "delivered",
    "deployed",
    "designed",
    "developed",
    "engineered",
    "enhanced",
    "established",
    "implemented",
    "improved",
    "increased",
    "integrated",
    "launched",
    "led",
    "migrated",
    "modeled",
    "optimized",
    "reduced",
    "refactored",
    "resolved",
    "scaled",
    "streamlined",
    "tested",
    "trained",
})

WEAK_PHRASE_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"^(?:responsible\s+for|worked\s+on|helped\s+(?:with|in)|assisted\s+(?:with|in)|tasked\s+with)\b", re.IGNORECASE),
    re.compile(r"^(?:did|made|handled|involved\s+in|participated\s+in)\b", re.IGNORECASE),
)

METRIC_RE = re.compile(r"(?:\b\d+(?:\.\d+)?\s*%|\$\s*\d[\d,]*|\b\d+\s*(?:x|ms|s|sec|mins?|hrs?|hours?|days?|users?|records?|requests?|pages?|models?)\b|\b\d+\+)", re.IGNORECASE)


@dataclass
class AnalysisResult:
    """Structured output from comparing a CV against a target role & JD."""

    overall_score: int
    subscores: dict[str, int]
    matched_skills: list[str]
    missing_skills: list[str]
    bonus_skills: list[str]
    jd_keywords_matched: list[str]
    jd_keywords_missing: list[str]
    detected_sections: dict[str, bool]
    contact_checks: dict[str, bool]
    strong_bullets: list[str]
    weak_bullets: list[dict[str, str]]
    metrics_count: int
    word_count: int
    suggestions: list[dict[str, str]]
    summary_verdict: str
    used_role_benchmark: str


def _normalize_for_matching(text: str) -> str:
    """Lowercase text and expand common tech aliases for fairer skill matching."""
    lowered = text.lower()
    for alias, canonical in SKILL_ALIASES.items():
        pattern = re.compile(rf"(?<![a-z0-9]){re.escape(alias)}(?![a-z0-9])")
        if pattern.search(lowered) and canonical not in lowered:
            lowered += f" {canonical}"
    return lowered


def _contains_skill(normalized_text: str, skill: str) -> bool:
    """Check whether a skill appears as a standalone token or phrase."""
    pattern = re.compile(rf"(?<![a-z0-9]){re.escape(skill.lower())}(?![a-z0-9])")
    return bool(pattern.search(normalized_text))


def _extract_jd_skills(jd_text: str) -> list[str]:
    """Identify known technical skills explicitly requested in a job description."""
    if not jd_text.strip():
        return []
    norm_jd = _normalize_for_matching(jd_text)
    return [skill for skill in COMMON_TECH_SKILLS if _contains_skill(norm_jd, skill)]


def _extract_top_jd_terms(jd_text: str, top_k: int = 12) -> list[str]:
    """Extract high-signal keywords/bigrams from a custom job description using TF-IDF."""
    if len(jd_text.split()) < 8:
        return []
    try:
        vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            max_features=40,
        )
        matrix = vectorizer.fit_transform([jd_text])
        terms = vectorizer.get_feature_names_out()
        scores = matrix.toarray()[0]
        ranked = sorted(zip(terms, scores), key=lambda pair: pair[1], reverse=True)
        cleaned: list[str] = []
        for term, _ in ranked:
            if len(term) > 2 and not term.isdigit():
                cleaned.append(term)
            if len(cleaned) >= top_k:
                break
        return cleaned
    except ValueError:
        return []


def _compute_tfidf_similarity(cv_text: str, target_text: str) -> int:
    """Compute calibrated 0-100 semantic relevance score using TF-IDF cosine similarity."""
    if not target_text.strip():
        return 50
    try:
        vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        tfidf = vectorizer.fit_transform([cv_text, target_text])
        raw_sim = float(cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0])
    except ValueError:
        return 0
    # Raw TF-IDF cosine between a full CV and a concise JD typically peaks around 0.45-0.60.
    calibrated = min(100, int(round((raw_sim / 0.50) * 100)))
    return max(0, calibrated)


def _rewrite_suggestion(bullet: str, role_name: str, missing_skills: list[str]) -> str:
    """Create a concrete STAR/impact rewrite suggestion for a weak bullet point."""
    stripped = re.sub(
        r"^(?:responsible\s+for|worked\s+on|helped\s+(?:with|in)|assisted\s+(?:with|in)|tasked\s+with|did|made|handled|involved\s+in|participated\s+in)\s+",
        "",
        bullet.strip(),
        flags=re.IGNORECASE,
    ).rstrip(".")
    skill_hint = missing_skills[0] if missing_skills else role_name
    return (
        f"Engineered {stripped} using [relevant tool/framework such as {skill_hint}], "
        f"improving [speed / accuracy / reliability] by [X%] (or serving [N+] users/records)."
    )


def _evaluate_bullets(
    bullets: list[str],
    role_name: str,
    missing_skills: list[str],
) -> tuple[list[str], list[dict[str, str]], int]:
    """Classify bullets into strong vs. weak and count quantified metrics."""
    strong: list[str] = []
    weak: list[dict[str, str]] = []
    total_metrics = 0

    for bullet in bullets:
        has_metric = bool(METRIC_RE.search(bullet))
        if has_metric:
            total_metrics += 1

        first_word = re.sub(r"[^a-z]", "", bullet.split()[0].lower()) if bullet.split() else ""
        starts_weak = any(pat.search(bullet) for pat in WEAK_PHRASE_PATTERNS)
        starts_strong = first_word in STRONG_ACTION_VERBS

        reasons: list[str] = []
        if starts_weak:
            reasons.append("Starts with passive phrasing instead of a strong action verb")
        elif not starts_strong:
            reasons.append("Lead with an ownership verb (e.g., Built, Engineered, Automated, Optimized)")

        if not has_metric:
            reasons.append("Missing measurable impact (add numbers, %, latency, or scale)")

        if reasons:
            weak.append({
                "original": bullet,
                "reason": "; ".join(reasons),
                "suggested_rewrite": _rewrite_suggestion(bullet, role_name, missing_skills),
            })
        else:
            strong.append(bullet)

    return strong, weak, total_metrics


def _build_suggestions(
    missing_skills: list[str],
    jd_keywords_missing: list[str],
    sections: dict[str, bool],
    contact: dict[str, bool],
    weak_bullets: list[dict[str, str]],
    metrics_count: int,
    word_count: int,
    bullet_count: int,
) -> list[dict[str, str]]:
    """Generate prioritized actionable changes to maximize shortlisting odds."""
    suggestions: list[dict[str, str]] = []

    if missing_skills:
        top_missing = ", ".join(missing_skills[:6])
        suggestions.append({
            "priority": "High",
            "category": "Skill Gap",
            "title": f"Add missing core skills: {top_missing}",
            "detail": (
                "ATS filters rank resumes heavily on exact skill terms. Include any of these skills "
                "you genuinely know in your Skills section and prove them inside project bullets."
            ),
        })

    if jd_keywords_missing:
        suggestions.append({
            "priority": "High",
            "category": "Job Description Alignment",
            "title": "Mirror key phrases from the job description",
            "detail": (
                f"Terms like {', '.join(jd_keywords_missing[:6])} appear in the target description "
                "but are absent from your CV. Naturally weave relevant ones into your summary and bullets."
            ),
        })

    missing_sections = [sec.title() for sec, present in sections.items() if not present]
    if missing_sections:
        suggestions.append({
            "priority": "High" if any(s in missing_sections for s in ("Skills", "Projects", "Education")) else "Medium",
            "category": "Resume Structure",
            "title": f"Add missing standard sections: {', '.join(missing_sections)}",
            "detail": (
                "Recruiters and ATS parsers expect clear headings (Summary, Technical Skills, "
                "Projects, Experience, Education, Certifications) to categorize your background."
            ),
        })

    missing_links = [name.title() for name in ("github", "linkedin", "email", "phone") if not contact.get(name)]
    if missing_links:
        suggestions.append({
            "priority": "High" if ("Email" in missing_links or "GitHub" in missing_links) else "Medium",
            "category": "Contact & Proof of Work",
            "title": f"Include missing profile details: {', '.join(missing_links)}",
            "detail": (
                "For tech roles, clickable GitHub and LinkedIn links right at the top let hiring "
                "managers verify your projects and code immediately."
            ),
        })

    if bullet_count == 0:
        suggestions.append({
            "priority": "High",
            "category": "Formatting & Readability",
            "title": "Use bullet points for projects and experience",
            "detail": (
                "No bullet points were detected. Convert dense paragraphs into 2–4 concise bullets "
                "per project/role starting with action verbs."
            ),
        })
    elif metrics_count < 2 or weak_bullets:
        suggestions.append({
            "priority": "Medium",
            "category": "Impact & Quantification",
            "title": "Strengthen bullets with metrics and action verbs",
            "detail": (
                f"Found {metrics_count} quantified metric(s) and {len(weak_bullets)} bullet(s) that "
                "can be upgraded. Quantify outcomes (e.g., accuracy %, load time, users, dataset size)."
            ),
        })

    if word_count < 180:
        suggestions.append({
            "priority": "Medium",
            "category": "Content Depth",
            "title": "Expand project and technical details",
            "detail": (
                f"Your CV has ~{word_count} words, which is quite brief. Aim for 350–650 words for "
                "a 1-page resume with clear tech stacks and measurable outcomes."
            ),
        })
    elif word_count > 950:
        suggestions.append({
            "priority": "Low",
            "category": "Conciseness",
            "title": "Trim resume length for faster recruiter scanning",
            "detail": (
                f"Your CV is ~{word_count} words. For early-career roles, tighten descriptions to "
                "fit cleanly within 1 page (or 2 concise pages max)."
            ),
        })

    if not suggestions:
        suggestions.append({
            "priority": "Low",
            "category": "Final Polish",
            "title": "Tailor summary headline and export as clean ATS PDF",
            "detail": "Your structure and keyword coverage look strong—verify links work and tailor the top 2 lines per application.",
        })

    return suggestions


def analyze_resume(cv_text: str, role_name: str, job_description: str = "") -> AnalysisResult:
    """Analyze resume text against a target role and optional job description."""
    cleaned_cv = cv_text.strip()
    if len(cleaned_cv) < 30:
        raise ValueError("Please provide a valid resume (upload a file or paste CV text).")

    cleaned_role = role_name.strip() or "Software Engineer (Entry-Level / Intern)"
    profile = resolve_role_profile(cleaned_role)
    normalized_cv = _normalize_for_matching(cleaned_cv)

    # Combine role core skills + skills explicitly mentioned in custom JD
    jd_skills = _extract_jd_skills(job_description)
    if profile:
        core_pool = list(dict.fromkeys([*profile.core_skills, *jd_skills]))
        nice_pool = [s for s in profile.nice_to_have_skills if s not in core_pool]
        target_text = job_description.strip() or f"{profile.name} {profile.summary} {profile.sample_jd}"
        used_benchmark = profile.name
    else:
        core_pool = jd_skills if jd_skills else list(COMMON_TECH_SKILLS[:10])
        nice_pool = [s for s in COMMON_TECH_SKILLS if s not in core_pool][:8]
        target_text = job_description.strip() or cleaned_role
        used_benchmark = f"Custom Role ({cleaned_role})"

    matched_skills = [s for s in core_pool if _contains_skill(normalized_cv, s)]
    missing_skills = [s for s in core_pool if not _contains_skill(normalized_cv, s)]
    bonus_skills = [s for s in nice_pool if _contains_skill(normalized_cv, s)]

    # Top JD terms comparison when custom JD is provided
    jd_terms = _extract_top_jd_terms(job_description)
    jd_keywords_matched = [t for t in jd_terms if _contains_skill(normalized_cv, t)]
    jd_keywords_missing = [t for t in jd_terms if not _contains_skill(normalized_cv, t)]

    sections = detect_sections(cleaned_cv)
    contact = detect_contact_and_links(cleaned_cv)
    bullets = extract_bullets(cleaned_cv)
    strong_bullets, weak_bullets, metrics_count = _evaluate_bullets(
        bullets, cleaned_role, missing_skills
    )

    # Subscores (each 0-100)
    keyword_score = int(round((len(matched_skills) / max(1, len(core_pool))) * 100))
    semantic_score = _compute_tfidf_similarity(normalized_cv, _normalize_for_matching(target_text))

    section_hits = sum(1 for v in sections.values() if v)
    contact_hits = sum(1 for v in contact.values() if v)
    structure_score = int(round(((section_hits / len(sections)) * 0.65 + (contact_hits / len(contact)) * 0.35) * 100))

    if bullets:
        strong_ratio = len(strong_bullets) / len(bullets)
        metric_bonus = min(1.0, metrics_count / 3.0)
        impact_score = int(round((strong_ratio * 0.60 + metric_bonus * 0.40) * 100))
    else:
        impact_score = 25 if metrics_count > 0 else 15

    overall_score = int(
        round(
            keyword_score * 0.40
            + semantic_score * 0.25
            + structure_score * 0.20
            + impact_score * 0.15
        )
    )
    overall_score = max(0, min(100, overall_score))

    if overall_score >= 80:
        verdict = "Strong Match — Ready to apply with minor targeted tweaks."
    elif overall_score >= 60:
        verdict = "Moderate Match — Good foundation; fill key skill gaps and quantify bullets."
    else:
        verdict = "Needs Improvement — Add missing role skills, standard sections, and impact metrics."

    word_count = len(cleaned_cv.split())
    suggestions = _build_suggestions(
        missing_skills=missing_skills,
        jd_keywords_missing=jd_keywords_missing,
        sections=sections,
        contact=contact,
        weak_bullets=weak_bullets,
        metrics_count=metrics_count,
        word_count=word_count,
        bullet_count=len(bullets),
    )

    return AnalysisResult(
        overall_score=overall_score,
        subscores={
            "keyword_match": keyword_score,
            "semantic_relevance": semantic_score,
            "structure_completeness": structure_score,
            "impact_quality": impact_score,
        },
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        bonus_skills=bonus_skills,
        jd_keywords_matched=jd_keywords_matched,
        jd_keywords_missing=jd_keywords_missing,
        detected_sections=sections,
        contact_checks=contact,
        strong_bullets=strong_bullets,
        weak_bullets=weak_bullets,
        metrics_count=metrics_count,
        word_count=word_count,
        suggestions=suggestions,
        summary_verdict=verdict,
        used_role_benchmark=used_benchmark,
    )
