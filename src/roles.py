"""Role skill benchmarks, alias normalization, and sample inputs."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RoleProfile:
    """Skill benchmark and sample job description for a target job role."""

    name: str
    summary: str
    core_skills: tuple[str, ...]
    nice_to_have_skills: tuple[str, ...]
    sample_jd: str


SKILL_ALIASES: dict[str, str] = {
    "py": "python",
    "js": "javascript",
    "ts": "typescript",
    "ml": "machine learning",
    "dl": "deep learning",
    "nlp": "natural language processing",
    "cv": "computer vision",
    "sklearn": "scikit-learn",
    "scikit learn": "scikit-learn",
    "tf": "tensorflow",
    "postgres": "postgresql",
    "mongo": "mongodb",
    "node": "node.js",
    "nodejs": "node.js",
    "reactjs": "react",
    "nextjs": "next.js",
    "tailwind": "tailwind css",
    "tailwindcss": "tailwind css",
    "rest": "rest api",
    "restful": "rest api",
    "rest apis": "rest api",
    "apis": "api",
    "powerbi": "power bi",
    "k8s": "kubernetes",
    "ci cd": "ci/cd",
    "cicd": "ci/cd",
    "oop": "object-oriented programming",
    "dsa": "data structures",
    "aws lambda": "aws",
    "genai": "generative ai",
    "gen ai": "generative ai",
    "llms": "llm",
    "rag": "retrieval-augmented generation",
    "vector db": "vector database",
    "vectordb": "vector database",
    "hf": "hugging face",
    "gh actions": "github actions",
    "ui/ux": "ui ux",
    "ui/ux design": "ui ux",
    "qa": "quality assurance",
}


COMMON_TECH_SKILLS: tuple[str, ...] = (
    "python",
    "java",
    "c++",
    "c",
    "go",
    "dart",
    "kotlin",
    "swift",
    "javascript",
    "typescript",
    "sql",
    "mysql",
    "postgresql",
    "sqlite",
    "mongodb",
    "redis",
    "html",
    "css",
    "tailwind css",
    "react",
    "next.js",
    "node.js",
    "express",
    "flask",
    "django",
    "fastapi",
    "streamlit",
    "flutter",
    "react native",
    "firebase",
    "rest api",
    "graphql",
    "microservices",
    "git",
    "github",
    "github actions",
    "docker",
    "kubernetes",
    "terraform",
    "ci/cd",
    "linux",
    "bash",
    "aws",
    "azure",
    "gcp",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "keras",
    "machine learning",
    "deep learning",
    "natural language processing",
    "computer vision",
    "llm",
    "generative ai",
    "prompt engineering",
    "retrieval-augmented generation",
    "langchain",
    "hugging face",
    "vector database",
    "data analysis",
    "data visualization",
    "matplotlib",
    "seaborn",
    "plotly",
    "power bi",
    "tableau",
    "excel",
    "statistics",
    "etl",
    "apache spark",
    "airflow",
    "snowflake",
    "kafka",
    "selenium",
    "playwright",
    "postman",
    "pytest",
    "unit testing",
    "api testing",
    "quality assurance",
    "cybersecurity",
    "network security",
    "siem",
    "owasp",
    "vulnerability assessment",
    "incident response",
    "iam",
    "figma",
    "wireframing",
    "prototyping",
    "design systems",
    "user research",
    "accessibility",
    "ui ux",
    "object-oriented programming",
    "data structures",
    "algorithms",
    "agile",
)


ROLE_PROFILES: dict[str, RoleProfile] = {
    "Python Developer": RoleProfile(
        name="Python Developer",
        summary="Backend, automation, and web application development using Python.",
        core_skills=(
            "python",
            "flask",
            "django",
            "fastapi",
            "sql",
            "rest api",
            "git",
            "object-oriented programming",
            "pytest",
            "data structures",
        ),
        nice_to_have_skills=(
            "docker",
            "postgresql",
            "streamlit",
            "aws",
            "ci/cd",
            "linux",
        ),
        sample_jd=(
            "We are looking for a Python Developer to build scalable backend services "
            "and REST APIs using Python, Flask, Django, or FastAPI. Responsibilities "
            "include writing clean object-oriented code, integrating SQL databases "
            "(PostgreSQL/MySQL), writing unit tests with pytest, collaborating via Git "
            "and GitHub, and deploying containerized services with Docker and CI/CD."
        ),
    ),
    "AI / ML Engineer": RoleProfile(
        name="AI / ML Engineer",
        summary="Machine learning, NLP, and end-to-end AI model deployment.",
        core_skills=(
            "python",
            "machine learning",
            "scikit-learn",
            "pandas",
            "numpy",
            "natural language processing",
            "deep learning",
            "sql",
            "git",
            "streamlit",
        ),
        nice_to_have_skills=(
            "pytorch",
            "tensorflow",
            "llm",
            "generative ai",
            "fastapi",
            "docker",
            "aws",
        ),
        sample_jd=(
            "Seeking an AI / ML Engineer proficient in Python, scikit-learn, pandas, "
            "and numpy to develop predictive models and NLP pipelines. Experience with "
            "deep learning frameworks (PyTorch or TensorFlow), LLM integration, "
            "model evaluation, and deploying interactive ML apps using Streamlit or "
            "FastAPI is strongly preferred."
        ),
    ),
    "Generative AI / LLM Engineer": RoleProfile(
        name="Generative AI / LLM Engineer",
        summary="LLM applications, RAG pipelines, prompt engineering, and AI agents.",
        core_skills=(
            "python",
            "generative ai",
            "llm",
            "prompt engineering",
            "retrieval-augmented generation",
            "langchain",
            "vector database",
            "fastapi",
            "rest api",
            "git",
        ),
        nice_to_have_skills=(
            "hugging face",
            "pytorch",
            "streamlit",
            "docker",
            "aws",
            "natural language processing",
        ),
        sample_jd=(
            "Hiring a Generative AI / LLM Engineer to build production RAG systems, "
            "AI assistants, and agent workflows in Python. Must have hands-on skills "
            "with LLMs, prompt engineering, LangChain, vector databases, FastAPI, "
            "REST APIs, Hugging Face models, and deploying apps with Docker or Streamlit."
        ),
    ),
    "Data Analyst": RoleProfile(
        name="Data Analyst",
        summary="Data cleaning, SQL querying, statistical analysis, and dashboards.",
        core_skills=(
            "python",
            "sql",
            "pandas",
            "numpy",
            "excel",
            "data analysis",
            "data visualization",
            "power bi",
            "statistics",
            "matplotlib",
        ),
        nice_to_have_skills=(
            "tableau",
            "seaborn",
            "plotly",
            "mysql",
            "postgresql",
            "git",
        ),
        sample_jd=(
            "Hiring a Data Analyst to extract, clean, and analyze datasets using SQL, "
            "Python (pandas, numpy), and Excel. You will build interactive dashboards "
            "in Power BI or Tableau, apply statistical methods to uncover business "
            "insights, and present clear data visualizations to stakeholders."
        ),
    ),
    "Data Scientist": RoleProfile(
        name="Data Scientist",
        summary="Predictive modeling, experimentation, and statistical storytelling.",
        core_skills=(
            "python",
            "sql",
            "machine learning",
            "statistics",
            "pandas",
            "numpy",
            "scikit-learn",
            "data visualization",
            "matplotlib",
            "git",
        ),
        nice_to_have_skills=(
            "deep learning",
            "natural language processing",
            "seaborn",
            "tensorflow",
            "pytorch",
            "aws",
        ),
        sample_jd=(
            "Looking for a Data Scientist skilled in Python, SQL, statistics, and "
            "machine learning with scikit-learn, pandas, and numpy. Must be able to "
            "perform exploratory data analysis, build and validate predictive models, "
            "and communicate findings using data visualization tools."
        ),
    ),
    "Data Engineer": RoleProfile(
        name="Data Engineer",
        summary="Scalable ETL pipelines, data warehouses, and streaming architectures.",
        core_skills=(
            "python",
            "sql",
            "etl",
            "apache spark",
            "airflow",
            "postgresql",
            "aws",
            "docker",
            "linux",
            "git",
        ),
        nice_to_have_skills=(
            "snowflake",
            "kafka",
            "gcp",
            "azure",
            "ci/cd",
            "pandas",
        ),
        sample_jd=(
            "Seeking a Data Engineer to design and maintain reliable ETL pipelines "
            "using Python, SQL, Apache Spark, and Airflow. Experience with cloud "
            "platforms (AWS/GCP), Snowflake, Kafka streaming, PostgreSQL, Docker, "
            "and Linux automation is highly valued."
        ),
    ),
    "Full-Stack Web Developer": RoleProfile(
        name="Full-Stack Web Developer",
        summary="Frontend interfaces paired with backend APIs and databases.",
        core_skills=(
            "html",
            "css",
            "javascript",
            "react",
            "python",
            "node.js",
            "sql",
            "rest api",
            "git",
            "mongodb",
        ),
        nice_to_have_skills=(
            "typescript",
            "next.js",
            "flask",
            "django",
            "docker",
            "postgresql",
        ),
        sample_jd=(
            "We need a Full-Stack Web Developer experienced with HTML, CSS, "
            "JavaScript, and React on the frontend, plus Python (Flask/Django) or "
            "Node.js on the backend. Strong knowledge of REST APIs, SQL/MongoDB "
            "databases, Git workflows, and responsive UI design is required."
        ),
    ),
    "Frontend Developer": RoleProfile(
        name="Frontend Developer",
        summary="Modern responsive web UIs with React, Next.js, TypeScript, and CSS.",
        core_skills=(
            "html",
            "css",
            "javascript",
            "typescript",
            "react",
            "next.js",
            "tailwind css",
            "rest api",
            "git",
            "accessibility",
        ),
        nice_to_have_skills=(
            "figma",
            "unit testing",
            "github",
            "graphql",
            "node.js",
            "agile",
        ),
        sample_jd=(
            "Looking for a Frontend Developer skilled in HTML, CSS, JavaScript, "
            "TypeScript, React, and Next.js. You will build accessible, responsive "
            "interfaces with Tailwind CSS, integrate REST APIs, collaborate from "
            "Figma designs, and ship tested code using Git and GitHub."
        ),
    ),
    "Backend Developer": RoleProfile(
        name="Backend Developer",
        summary="High-reliability APIs, databases, caching, and distributed services.",
        core_skills=(
            "python",
            "node.js",
            "sql",
            "postgresql",
            "rest api",
            "fastapi",
            "docker",
            "git",
            "linux",
            "unit testing",
        ),
        nice_to_have_skills=(
            "redis",
            "microservices",
            "mongodb",
            "java",
            "go",
            "aws",
            "ci/cd",
        ),
        sample_jd=(
            "Hiring a Backend Developer to architect secure REST APIs and backend "
            "services using Python (FastAPI/Django) or Node.js. Strong experience "
            "with PostgreSQL, Redis caching, microservices, Docker, Linux, "
            "automated testing, and CI/CD pipelines is expected."
        ),
    ),
    "DevOps / Cloud Engineer": RoleProfile(
        name="DevOps / Cloud Engineer",
        summary="CI/CD automation, containers, cloud infrastructure, and IaC.",
        core_skills=(
            "linux",
            "docker",
            "kubernetes",
            "ci/cd",
            "github actions",
            "aws",
            "terraform",
            "python",
            "bash",
            "git",
        ),
        nice_to_have_skills=(
            "azure",
            "gcp",
            "microservices",
            "network security",
            "postgresql",
        ),
        sample_jd=(
            "Seeking a DevOps / Cloud Engineer to automate deployments and manage "
            "cloud infrastructure on AWS using Terraform, Docker, and Kubernetes. "
            "Strong Linux, Bash/Python scripting, GitHub Actions CI/CD, and "
            "cloud security best practices are required."
        ),
    ),
    "Cybersecurity Analyst": RoleProfile(
        name="Cybersecurity Analyst",
        summary="Threat monitoring, vulnerability management, and application security.",
        core_skills=(
            "cybersecurity",
            "network security",
            "linux",
            "python",
            "siem",
            "owasp",
            "vulnerability assessment",
            "incident response",
            "iam",
            "bash",
        ),
        nice_to_have_skills=(
            "aws",
            "docker",
            "git",
            "sql",
            "azure",
        ),
        sample_jd=(
            "Looking for a Cybersecurity Analyst familiar with SIEM monitoring, "
            "vulnerability assessment, OWASP Top 10, network security, IAM, and "
            "incident response. Proficiency in Linux, Python/Bash scripting, and "
            "cloud security fundamentals (AWS/Azure) is strongly desired."
        ),
    ),
    "QA / Automation Engineer": RoleProfile(
        name="QA / Automation Engineer",
        summary="Automated UI/API testing, test frameworks, and release quality.",
        core_skills=(
            "python",
            "pytest",
            "selenium",
            "playwright",
            "api testing",
            "postman",
            "unit testing",
            "sql",
            "ci/cd",
            "git",
        ),
        nice_to_have_skills=(
            "quality assurance",
            "javascript",
            "github actions",
            "docker",
            "agile",
        ),
        sample_jd=(
            "Hiring a QA / Automation Engineer to build end-to-end UI and API test "
            "suites using Python, Pytest, Selenium, or Playwright. Must know REST "
            "API testing with Postman, SQL validation, Git, and integrating tests "
            "into CI/CD pipelines."
        ),
    ),
    "Mobile App Developer": RoleProfile(
        name="Mobile App Developer",
        summary="Cross-platform and native Android/iOS mobile app engineering.",
        core_skills=(
            "flutter",
            "dart",
            "react native",
            "javascript",
            "rest api",
            "firebase",
            "git",
            "ui ux",
            "sqlite",
            "github",
        ),
        nice_to_have_skills=(
            "kotlin",
            "swift",
            "typescript",
            "figma",
            "unit testing",
            "ci/cd",
        ),
        sample_jd=(
            "Seeking a Mobile App Developer experienced in Flutter (Dart) or React "
            "Native, Firebase authentication/storage, local SQLite persistence, and "
            "REST API integration. Familiarity with Kotlin/Swift, Figma handoffs, "
            "and clean mobile UI/UX is a plus."
        ),
    ),
    "UI / UX Designer (Tech)": RoleProfile(
        name="UI / UX Designer (Tech)",
        summary="Product design, Figma prototyping, design systems, and usability.",
        core_skills=(
            "figma",
            "ui ux",
            "wireframing",
            "prototyping",
            "design systems",
            "user research",
            "accessibility",
            "html",
            "css",
            "agile",
        ),
        nice_to_have_skills=(
            "javascript",
            "react",
            "tailwind css",
            "git",
        ),
        sample_jd=(
            "Looking for a UI / UX Designer to create intuitive user flows, "
            "wireframes, interactive prototypes, and scalable design systems in "
            "Figma. Experience with user research, WCAG accessibility standards, "
            "and collaborating with engineers using HTML/CSS basics is preferred."
        ),
    ),
    "Software Engineer (Entry-Level / Intern)": RoleProfile(
        name="Software Engineer (Entry-Level / Intern)",
        summary="Foundational CS skills, coding projects, and collaborative engineering.",
        core_skills=(
            "python",
            "data structures",
            "algorithms",
            "object-oriented programming",
            "sql",
            "git",
            "github",
            "rest api",
            "unit testing",
            "linux",
        ),
        nice_to_have_skills=(
            "java",
            "c++",
            "javascript",
            "flask",
            "docker",
            "agile",
        ),
        sample_jd=(
            "Entry-level Software Engineer / Intern role requiring solid foundations "
            "in data structures, algorithms, and object-oriented programming in Python, "
            "Java, or C++. Familiarity with SQL, Git/GitHub, REST APIs, unit testing, "
            "and collaborative project development is expected."
        ),
    ),
}


SAMPLE_CV = """SACHIN KUMAR
Email: sachin.kumar@example.com | Phone: +91-9876543210
GitHub: https://github.com/sachinkrgh07 | LinkedIn: https://linkedin.com/in/sachinkumar1007

