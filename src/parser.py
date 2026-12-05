"""Resume text extraction (PDF, DOCX, TXT) and structure detection."""

from __future__ import annotations

import io
import re
from pypdf import PdfReader
from docx import Document


SECTION_PATTERNS: dict[str, re.Pattern[str]] = {
    "summary": re.compile(
        r"^\s*(?:professional\s+)?(?:summary|profile|objective|about(?:\s+me)?)\b",
        re.IGNORECASE | re.MULTILINE,
    ),
    "skills": re.compile(
        r"^\s*(?:technical\s+)?(?:skills|core\s+competencies|tech\s+stack|technologies)\b",
        re.IGNORECASE | re.MULTILINE,
    ),
    "experience": re.compile(
        r"^\s*(?:work\s+|professional\s+)?(?:experience|employment|internships?)\b",
        re.IGNORECASE | re.MULTILINE,
    ),
    "projects": re.compile(
        r"^\s*(?:key\s+|academic\s+|personal\s+)?projects?\b",
        re.IGNORECASE | re.MULTILINE,
    ),
    "education": re.compile(
        r"^\s*education(?:al\s+qualifications?)?\b",
        re.IGNORECASE | re.MULTILINE,
    ),
    "certifications": re.compile(
        r"^\s*(?:certifications?|licenses?(?:\s*&\s*certifications?)?|courses?|achievements?)\b",
        re.IGNORECASE | re.MULTILINE,
    ),
}

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?:\+?\d{1,3}[\s.-]?)?(?:\(?\d{3,5}\)?[\s.-]?)?\d{3,5}[\s.-]?\d{4}")
GITHUB_RE = re.compile(r"(?:https?://)?(?:www\.)?github\.com/[A-Za-z0-9_-]+", re.IGNORECASE)
LINKEDIN_RE = re.compile(r"(?:https?://)?(?:www\.)?linkedin\.com/in/[A-Za-z0-9_-]+", re.IGNORECASE)


def _clean_text(raw: str) -> str:
    """Normalize line breaks and excessive spaces while preserving bullets."""
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in raw.splitlines()]
    collapsed: list[str] = []
    previous_blank = False
    for line in lines:
        if not line:
            if not previous_blank:
                collapsed.append("")
            previous_blank = True
        else:
            collapsed.append(line)
            previous_blank = False
    return "\n".join(collapsed).strip()


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract text from an uploaded PDF file."""
    reader = PdfReader(io.BytesIO(file_bytes))
    pages_text = [page.extract_text() or "" for page in reader.pages]
    combined = _clean_text("\n".join(pages_text))
    if not combined:
        raise ValueError(
            "No readable text was found in this PDF. If it is a scanned image PDF, "
            "please export it with selectable text or paste your CV text directly."
        )
    return combined


def extract_text_from_docx(file_bytes: bytes) -> str:
    """Extract paragraph and table text from an uploaded DOCX file."""
    doc = Document(io.BytesIO(file_bytes))
    parts: list[str] = [p.text for p in doc.paragraphs if p.text.strip()]
    for table in doc.tables:
        for row in table.rows:
            row_cells = [cell.text.strip() for cell in row.cells if cell.text.strip()]
            if row_cells:
                parts.append(" | ".join(row_cells))
    combined = _clean_text("\n".join(parts))
    if not combined:
        raise ValueError("The uploaded DOCX file appears to be empty.")
    return combined


def extract_resume_text(filename: str, file_bytes: bytes) -> str:
    """Dispatch text extraction based on file extension."""
    lower = filename.lower()
    if lower.endswith(".pdf"):
        return extract_text_from_pdf(file_bytes)
    if lower.endswith(".docx"):
        return extract_text_from_docx(file_bytes)
    if lower.endswith(".txt") or lower.endswith(".md"):
        return _clean_text(file_bytes.decode("utf-8", errors="ignore"))
    raise ValueError("Unsupported file format. Please upload a PDF, DOCX, or TXT file.")


def detect_sections(text: str) -> dict[str, bool]:
    """Detect presence of standard ATS resume sections."""
    return {name: bool(pattern.search(text)) for name, pattern in SECTION_PATTERNS.items()}


def detect_contact_and_links(text: str) -> dict[str, bool]:
    """Check whether standard contact methods and developer links exist."""
    return {
        "email": bool(EMAIL_RE.search(text)),
        "phone": bool(PHONE_RE.search(text)),
        "github": bool(GITHUB_RE.search(text)),
        "linkedin": bool(LINKEDIN_RE.search(text)),
    }


def extract_bullets(text: str) -> list[str]:
    """Extract bullet points or project/experience accomplishment lines."""
    bullets: list[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if re.match(r"^[-•*▪‣◦]\s+", line) or re.match(r"^\d+[.)]\s+", line):
            cleaned = re.sub(r"^([-•*▪‣◦]|\d+[.)])\s+", "", line).strip()
            if len(cleaned.split()) >= 4:
                bullets.append(cleaned)
    return bullets
