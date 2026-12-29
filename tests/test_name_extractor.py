import pytest

from vera_cv.name_extractor import (
    extract_name,
    normalize_name
)


def test_extract_uppercase_name():
    text = "PRIYA SHARMA\nEmail: priya@gmail.com"

    assert extract_name(text) == "Priya Sharma"


def test_extract_title_case_name():
    text = "Rahul Sharma\nEmail: rahul@gmail.com"

    assert extract_name(text) == "Rahul Sharma"


def test_extract_explicitly_labelled_name():
    text = """
    Resume
    Email: rahul@gmail.com
    Name: Rahul Sharma
    """

    assert extract_name(text) == "Rahul Sharma"


def test_extract_name_with_middle_initial():
    text = "PRIYA S. SHARMA\nEmail: priya@gmail.com"

    assert extract_name(text) == "Priya S. Sharma"


def test_extract_hyphenated_name():
    text = "MARY-JANE SHARMA\nEmail: mary@gmail.com"

    assert extract_name(text) == "Mary-Jane Sharma"


def test_ignore_resume_headings():
    text = """
    PROFESSIONAL SUMMARY
    WORK EXPERIENCE
    EDUCATION
    SKILLS
    """

    assert extract_name(text) is None

def test_missing_name():
    text = """
    Email: rahul@gmail.com
    Phone: 9876543210
    Python
    SQL
    Machine Learning
    """

    assert extract_name(text) is None


def test_empty_resume():
    assert extract_name("") is None


def test_whitespace_only_resume():
    assert extract_name("   \n   \n") is None


def test_invalid_input_type():
    with pytest.raises(TypeError):
        extract_name(None)


def test_normalize_name():
    assert normalize_name("  PRIYA SHARMA  ") == "Priya Sharma"