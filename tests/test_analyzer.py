"""Unit tests for CV parsing, ATS scoring, and report generation."""

from __future__ import annotations

import io
from docx import Document
import pytest

from src.analyzer import analyze_resume
from src.parser import detect_contact_and_links, detect_sections, extract_bullets, extract_resume_text
from src.report import generate_markdown_report
from src.roles import SAMPLE_CV, resolve_role_profile


def test_resolve_role_profile_exact_and_fuzzy() -> None:
    assert resolve_role_profile("Python Developer") is not None
    assert resolve_role_profile("machine learning intern").name == "AI / ML Engineer"
    assert resolve_role_profile("rag genai developer").name == "Generative AI / LLM Engineer"
    assert resolve_role_profile("devops kubernetes engineer").name == "DevOps / Cloud Engineer"
    assert resolve_role_profile("Underwater Basket Weaver") is None


def test_detect_sections_and_links() -> None:
    sections = detect_sections(SAMPLE_CV)
    assert sections["summary"] is True
    assert sections["skills"] is True
    assert sections["projects"] is True
    assert sections["education"] is True

    links = detect_contact_and_links(SAMPLE_CV)
    assert links["email"] is True
    assert links["phone"] is True
    assert links["github"] is True
    assert links["linkedin"] is True


def test_extract_bullets_parses_accomplishments() -> None:
    bullets = extract_bullets(SAMPLE_CV)
    assert len(bullets) == 4
    assert any("Flask web application" in b for b in bullets)


def test_docx_extraction_round_trip() -> None:
    doc = Document()
    doc.add_paragraph("SUMMARY")
    doc.add_paragraph("Python developer experienced with Flask and SQL.")
    buf = io.BytesIO()
    doc.save(buf)

    text = extract_resume_text("resume.docx", buf.getvalue())
    assert "Python developer" in text
    assert "Flask" in text


def test_unsupported_extension_raises() -> None:
    with pytest.raises(ValueError, match="Unsupported file format"):
        extract_resume_text("resume.png", b"fake-bytes")


def test_analyze_resume_scores_and_identifies_gaps() -> None:
    jd = "Looking for an AI / ML Engineer with Python, PyTorch, Docker, and NLP experience."
    result = analyze_resume(SAMPLE_CV, "AI / ML Engineer", jd)

    assert 0 <= result.overall_score <= 100
    assert "python" in result.matched_skills
    assert "scikit-learn" in result.matched_skills
    assert "pytorch" in result.missing_skills
    assert len(result.weak_bullets) >= 1
    assert len(result.suggestions) >= 1


def test_analyze_resume_skill_boundary_accuracy() -> None:
    cv = "SUMMARY\nFrontend engineer skilled in JavaScript, React, HTML, CSS.\nSKILLS\nJavaScript, React\nPROJECTS\n- Built React dashboard serving 500+ users."
    result = analyze_resume(cv, "Software Engineer (Entry-Level / Intern)")
    # JavaScript must not falsely match "java"
    assert "java" not in result.bonus_skills


def test_analyze_resume_rejects_empty_text() -> None:
    with pytest.raises(ValueError, match="valid resume"):
        analyze_resume("too short", "Python Developer")


def test_markdown_report_contains_key_sections() -> None:
    result = analyze_resume(SAMPLE_CV, "Python Developer")
    md = generate_markdown_report(result, "Python Developer")
    assert "# AI CV Analysis Report" in md
    assert "Overall ATS Match Score" in md
    assert "Prioritized Action Plan" in md
