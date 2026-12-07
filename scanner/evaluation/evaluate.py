import argparse
import json
from pathlib import Path

from scanner.evaluation.metrics import calculate_metrics


BASE_DIR = Path(__file__).resolve().parent
GROUND_TRUTH_PATH = BASE_DIR / "ground-truth.json"


def load_json(path):
    with Path(path).open("r", encoding="utf-8") as file:
        return json.load(file)


def evaluate_results(ground_truth, report, phase):
    if phase not in ("before_remediation", "after_remediation"):
        raise ValueError("Invalid evaluation phase")

    cases = ground_truth["test_cases"]
    results = report["test_results"]

    gt_ids = [case["test_id"] for case in cases]
    result_ids = [result["test_id"] for result in results]

    if len(gt_ids) != len(set(gt_ids)):
        raise ValueError("Duplicate Ground Truth IDs")

    if len(result_ids) != len(set(result_ids)):
        raise ValueError("Duplicate scanner result IDs")

    if set(result_ids) - set(gt_ids):
        raise ValueError("Unknown scanner result IDs")

    if not cases:
        raise ValueError("Empty Ground Truth dataset")

    predictions = {
        result["test_id"]: result["result"]
        for result in results
    }

    y_true = []
    y_pred = []
    inconclusive = []
    details = []

    for case in cases:
        test_id = case["test_id"]
        actual = case[phase]

        if type(actual) is not int or actual not in (0, 1):
            raise ValueError("Invalid Ground Truth label")

        status = predictions.get(test_id, "MISSING")

        if status == "VULNERABLE":
            predicted = 1
        elif status == "PASS":
            predicted = 0
        else:
            inconclusive.append(test_id)
            details.append({
                "test_id": test_id,
                "actual": actual,
                "predicted": None,
                "scanner_result": status,
            })
            continue

        y_true.append(actual)
        y_pred.append(predicted)

        details.append({
            "test_id": test_id,
            "actual": actual,
            "predicted": predicted,
            "scanner_result": status,
            "correct": actual == predicted,
        })

    metrics = (
        calculate_metrics(y_true, y_pred)
        if y_true else None
    )

    return {
        "phase": phase,
        "total_scenarios": len(cases),
        "evaluated_scenarios": len(y_true),
        "inconclusive_scenarios": len(inconclusive),
        "evaluation_coverage": len(y_true) / len(cases),
        "inconclusive_ids": inconclusive,
        "metrics": metrics,
        "details": details,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate scanner detection performance"
    )

    parser.add_argument(
        "--report",
        type=Path,
        required=True,
    )

    parser.add_argument(
        "--phase",
        choices=[
            "before_remediation",
            "after_remediation",
        ],
        required=True,
    )

    parser.add_argument(
        "--output",
        type=Path,
        required=True,
    )

    args = parser.parse_args()

    ground_truth = load_json(GROUND_TRUTH_PATH)
    report = load_json(args.report)

    evaluation = evaluate_results(
        ground_truth,
        report,
        args.phase,
    )

    args.output.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with args.output.open("w", encoding="utf-8") as file:
        json.dump(evaluation, file, indent=4)

    print(json.dumps(evaluation, indent=4))


if __name__ == "__main__":
    main()