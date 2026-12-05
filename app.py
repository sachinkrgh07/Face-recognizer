"""Streamlit web application for AI CV Analyzer (100% free, local NLP/ATS engine)."""

from __future__ import annotations

import html
import streamlit as st

from src.analyzer import AnalysisResult, analyze_resume
from src.parser import extract_resume_text
from src.report import generate_markdown_report
from src.roles import ROLE_PROFILES, SAMPLE_CV


st.set_page_config(
    page_title="AI CV Analyzer | ATS & Role Match",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)


CUSTOM_CSS = """
<style>
    .chip-wrap {
        display: flex;
        flex-wrap: wrap;
        gap: 0.45rem;
        margin-top: 0.4rem;
        margin-bottom: 0.8rem;
    }
    .chip {
        display: inline-block;
        padding: 0.28rem 0.65rem;
        border-radius: 999px;
        font-size: 0.84rem;
        font-weight: 500;
    }
    .chip-match {
        background-color: rgba(16, 185, 129, 0.16);
        color: #34D399;
        border: 1px solid rgba(16, 185, 129, 0.4);
    }
    .chip-missing {
        background-color: rgba(239, 68, 68, 0.16);
        color: #F87171;
        border: 1px solid rgba(239, 68, 68, 0.4);
    }
    .chip-bonus {
        background-color: rgba(59, 130, 246, 0.16);
        color: #60A5FA;
        border: 1px solid rgba(59, 130, 246, 0.4);
    }
    .score-banner {
        padding: 1.1rem 1.3rem;
        border-radius: 0.75rem;
        background: rgba(30, 41, 59, 0.85);
        border: 1px solid rgba(148, 163, 184, 0.25);
        margin-bottom: 1rem;
    }
</style>
"""


def _render_chips(items: list[str], variant: str, empty_msg: str) -> None:
    """Render skills or keywords as styled HTML pills."""
    if not items:
        st.caption(empty_msg)
        return
    chips_html = "".join(
        f'<span class="chip chip-{variant}">{html.escape(item)}</span>'
        for item in items
    )
    st.markdown(f'<div class="chip-wrap">{chips_html}</div>', unsafe_allow_html=True)


def _render_sidebar() -> None:
    """Render app guide and scoring breakdown in the sidebar."""
    with st.sidebar:
        st.header("AI CV Analyzer")
        st.caption("100% free Python NLP & ATS scoring — no API keys or login required.")

        st.markdown("---")
        st.subheader("How Scoring Works")
        st.markdown(
            "- **40%** Core Skill & Keyword Match\n"
            "- **25%** Job Description Relevance (TF-IDF)\n"
            "- **20%** Resume Structure & Links\n"
            "- **15%** Action Verbs & Quantified Impact"
        )

        st.markdown("---")
        with st.expander("Supported Role Benchmarks"):
            for name, profile in ROLE_PROFILES.items():
                st.markdown(f"**{name}**")
                st.caption(f"Core: {', '.join(profile.core_skills[:6])}...")

        st.markdown("---")
        st.caption("Built with Python, Streamlit, pypdf & scikit-learn by Sachin Kumar.")


