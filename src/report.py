"""Generate downloadable Markdown action plans from an AnalysisResult."""

from __future__ import annotations

from src.analyzer import AnalysisResult


def generate_markdown_report(result: AnalysisResult, role_name: str) -> str:
    """Format analysis results and improvement suggestions as Markdown."""
    lines: list[str] = [
        f"# AI CV Analysis Report — {role_name}",
        "",
        f"**Overall ATS Match Score:** {result.overall_score}/100",
        f"**Verdict:** {result.summary_verdict}",
        f"**Benchmark Used:** {result.used_role_benchmark}",
        "",
        "## Score Breakdown",
        f"- **Keyword & Skill Match:** {result.subscores['keyword_match']}/100",
        f"- **Job Relevance (TF-IDF):** {result.subscores['semantic_relevance']}/100",
        f"- **Structure & Links:** {result.subscores['structure_completeness']}/100",
        f"- **Impact & Action Verbs:** {result.subscores['impact_quality']}/100",
        "",
        "## Skills Check",
        f"- **Matched Core Skills ({len(result.matched_skills)}):** {', '.join(result.matched_skills) or 'None'}",
        f"- **Missing Core Skills ({len(result.missing_skills)}):** {', '.join(result.missing_skills) or 'None'}",
        f"- **Bonus Skills Found ({len(result.bonus_skills)}):** {', '.join(result.bonus_skills) or 'None'}",
        "",
        "## Prioritized Action Plan",
    ]

    for idx, item in enumerate(result.suggestions, start=1):
        lines.append(f"{idx}. **[{item['priority']}] {item['title']}** ({item['category']})")
        lines.append(f"   - {item['detail']}")

    if result.weak_bullets:
        lines.extend(["", "## Bullet-Point Rewrite Suggestions"])
        for idx, wb in enumerate(result.weak_bullets, start=1):
            lines.append(f"{idx}. **Original:** {wb['original']}")
            lines.append(f"   - *Issue:* {wb['reason']}")
            lines.append(f"   - *Suggested Rewrite:* {wb['suggested_rewrite']}")

    lines.append("")
    return "\n".join(lines)
