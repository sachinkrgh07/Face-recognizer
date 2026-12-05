# AI CV Analyzer

An interactive **ATS & Resume Analysis Web App** built with Python, Streamlit, `pypdf`, and `scikit-learn`. Upload your CV (`PDF`, `DOCX`, or `TXT`), enter a target job role and optional job description, and get an instant match score, skill gap breakdown, bullet-point rewrite suggestions, and a downloadable action plan — **100% free with zero paid API keys or external databases**.

## Live Demo

- **Streamlit App:** https://ai-cv-analyser-created-by-sachin.streamlit.app/

---

## Features

- **Multi-Format CV Parsing:** Extracts text cleanly from `PDF` (`pypdf`), `DOCX` (`python-docx`, including tables), and `TXT` files, or direct text paste.
- **Role Benchmark & Custom JD Matching:** Supports 15 modern tech role profiles (*Python Developer, AI / ML Engineer, Generative AI / LLM Engineer, Data Analyst, Data Scientist, Data Engineer, Full-Stack Web Developer, Frontend Developer, Backend Developer, DevOps / Cloud Engineer, Cybersecurity Analyst, QA / Automation Engineer, Mobile App Developer, UI / UX Designer (Tech), Software Engineer Intern*) as well as any custom role + pasted Job Description.
- **Transparent ATS Scoring (0–100):**
  - **40%** Core Skill & Keyword Match (with alias normalization, e.g., `ML` → `machine learning`, `sklearn` → `scikit-learn`)
  - **25%** Job Description Relevance via TF-IDF Cosine Similarity (`scikit-learn`)
  - **20%** Resume Section & Contact/Link Completeness (GitHub, LinkedIn, Email, Phone)
  - **15%** Action-Verb Strength & Quantified Impact Metrics
- **Bullet-Point Upgrade Suggestions:** Flags passive openings (`worked on`, `helped with`) and unquantified bullets, providing concrete STAR-style rewrite templates.
- **1-Click Sample Test & Export:** Built-in **"Load Sample CV & Job"** button and downloadable `.md` improvement report.

---

## Tech Stack

- **Frontend:** Streamlit
- **NLP & Scoring:** Python, `scikit-learn` (TF-IDF + Cosine Similarity), regex-based structure & metric analysis
- **Document Parsing:** `pypdf`, `python-docx`
- **Testing:** `pytest`

---

## Project Structure

```text
Ai-CV-analyser/
├── app.py                  # Streamlit UI & results dashboard
├── requirements.txt        # Deployment dependencies
├── .streamlit/
│   └── config.toml         # Custom Streamlit theme
├── src/
│   ├── __init__.py
│   ├── analyzer.py         # ATS scoring, TF-IDF matching & suggestion engine
│   ├── parser.py           # PDF/DOCX/TXT extraction & section/bullet detection
│   ├── report.py           # Markdown improvement report exporter
│   └── roles.py            # Role skill benchmarks, aliases & sample CV
├── tests/
│   └── test_analyzer.py    # Unit tests
├── LICENSE
└── README.md
```

---

## Run Locally

```bash
git clone https://github.com/sachinkrgh07/Ai-CV-analyser.git
cd Ai-CV-analyser
pip install -r requirements.txt
streamlit run app.py
```

### Run Tests

```bash
pip install pytest
pytest -v
```

---

## Author

**Sachin Kumar**
- GitHub: [sachinkrgh07](https://github.com/sachinkrgh07)
- LinkedIn: [sachinkumar1007](https://www.linkedin.com/in/sachinkumar1007)

---

## License

This project is licensed under the [MIT License](LICENSE).
