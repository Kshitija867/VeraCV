
from datetime import date

import pytest

from vera_cv.extractor import extract_resume_fields


def test_extract_all_resume_fields():
    text = """
    PRIYA SHARMA

    Email: priya.sharma@gmail.com

    PROFESSIONAL SUMMARY

    Data Analyst with experience in Python,
    SQL and business intelligence.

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

    SKILLS

    Python
    SQL
    Power BI
    Excel
    Machine Learning
    Data Visualization
    """

    result = extract_resume_fields(text)

    assert result == {
        "name": "Priya Sharma",
        "email": "priya.sharma@gmail.com",
        "total_years_experience": 5.0,
        "skills": [
            "Python",
            "SQL",
            "Power BI",
            "Excel",
            "Machine Learning",
            "Data Visualization",
        ],
    }


def test_extract_fields_with_missing_information():
    text = """
    WORK EXPERIENCE

    Developer
    January 2020 - December 2021
    """

    result = extract_resume_fields(text)

    assert result == {
        "name": None,
        "email": None,
        "total_years_experience": 2.0,
        "skills": [],
    }


def test_extract_fields_from_empty_resume():
    result = extract_resume_fields("")

    assert result == {
        "name": None,
        "email": None,
        "total_years_experience": None,
        "skills": [],
    }


def test_extract_fields_with_invalid_input():
    with pytest.raises(TypeError):
        extract_resume_fields(None)


def test_reference_date_is_passed_to_experience_extractor():
    text = """
    WORK EXPERIENCE

    Developer
    January 2022 - Present
    """

    result = extract_resume_fields(
        text,
        reference_date=date(2024, 12, 15),
    )

    assert result["total_years_experience"] == 3.0