def _render_results(result: AnalysisResult, target_role: str) -> None:
    """Display the full interactive analysis dashboard."""
    st.markdown("---")
    st.subheader("Analysis Results")

    score = result.overall_score
    badge_color = "#10B981" if score >= 80 else ("#F59E0B" if score >= 60 else "#EF4444")
    st.markdown(
        f"""
        <div class="score-banner">
            <div style="font-size: 0.9rem; color: #94A3B8;">
                Benchmark: <strong>{html.escape(result.used_role_benchmark)}</strong> &bull;
                Words: <strong>{result.word_count}</strong> &bull;
                Quantified Metrics: <strong>{result.metrics_count}</strong>
            </div>
            <div style="font-size: 2rem; font-weight: 700; color: {badge_color}; margin: 0.25rem 0;">
                ATS Match Score: {score}/100
            </div>
            <div style="font-size: 1rem; color: #E2E8F0;">
                {html.escape(result.summary_verdict)}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress(score / 100)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Skill Match", f"{result.subscores['keyword_match']}%")
    m2.metric("Job Relevance (TF-IDF)", f"{result.subscores['semantic_relevance']}%")
    m3.metric("Structure & Links", f"{result.subscores['structure_completeness']}%")
    m4.metric("Impact & Action Verbs", f"{result.subscores['impact_quality']}%")

    tab_plan, tab_skills, tab_bullets, tab_structure = st.tabs([
        "Action Plan",
        "Skills & Keywords",
        "Bullet & Impact Review",
        "Structure & Export",
    ])

    with tab_plan:
        st.markdown("#### Prioritized Changes to Boost Shortlisting Chances")
        for idx, item in enumerate(result.suggestions, start=1):
            priority = item["priority"]
            icon = "🔴" if priority == "High" else ("🟡" if priority == "Medium" else "🟢")
            with st.container(border=True):
                st.markdown(f"**{idx}. {icon} [{priority} Priority] {item['title']}** — *{item['category']}*")
                st.write(item["detail"])

    with tab_skills:
        col_left, col_right = st.columns(2)
        with col_left:
            st.markdown(f"#### Matched Core Skills ({len(result.matched_skills)})")
            _render_chips(result.matched_skills, "match", "No core skills matched yet.")

            st.markdown(f"#### Bonus / Nice-to-Have Skills ({len(result.bonus_skills)})")
            _render_chips(result.bonus_skills, "bonus", "No bonus skills detected for this role.")

        with col_right:
            st.markdown(f"#### Missing Core Skills ({len(result.missing_skills)})")
            _render_chips(result.missing_skills, "missing", "Great! All benchmark core skills are covered.")

            if result.jd_keywords_matched or result.jd_keywords_missing:
                st.markdown("#### Custom Job Description Keywords")
                st.caption("Matched from your pasted JD:")
                _render_chips(result.jd_keywords_matched, "match", "None matched.")
                st.caption("Missing from your pasted JD:")
                _render_chips(result.jd_keywords_missing, "missing", "None missing.")

    with tab_bullets:
        st.markdown("#### Bullet-Point Quality & Rewrite Suggestions")
        if not result.weak_bullets and not result.strong_bullets:
            st.info(
                "No bullet points starting with `-` or `•` were detected. "
                "Add 2–4 concise bullet points under each project and experience entry."
            )
        else:
            if result.weak_bullets:
                st.warning(f"Found {len(result.weak_bullets)} bullet(s) that can be strengthened:")
                for idx, wb in enumerate(result.weak_bullets, start=1):
                    with st.expander(f"Bullet #{idx}: {wb['original'][:80]}...", expanded=(idx <= 2)):
                        st.markdown(f"**Original:** {wb['original']}")
                        st.markdown(f"**Why to improve:** {wb['reason']}")
                        st.markdown(f"**Suggested template:** `{wb['suggested_rewrite']}`")

            if result.strong_bullets:
                st.success(f"{len(result.strong_bullets)} strong action + metric bullet(s) detected:")
                for bullet in result.strong_bullets:
                    st.markdown(f"- {bullet}")

    with tab_structure:
        s_col, c_col = st.columns(2)
        with s_col:
            st.markdown("#### Standard ATS Sections")
            for section, present in result.detected_sections.items():
                st.markdown(f"{'✅' if present else '❌'} **{section.title()}**")

        with c_col:
            st.markdown("#### Contact & Portfolio Links")
            for field, present in result.contact_checks.items():
                st.markdown(f"{'✅' if present else '❌'} **{field.title()}**")

        st.markdown("---")
        report_md = generate_markdown_report(result, target_role)
        st.download_button(
            label="Download Improvement Report (.md)",
            data=report_md,
            file_name="cv_analysis_report.md",
            mime="text/markdown",
            use_container_width=True,
        )


def _load_sample_data() -> None:
    """Populate session state with sample CV and AI/ML Engineer JD before rerun."""
    st.session_state["cv_text"] = SAMPLE_CV
    st.session_state["selected_preset"] = "AI / ML Engineer"
    st.session_state["jd_text"] = ROLE_PROFILES["AI / ML Engineer"].sample_jd


def _fill_sample_jd() -> None:
    """Populate jd_text for the currently selected role preset before rerun."""
    preset = st.session_state.get("selected_preset", "Python Developer")
    if preset in ROLE_PROFILES:
        st.session_state["jd_text"] = ROLE_PROFILES[preset].sample_jd


def main() -> None:
    """Entry point for the Streamlit CV Analyzer UI."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    _render_sidebar()

    if "cv_text" not in st.session_state:
        st.session_state["cv_text"] = ""
    if "jd_text" not in st.session_state:
        st.session_state["jd_text"] = ""
    if "selected_preset" not in st.session_state:
        st.session_state["selected_preset"] = "Python Developer"

    st.title("AI CV Analyzer")
    st.markdown(
        "Upload your resume and enter your target job role to get an instant **ATS match score**, "
        "**skill gap breakdown**, and **actionable rewrite suggestions**."
    )

    sample_col, _ = st.columns([1, 3])
    sample_col.button(
        "Load Sample CV & Job",
        use_container_width=True,
        on_click=_load_sample_data,
    )

    left_col, right_col = st.columns(2)

    with left_col:
        st.subheader("1. Your CV / Resume")
        uploaded = st.file_uploader(
            "Upload CV (PDF, DOCX, or TXT)",
            type=["pdf", "docx", "txt"],
            help="Text is processed in memory and never stored.",
        )
        if uploaded is not None:
            file_token = f"{uploaded.name}:{uploaded.size}"
            if st.session_state.get("last_uploaded_token") != file_token:
                try:
                    extracted = extract_resume_text(uploaded.name, uploaded.getvalue())
                    st.session_state["cv_text"] = extracted
                    st.session_state["last_uploaded_token"] = file_token
                    st.success(f"Extracted {len(extracted.split())} words from {uploaded.name}.")
                except ValueError as err:
                    st.error(str(err))

        cv_input = st.text_area(
            "Or paste / review extracted CV text",
            key="cv_text",
            height=290,
            placeholder="Paste your resume text here or upload a file above...",
        )

    with right_col:
        st.subheader("2. Target Job Role & Description")
        role_options = [*ROLE_PROFILES.keys(), "Custom Role"]
        preset_choice = st.selectbox(
            "Select Target Role",
            options=role_options,
            key="selected_preset",
        )
        custom_role = ""
        if preset_choice == "Custom Role":
            custom_role = st.text_input(
                "Enter Custom Job Role",
                placeholder="e.g., Backend Engineer, Cloud Intern, QA Automation",
            )
        target_role = custom_role.strip() if preset_choice == "Custom Role" else preset_choice

        jd_input = st.text_area(
            "Paste Job Description (optional — uses role benchmark if blank)",
            key="jd_text",
            height=215,
            placeholder="Paste the job posting responsibilities and required skills here for tighter matching...",
        )
        if preset_choice != "Custom Role":
            st.button("Fill Sample Job Description", on_click=_fill_sample_jd)

    analyze_clicked = st.button("Analyze CV & Generate Suggestions", type="primary", use_container_width=True)

    if analyze_clicked:
        try:
            result = analyze_resume(cv_input, target_role, jd_input)
            st.session_state["last_result"] = result
            st.session_state["last_role"] = target_role or "Target Role"
        except ValueError as err:
            st.error(str(err))
            return

    if "last_result" in st.session_state:
        _render_results(st.session_state["last_result"], st.session_state["last_role"])


if __name__ == "__main__":
    main()
