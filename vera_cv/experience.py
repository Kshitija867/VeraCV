import re


MONTHS = {
    "jan": 1,
    "feb": 2,
    "mar": 3,
    "apr": 4,
    "may": 5,
    "jun": 6,
    "jul": 7,
    "aug": 8,
    "sep": 9,
    "oct": 10,
    "nov": 11,
    "dec": 12,
}

# Sections where employment information may appear.
EXPERIENCE_HEADINGS = {
    "work experience",
    "professional experience",
    "employment history",
    "work history",
    "experience",
}

# Sections that normally mark the end of employment history.
STOP_HEADINGS = {
    "education",
    "academic background",
    "skills",
    "technical skills",
    "projects",
    "certifications",
    "achievements",
    "references",
    "interests",
}

MONTH_PATTERN = (
    r"(?:January|Jan|February|Feb|March|Mar|April|Apr|May|"
    r"June|Jun|July|Jul|August|Aug|September|Sep|Sept|"
    r"October|Oct|November|Nov|December|Dec)"
)

DATE_RANGE_PATTERN = re.compile(
    rf"\b(?P<start_month>{MONTH_PATTERN})\.?\s+"
    rf"(?P<start_year>\d{{4}})\s*"
    rf"(?:-|–|—|\bto\b)\s*"
    rf"(?P<end_month>{MONTH_PATTERN})\.?\s+"
    rf"(?P<end_year>\d{{4}})\b",
    re.IGNORECASE,
)


def month_number(month_name: str) -> int:
    """Convert a month name or abbreviation into its month number."""
    return MONTHS[month_name[:3].lower()]


def extract_date_ranges(resume_text: str) -> list[tuple[int, int]]:
    """
    Find employment date ranges inside the work experience section.

    Each date is represented as an integer:
    year * 12 + month - 1.
    """
    lines = resume_text.splitlines()
    inside_experience = False
    periods = []

    for line in lines:
        cleaned_line = line.strip().strip(":").lower()

        if cleaned_line in EXPERIENCE_HEADINGS:
            inside_experience = True
            continue

        if cleaned_line in STOP_HEADINGS:
            inside_experience = False
            continue

        if not inside_experience:
            continue

        match = DATE_RANGE_PATTERN.search(line)

        if not match:
            continue

        start_year = int(match.group("start_year"))
        end_year = int(match.group("end_year"))

        start_month = month_number(match.group("start_month"))
        end_month = month_number(match.group("end_month"))

        start = start_year * 12 + start_month - 1
        end = end_year * 12 + end_month - 1

        # Ignore invalid ranges where the end comes before the start.
        if end >= start:
            periods.append((start, end))

    return periods


def calculate_total_months(
    periods: list[tuple[int, int]]
) -> int:
    """
    Calculate unique employment months without double-counting
    overlapping employment periods.
    """
    if not periods:
        return 0

    periods = sorted(periods)

    merged_periods = []
    current_start, current_end = periods[0]

    for start, end in periods[1:]:
        if start <= current_end + 1:
            current_end = max(current_end, end)
        else:
            merged_periods.append((current_start, current_end))
            current_start, current_end = start, end

    merged_periods.append((current_start, current_end))

    total_months = sum(
        end - start + 1
        for start, end in merged_periods
    )

    return total_months


def extract_total_experience(resume_text: str) -> float | None:
    """
    Extract total professional experience in years.

    Returns:
        Total experience rounded to two decimal places.
        None if no valid employment date ranges are found.
    """
    if not isinstance(resume_text, str):
        raise TypeError("Resume text must be a string.")

    periods = extract_date_ranges(resume_text)

    if not periods:
        return None

    total_months = calculate_total_months(periods)

    return round(total_months / 12, 2)