SUMMARY
Computer Science undergraduate focused on Python development, machine learning, and building practical web applications with Flask and Streamlit.

TECHNICAL SKILLS
Languages: Python, SQL, HTML, CSS
Frameworks & Libraries: Flask, Streamlit, Pandas, NumPy, Scikit-learn
Tools: Git, GitHub, MySQL

PROJECTS
Campus Library Desk | Python, Flask, SQLite
- Built a Flask web application to manage book borrowing, returns, and automated fine calculations.
- Worked on database schema design for tracking student loans and due dates.

Smart Store AI | Python, Scikit-learn, Pandas
- Developed a machine learning model to forecast retail store demand and evaluate store locations.
- Helped with data cleaning and feature preparation on historical sales records.

EDUCATION
B.Tech / BCA in Computer Science (Expected 2026)

CERTIFICATIONS
Python Programming Fundamentals
"""


def resolve_role_profile(role_name: str) -> RoleProfile | None:
    """Find the closest RoleProfile by exact or keyword match."""
    cleaned = role_name.strip().lower()
    if not cleaned:
        return None

    for key, profile in ROLE_PROFILES.items():
        if key.lower() == cleaned:
            return profile

    keyword_map: list[tuple[tuple[str, ...], str]] = [
        (("generative ai", "genai", "llm", "rag", "langchain", "prompt"), "Generative AI / LLM Engineer"),
        (("ai", "ml", "machine learning", "nlp", "deep learning"), "AI / ML Engineer"),
        (("data engineer", "etl", "spark", "airflow", "pipeline"), "Data Engineer"),
        (("data analyst", "analyst", "bi", "analytics"), "Data Analyst"),
        (("data scientist", "data science"), "Data Scientist"),
        (("frontend", "front-end", "front end", "react", "next.js"), "Frontend Developer"),
        (("backend", "back-end", "back end"), "Backend Developer"),
        (("full stack", "fullstack", "full-stack", "web"), "Full-Stack Web Developer"),
        (("devops", "cloud", "sre", "kubernetes", "terraform"), "DevOps / Cloud Engineer"),
        (("cyber", "security", "soc", "infosec"), "Cybersecurity Analyst"),
        (("qa", "quality assurance", "test", "selenium", "playwright", "sdet"), "QA / Automation Engineer"),
        (("mobile", "android", "ios", "flutter", "react native"), "Mobile App Developer"),
        (("ui", "ux", "designer", "figma", "product design"), "UI / UX Designer (Tech)"),
        (("intern", "fresher", "entry", "graduate", "software engineer"), "Software Engineer (Entry-Level / Intern)"),
        (("python", "flask", "django", "fastapi"), "Python Developer"),
    ]
    for triggers, target in keyword_map:
        if any(trigger in cleaned for trigger in triggers):
            return ROLE_PROFILES[target]
    return None
