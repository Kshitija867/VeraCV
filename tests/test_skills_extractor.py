
import pytest

from vera_cv.skills import extract_skills


def test_extract_basic_skills():
    text = "Python, SQL, Power BI and Excel"

    assert extract_skills(text) == [
        "Python",
        "SQL",
        "Power BI",
        "Excel",
    ]


def test_extract_skills_case_insensitive():
    text = "PYTHON, python, SQL"

    assert extract_skills(text) == [
        "Python",
        "SQL",
    ]


def test_extract_machine_learning_alias():
    text = "Experienced in ML and Deep Learning"

    assert extract_skills(text) == [
        "Machine Learning",
        "Deep Learning",
    ]


def test_extract_cloud_skills():
    text = "Worked with AWS, Azure and Google Cloud"

    assert extract_skills(text) == [
        "AWS",
        "Microsoft Azure",
        "Google Cloud",
    ]


def test_extract_skills_without_duplicates():
    text = "Python, SQL, Python and SQL"

    assert extract_skills(text) == [
        "Python",
        "SQL",
    ]


def test_extract_skills_in_order_of_appearance():
    text = "SQL, Python, Excel, Machine Learning"

    assert extract_skills(text) == [
        "SQL",
        "Python",
        "Excel",
        "Machine Learning",
    ]


def test_avoid_partial_java_match():
    text = "JavaScript and Java"

    assert extract_skills(text) == [
        "JavaScript",
        "Java",
    ]


def test_extract_skills_from_full_resume():
    text = """
    Priya Sharma

    Data Analyst with experience in Python,
    SQL and business intelligence.

    SKILLS

    Python
    SQL
    Power BI
    Excel
    Machine Learning
    Data Visualization
    """

    assert extract_skills(text) == [
        "Python",
        "SQL",
        "Power BI",
        "Excel",
        "Machine Learning",
        "Data Visualization",
    ]


def test_extract_programming_language_variants():
    text = "C++, C#, JavaScript and TypeScript"

    assert extract_skills(text) == [
        "C++",
        "C#",
        "JavaScript",
        "TypeScript",
    ]


def test_missing_skills():
    text = "Priya Sharma\nExperienced professional"

    assert extract_skills(text) == []


def test_empty_resume():
    assert extract_skills("") == []


def test_invalid_input_type():
    with pytest.raises(TypeError):
        extract_skills(None)
