
import pytest

from vera_cv.experience import (
    extract_total_experience,
    calculate_total_months,
)


def test_extract_five_years_experience():
    text = """
    WORK EXPERIENCE

    Data Analyst
    ABC Technologies
    January 2022 - December 2024

    Junior Data Analyst
    XYZ Solutions
    January 2020 - December 2021

    EDUCATION
    B.Tech in Computer Science
    2016 - 2020
    """

    assert extract_total_experience(text) == 5.0


def test_extract_abbreviated_month_names():
    text = """
    WORK EXPERIENCE
    Software Engineer
    Jan 2021 - Dec 2022
    EDUCATION
    """

    assert extract_total_experience(text) == 2.0


def test_extract_experience_with_different_separator():
    text = """
    WORK EXPERIENCE
    Developer
    March 2020 to February 2022
    EDUCATION
    """

    assert extract_total_experience(text) == 2.0


def test_ignore_education_dates():
    text = """
    EDUCATION
    B.Tech
    January 2018 - December 2022
    """

    assert extract_total_experience(text) is None


def test_no_experience_section():
    text = """
    Priya Sharma
    Email: priya@gmail.com
    Python
    SQL
    """

    assert extract_total_experience(text) is None


def test_missing_dates():
    text = """
    WORK EXPERIENCE
    Data Analyst
    ABC Technologies
    EDUCATION
    """

    assert extract_total_experience(text) is None


def test_overlapping_periods_are_not_double_counted():
    periods = [
        (2020 * 12, 2022 * 12 + 11),
        (2021 * 12, 2023 * 12 + 11),
    ]

    assert calculate_total_months(periods) == 48


def test_separate_periods_are_added():
    periods = [
        (2020 * 12, 2020 * 12 + 11),
        (2022 * 12, 2022 * 12 + 11),
    ]

    assert calculate_total_months(periods) == 24


def test_invalid_date_range_is_ignored():
    text = """
    WORK EXPERIENCE
    Developer
    December 2023 - January 2022
    EDUCATION
    """

    assert extract_total_experience(text) is None


def test_invalid_input_type():
    with pytest.raises(TypeError):
        extract_total_experience(None)


def test_empty_resume():
    assert extract_total_experience("") is None
