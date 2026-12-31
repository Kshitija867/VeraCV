

# Vera CV — Development Notes

## 1. Approach

Vera CV uses a rule-based information extraction approach to identify candidate names, email addresses, professional experience and skills from plain-text resumes.

Each extraction task is implemented in a separate Python module and integrated through a common extraction function.

The system produces structured JSON output and is evaluated using 20 synthetic resumes with manually prepared expected results.

## 2. Design Decisions

### Decision 1: Rule-based extraction instead of an LLM

Regular expressions, heuristics and dictionary-based matching were selected instead of an external LLM or API.

**Reasoning:**
- No external API dependency or usage cost.
- Predictable and explainable extraction behaviour.
- Easier debugging and testing.
- Lightweight execution without model downloads or GPU requirements.

**Alternative considered:** Using a pretrained language model or an LLM API for contextual extraction.

This could improve context understanding, but would introduce additional dependencies and complexity.

### Decision 2: Separate extraction modules

Name, email, experience and skill extraction were implemented independently.

**Reasoning:**
- Each component can be tested separately.
- Failures can be isolated more easily.
- Individual extraction strategies can be improved without restructuring the entire application.

**Alternative considered:** Implementing all extraction logic in a single Python module.

A single module would be simpler initially but harder to maintain and extend.

## 3. Evaluation Summary

The baseline was evaluated against 20 synthetic resumes.

| Metric | Result |
|---|---:|
| Overall field accuracy | 90.00% |
| Name accuracy | 100.00% |
| Email accuracy | 100.00% |
| Experience accuracy | 75.00% |
| Skills accuracy | 85.00% |
| Skill precision | 95.59% |
| Skill recall | 100.00% |
| Skill F1-score | 97.74% |

The evaluation revealed that date interpretation and context-sensitive skill identification are the main areas requiring improvement.

## 4. Known Issues and Unfinished Work

- Certain year-only employment ranges are not successfully interpreted.
- Skill matching can produce false positives when technical terms appear in job titles or general descriptions.
- Nested skill aliases can result in unintended additional skills.
- The current implementation accepts plain-text resumes rather than PDF and DOCX documents.
- A controlled unsuccessful experiment with before-and-after evaluation numbers has not yet been documented.

## 5. What I Would Improve With Another Day

If additional development time were available, I would prioritise:

1. Improving date parsing for year-only and less common employment formats.
2. Introducing section-aware skill extraction.
3. Refining skill alias matching to prevent overlapping matches.
4. Expanding the evaluation dataset with more diverse resume formats.
5. Exploring an NLP-based approach and comparing it against the current rule-based baseline.

I would also investigate whether these changes improve performance across all fields rather than optimising only one metric.

## 6. Final Observation

The project established a functional and testable baseline for resume information extraction.

The evaluation demonstrated that simple rule-based techniques can perform well on structured text, while also revealing their limitations when information depends on context or inconsistent formatting.

The main takeaway is that building an extraction system is not only about obtaining predictions, but also about measuring their reliability, understanding failure cases and identifying meaningful improvements.

