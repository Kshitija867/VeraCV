
from datetime import date

from vera_cv.email_extractor import extract_email
from vera_cv.experience import extract_total_experience
from vera_cv.name_extractor import extract_name
from vera_cv.skills import extract_skills


def extract_resume_fields(
    resume_text: str,
    reference_date: date | None = None,
) -> dict:
    """
    Extract structured information from plain-text resume content.

    Returns:
        A dictionary containing:
        - name
        - email
        - total_years_experience
        - skills
    """
    if not isinstance(resume_text, str):
        raise TypeError("Resume text must be a string.")

    return {
        "name": extract_name(resume_text),
        "email": extract_email(resume_text),
        "total_years_experience": extract_total_experience(
            resume_text,
            reference_date=reference_date,
        ),
        "skills": extract_skills(resume_text),
    }
