
import json

from vera_cv.cli import main


def test_cli_prints_json_to_terminal(tmp_path, capsys):
    resume_file = tmp_path / "resume.txt"

    resume_file.write_text(
        """
        PRIYA SHARMA

        Email: priya.sharma@gmail.com

        WORK EXPERIENCE

        Data Analyst
        January 2022 - December 2024

        SKILLS

        Python
        SQL
        """,
        encoding="utf-8",
    )

    exit_code = main([str(resume_file)])

    captured = capsys.readouterr()

    assert exit_code == 0

    result = json.loads(captured.out)

    assert result["name"] == "Priya Sharma"
    assert result["email"] == "priya.sharma@gmail.com"
    assert result["total_years_experience"] == 3.0
    assert result["skills"] == ["Python", "SQL"]


def test_cli_saves_json_to_output_file(tmp_path, capsys):
    resume_file = tmp_path / "resume.txt"
    output_file = tmp_path / "result.json"

    resume_file.write_text(
        """
        Rahul Sharma
        Email: rahul@gmail.com
        """,
        encoding="utf-8",
    )

    exit_code = main([
        str(resume_file),
        "--output",
        str(output_file),
    ])

    captured = capsys.readouterr()

    assert exit_code == 0
    assert output_file.exists()
    assert "Output saved to" in captured.out

    result = json.loads(output_file.read_text(encoding="utf-8"))

    assert result["name"] == "Rahul Sharma"
    assert result["email"] == "rahul@gmail.com"


def test_cli_handles_missing_resume_file(tmp_path, capsys):
    missing_file = tmp_path / "missing.txt"

    exit_code = main([str(missing_file)])

    captured = capsys.readouterr()

    assert exit_code == 1
    assert "Resume file not found" in captured.err


def test_cli_handles_empty_resume(tmp_path, capsys):
    resume_file = tmp_path / "empty.txt"
    resume_file.write_text("", encoding="utf-8")

    exit_code = main([str(resume_file)])

    captured = capsys.readouterr()

    assert exit_code == 0

    result = json.loads(captured.out)

    assert result == {
        "name": None,
        "email": None,
        "total_years_experience": None,
        "skills": [],
    }
