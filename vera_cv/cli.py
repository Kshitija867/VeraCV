
import argparse
import json
import sys
from pathlib import Path

from vera_cv.extractor import extract_resume_fields


def main(argv=None) -> int:
    """
    Run the Vera CV command-line interface.
    """
    parser = argparse.ArgumentParser(
        description="Extract structured information from a plain-text resume."
    )

    parser.add_argument(
        "resume",
        type=Path,
        help="Path to the input resume text file.",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Optional path to save the extracted JSON output.",
    )

    args = parser.parse_args(argv)

    try:
        resume_text = args.resume.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(
            f"Error: Resume file not found: {args.resume}",
            file=sys.stderr,
        )
        return 1
    except (OSError, UnicodeDecodeError) as error:
        print(
            f"Error: Could not read resume file: {error}",
            file=sys.stderr,
        )
        return 1

    try:
        extracted_data = extract_resume_fields(resume_text)
    except (TypeError, ValueError) as error:
        print(
            f"Error: Could not process resume: {error}",
            file=sys.stderr,
        )
        return 1

    json_output = json.dumps(
        extracted_data,
        indent=4,
        ensure_ascii=False,
    )

    if args.output:
        try:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(
                json_output + "\n",
                encoding="utf-8",
            )
        except OSError as error:
            print(
                f"Error: Could not save JSON output: {error}",
                file=sys.stderr,
            )
            return 1

        print(f"Extraction successful. Output saved to: {args.output}")
    else:
        print(json_output)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
