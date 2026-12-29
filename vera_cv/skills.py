
import re


# Canonical skill names and their recognised alternatives.
SKILL_ALIASES = {
    "Python": ["python", "py"],
    "Java": ["java"],
    "C++": ["c++"],
    "C#": ["c#"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript", "ts"],
    "SQL": ["sql"],
    "MySQL": ["mysql"],
    "PostgreSQL": ["postgresql", "postgres"],
    "MongoDB": ["mongodb"],
    "Excel": ["excel", "ms excel", "microsoft excel"],
    "Power BI": ["power bi", "powerbi"],
    "Tableau": ["tableau"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning", "dl"],
    "Artificial Intelligence": ["artificial intelligence", "ai"],
    "Data Science": ["data science"],
    "Data Analysis": ["data analysis", "data analytics"],
    "Data Visualization": ["data visualization"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "PySpark": ["pyspark", "apache spark", "spark"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "AWS": ["aws", "amazon web services"],
    "Microsoft Azure": ["microsoft azure", "azure"],
    "Google Cloud": ["google cloud", "gcp"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes", "k8s"],
    "Git": ["git"],
    "GitHub": ["github"],
    "Linux": ["linux"],
    "HTML": ["html"],
    "CSS": ["css"],
    "React": ["react", "react.js"],
    "Node.js": ["node.js", "nodejs"],
    "Flask": ["flask"],
    "Django": ["django"],
    "REST API": ["rest api", "restful api"],
    "ETL": ["etl"],
    "Apache Airflow": ["apache airflow", "airflow"],
    "Azure Data Factory": ["azure data factory", "adf"],
    "Databricks": ["databricks"],
}


def extract_skills(resume_text: str) -> list[str]:
    """
    Extract recognised technical skills from resume text.

    Matching is case-insensitive. Skills are returned using
    their canonical names, in order of first appearance.
    Duplicate matches are removed.
    """
    if not isinstance(resume_text, str):
        raise TypeError("Resume text must be a string.")

    if not resume_text.strip():
        return []

    matches = []

    for canonical_name, aliases in SKILL_ALIASES.items():
        for alias in aliases:
            # Match complete terms rather than parts of larger words.
            pattern = re.compile(
                r"(?<![A-Za-z0-9_])"
                + re.escape(alias)
                + r"(?![A-Za-z0-9_])",
                re.IGNORECASE,
            )

            for match in pattern.finditer(resume_text):
                matches.append((match.start(), canonical_name))

    # Sort by where each skill first appears in the resume.
    matches.sort(key=lambda item: item[0])

    # Remove duplicate canonical skills while preserving order.
    extracted_skills = []
    seen = set()

    for _, skill in matches:
        if skill not in seen:
            extracted_skills.append(skill)
            seen.add(skill)

    return extracted_skills
