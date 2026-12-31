

# Vera CV — Resume Information Extraction

Vera CV is a Python-based resume information extraction tool that converts plain-text resumes into structured JSON.

It extracts four key fields:

- Candidate name
- Email address
- Total years of professional experience
- Technical and professional skills

The project uses a lightweight, rule-based NLP approach and includes a manually labelled evaluation dataset of 20 synthetic resumes.

## Features

- Extracts candidate names using heuristic text processing.
- Identifies email addresses using regular expressions.
- Calculates professional experience from employment date ranges.
- Handles overlapping employment periods to avoid double-counting.
- Identifies skills using a predefined dictionary of skill names and aliases.
- Returns structured JSON output.
- Includes automated unit and integration tests.
- Evaluates extraction performance against manually prepared ground-truth data.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Text processing | Regular expressions and rule-based NLP |
| Data format | JSON |
| Testing | Pytest |
| Evaluation | Python |
| Version control | Git and GitHub |

## Project Structure

```text
Vera-CV/
├── data/
│   └── resumes/
│       ├── resume_01.txt
│       └── ...
├── vera_cv/
│   ├── __init__.py
│   ├── email_extractor.py
│   ├── name_extractor.py
│   ├── experience.py
│   ├── skills.py
│   ├── extractor.py
│   ├── cli.py
│   └── __main__.py
├── evaluation/
│   ├── dataset.json
│   └── run_evaluation.py
├── tests/
├── output/
├── README.md
├── NOTES.md
├── requirements.txt
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Kshitija867/VeraCV.git
cd VeraCV
```

Create and activate a virtual environment.

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Provide a plain-text resume to the command-line application:

```bash
python -m vera_cv data/resumes/resume_01.txt
```

To save the extracted information to a JSON file:

```bash
python -m vera_cv data/resumes/resume_01.txt --output output/resume_01.json
```

### Example JSON Output

```json
{
  "name": "Priya Sharma",
  "email": "priya.sharma@gmail.com",
  "total_years_experience": 5.0,
  "skills": [
    "Python",
    "SQL",
    "Power BI",
    "Excel",
    "Machine Learning",
    "Data Visualization"
  ]
}
```

The output fields may contain `null` or an empty list when the corresponding information cannot be extracted.

## Evaluation

The evaluation dataset contains 20 synthetic resumes with manually prepared expected outputs.

The evaluation script compares the extracted values against the ground-truth labels and calculates accuracy independently for each field.

### Evaluation Methodology

- **Name:** Exact comparison of extracted and expected names.
- **Email:** Exact comparison of extracted and expected email addresses.
- **Experience:** Exact comparison of the calculated experience values.
- **Skills:** Exact set comparison, ignoring the order of skills.

Skill precision, recall and F1-score are also calculated using aggregated skill-level predictions.

### Results

The baseline evaluation produced the following results:

| Field | Correct | Accuracy |
|---|---:|---:|
| Name | 20/20 | 100.00% |
| Email | 20/20 | 100.00% |
| Total experience | 15/20 | 75.00% |
| Skills | 17/20 | 85.00% |
| **Overall** | **72/80** | **90.00%** |

### Skill Extraction Metrics

| Metric | Result |
|---|---:|
| Precision | 95.59% |
| Recall | 100.00% |
| F1-score | 97.74% |

The results indicate that name and email extraction performed consistently on this dataset. Experience and skill extraction showed some limitations, particularly with date interpretation and contextual skill identification.

### Five Observed Failure Cases

**1. resume_16 — Experience and skills**

- Experience expected: `2.0`
- Experience predicted: `None`
- An additional `Artificial Intelligence` skill was extracted because the term `AI` appeared in the job title `AI Developer`.
- The year-only employment range was not successfully interpreted.

**2. resume_02 — Experience**

- Experience expected: `3.0`
- Experience predicted: `None`
- The employment period was represented as `2020 - 2022`, which the current implementation did not successfully process in this case.

**3. resume_03 — Skills**

- An additional `Data Science` skill was extracted from a statement in the professional summary.
- The expected skill list contained only the explicitly labelled skills.

**4. resume_07 — Experience**

- Experience expected: `2.0`
- Experience predicted: `None`
- The year-only employment range `2018 - 2019` was not successfully interpreted.

**5. resume_08 — Skills**

- An additional `Microsoft Azure` skill was extracted because `Azure` appeared within `Azure Data Factory`.
- This demonstrates the limitation of overlapping skill aliases.

## Limitations and Future Improvements

The current implementation is a baseline system and has several areas that could be improved.

1. **Date interpretation:** Improve support for year-only employment ranges and additional date formats.
2. **Context-aware skill extraction:** Distinguish between skills mentioned in a skills section, job titles and general descriptions.
3. **Overlapping aliases:** Prevent nested terms such as `Azure` within `Azure Data Factory` from generating unintended duplicate concepts.
4. **Resume structure:** Improve handling of inconsistent headings, complex layouts and unusual formatting.
5. **Document support:** Extend input support to PDF and DOCX resumes.
6. **Advanced NLP:** Explore trained NLP models or transformer-based approaches for more context-sensitive extraction.

## Running Tests

Run the automated test suite:

```bash
pytest -v
```

## Reproducing Evaluation Results

Run the evaluation script from the project root:

```bash
python -m evaluation.run_evaluation
```

The evaluation uses a fixed reference date for ongoing employment calculations, making the reported results reproducible.

## Design Approach

A rule-based approach was selected to establish a lightweight and explainable baseline.

The extraction logic is separated into individual modules, making it easier to test, debug and improve each field independently.

The project prioritises modularity, reproducibility and measurable evaluation rather than introducing complex models without evidence of improvement.

## Author

**Kshitija Bhagwat**

GitHub: [Kshitija867](https://github.com/Kshitija867)

