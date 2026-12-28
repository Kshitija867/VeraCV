import pytest

from vera_cv.email_extractor import extract_email


def test_extract_valid_email():
    text = "Contact: rahul@gmail.com"

    result = extract_email(text)

    assert result == "rahul@gmail.com"


def test_extract_email_with_name():
    text = """
    PRIYA SHARMA
    Email: priya.sharma@gmail.com
    """

    result = extract_email(text)

    assert result == "priya.sharma@gmail.com"


def test_extract_email_with_uppercase():
    text = "Contact: RAHUL@GMAIL.COM"

    result = extract_email(text)

    assert result == "rahul@gmail.com"


def test_missing_email():
    text = "Rahul Sharma is a Python developer."

    result = extract_email(text)

    assert result is None


def test_multiple_different_emails():
    text = """
    Email: rahul@gmail.com
    Alternative: rahul@yahoo.com
    """

    result = extract_email(text)

    assert result is None


def test_duplicate_email():
    text = """
    Contact: rahul@gmail.com
    Email: rahul@gmail.com
    """

    result = extract_email(text)

    assert result == "rahul@gmail.com"


def test_invalid_input_type():
    with pytest.raises(TypeError):
        extract_email(None)

def test_email_followed_by_sentence_punctuation():
    text = "Please contact rahul@gmail.com."

    result = extract_email(text)

    assert result == "rahul@gmail.com"


def test_malformed_email():
    text = "Contact: rahul@gmail"

    result = extract_email(text)

    assert result is None