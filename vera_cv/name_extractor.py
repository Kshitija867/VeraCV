
import re

IGNORED_HEADINGS = {
    "resume",
    "curriculum vitae",
    "professional summary",
    "summary",
    "career objective",
    "objective",
    "contact information",
    "personal information",
    "work experience",
    "professional experience",
    "employment history",
    "education",
    "skills",
    "technical skills",
    "projects",
    "certifications",
    "achievements",
    "references",
}

# Common technical terms and job-related phrases that
# should not be mistaken for a person's name.
IGNORED_NAME_CANDIDATES = {
    "machine learning",
    "deep learning",
    "data science",
    "data analyst",
    "data engineer",
    "software engineer",
    "python developer",
    "web developer",
    "cloud computing",
    "artificial intelligence",
    "data visualization",
    "business intelligence",
    "project management",
    "computer science",
}

NAME_PATTERN = re.compile(
    r"[^\W\d_]+(?:[-'’][^\W\d_]+)*\.?"
    r"(?:\s+[^\W\d_]+(?:[-'’][^\W\d_]+)*\.?){1,3}",
    re.UNICODE
)


def normalize_name(name: str) -> str:
    return name.strip().title()


def is_plausible_name(candidate: str) -> bool:
    """
    Check whether a candidate line looks like a person's name.
    """
    cleaned = candidate.strip(" \t:-")
    normalized = cleaned.lower().rstrip(".")

    if normalized in IGNORED_HEADINGS:
        return False

    if normalized in IGNORED_NAME_CANDIDATES:
        return False

    if not NAME_PATTERN.fullmatch(cleaned):
        return False

    return True


def extract_name(resume_text: str) -> str | None:
    """
    Extract a candidate's name from plain-text resume content.

    Strategy:
    1. Check for an explicitly labelled Name field.
    2. Otherwise inspect the first eight non-empty lines.
    3. Ignore common resume headings and technical phrases.
    4. Return the first plausible name-like line.
    """
    if not isinstance(resume_text, str):
        raise TypeError("Resume text must be a string.")

    lines = [
        line.strip()
        for line in resume_text.splitlines()
        if line.strip()
    ]

    if not lines:
        return None

    # First, look for an explicitly labelled name.
    for line in lines:
        labelled_match = re.match(
            r"^name\s*:\s*(.+)$",
            line,
            re.IGNORECASE
        )

        if labelled_match:
            candidate = labelled_match.group(1).strip()

            if is_plausible_name(candidate):
                return normalize_name(candidate)

    # Otherwise, inspect the beginning of the resume.
    for line in lines[:8]:
        candidate = line.strip(" \t:-")

        if (
            "@" in candidate
            or re.search(r"\d", candidate)
            or ":" in candidate
            or "://" in candidate
        ):
            continue

        if is_plausible_name(candidate):
            return normalize_name(candidate)

    return None
