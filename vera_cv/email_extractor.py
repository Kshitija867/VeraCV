import re


# Pattern for identifying common email address formats
EMAIL_PATTERN = re.compile(
    r"(?<![\w.+-])[\w.+-]+@[\w-]+(?:\.[\w-]+)+(?![\w-])"
)


def extract_email(resume_text: str) -> str | None:
    """
    Extract an email address from resume text.

    Returns:
        A single email address if exactly one unique address is found.
        None if no email is found or multiple different addresses exist.
    """

    if not isinstance(resume_text, str):
        raise TypeError("Resume text must be a string.")

    matches = EMAIL_PATTERN.findall(resume_text)

    # Remove duplicates while preserving their original order
    unique_emails = list(dict.fromkeys(
        email.lower() for email in matches
    ))

    if len(unique_emails) == 1:
        return unique_emails[0]

    # Avoid guessing when multiple different addresses are present
    return None