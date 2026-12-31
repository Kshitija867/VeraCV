
import json
from datetime import date
from pathlib import Path

from vera_cv.extractor import extract_resume_fields


DATASET_PATH = Path(__file__).parent / "dataset.json"

# Fixed date makes ongoing-experience evaluation reproducible.
REFERENCE_DATE = date(2026, 12, 31)

FIELDS = [
    "name",
    "email",
    "total_years_experience",
    "skills",
]


def normalize_field(field, value):
    """
    Normalize values before comparison.

    Skill order is ignored because the same extracted skills
    in a different order should still count as correct.
    """
    if field == "skills":
        return sorted(set(value))

    return value


def calculate_skill_metrics(results):
    """
    Calculate micro-averaged precision, recall and F1
    across all resumes.
    """
    true_positives = 0
    false_positives = 0
    false_negatives = 0

    for item in results:
        expected = set(item["expected"]["skills"])
        predicted = set(item["predicted"]["skills"])

        true_positives += len(expected & predicted)
        false_positives += len(predicted - expected)
        false_negatives += len(expected - predicted)

    precision_denominator = true_positives + false_positives
    recall_denominator = true_positives + false_negatives

    precision = (
        true_positives / precision_denominator
        if precision_denominator
        else 0.0
    )

    recall = (
        true_positives / recall_denominator
        if recall_denominator
        else 0.0
    )

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall
        else 0.0
    )

    return precision, recall, f1


def evaluate_dataset():
    """
    Evaluate Vera CV against the manually labelled dataset.
    """
    with DATASET_PATH.open("r", encoding="utf-8") as file:
        dataset = json.load(file)

    results = []

    correct_counts = {
        field: 0
        for field in FIELDS
    }

    for sample in dataset:
        predicted = extract_resume_fields(
            sample["resume_text"],
            reference_date=REFERENCE_DATE,
        )

        expected = sample["expected"]
        mismatches = []

        for field in FIELDS:
            expected_value = normalize_field(
                field,
                expected[field],
            )

            predicted_value = normalize_field(
                field,
                predicted[field],
            )

            if expected_value == predicted_value:
                correct_counts[field] += 1
            else:
                mismatches.append(field)

        results.append({
            "id": sample["id"],
            "expected": expected,
            "predicted": predicted,
            "mismatches": mismatches,
        })

    total_resumes = len(dataset)

    print("\n========== VERA CV EVALUATION ==========")
    print(f"Total resumes evaluated: {total_resumes}")

    print("\nFIELD-LEVEL ACCURACY")

    for field in FIELDS:
        accuracy = correct_counts[field] / total_resumes * 100

        print(
            f"{field:25} "
            f"{correct_counts[field]}/{total_resumes} "
            f"({accuracy:.2f}%)"
        )

    total_correct = sum(correct_counts.values())
    total_predictions = total_resumes * len(FIELDS)

    overall_accuracy = (
        total_correct / total_predictions * 100
    )

    print("\nOVERALL FIELD ACCURACY")
    print(
        f"{total_correct}/{total_predictions} "
        f"({overall_accuracy:.2f}%)"
    )

    precision, recall, f1 = calculate_skill_metrics(results)

    print("\nSKILL EXTRACTION METRICS")
    print(f"Precision: {precision:.2%}")
    print(f"Recall:    {recall:.2%}")
    print(f"F1-score:  {f1:.2%}")

    failures = [
        result
        for result in results
        if result["mismatches"]
    ]

    failures.sort(
        key=lambda result: len(result["mismatches"]),
        reverse=True,
    )

    print("\nFIVE WORST FAILURES")

    if not failures:
        print("No field-level mismatches found.")
    else:
        for result in failures[:5]:
            print(f"\nResume: {result['id']}")
            print(
                "Incorrect fields: "
                + ", ".join(result["mismatches"])
            )

            for field in result["mismatches"]:
                print(f"  Field: {field}")
                print(f"  Expected: {result['expected'][field]}")
                print(f"  Predicted: {result['predicted'][field]}")

    return {
        "total_resumes": total_resumes,
        "correct_counts": correct_counts,
        "overall_accuracy": overall_accuracy,
        "results": results,
    }


if __name__ == "__main__":
    evaluate_dataset()

