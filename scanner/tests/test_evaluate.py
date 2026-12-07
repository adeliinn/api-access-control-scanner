import pytest

from scanner.evaluation.evaluate import evaluate_results


@pytest.fixture
def ground_truth():
    return {
        "test_cases": [
            {
                "test_id": "TEST-01",
                "before_remediation": 1,
                "after_remediation": 0,
            },
            {
                "test_id": "TEST-02",
                "before_remediation": 0,
                "after_remediation": 0,
            },
        ]
    }


def make_report(*results):
    return {
        "test_results": [
            {"test_id": test_id, "result": status}
            for test_id, status in results
        ]
    }


def test_before_remediation(ground_truth):
    report = make_report(
        ("TEST-01", "VULNERABLE"),
        ("TEST-02", "PASS"),
    )

    result = evaluate_results(
        ground_truth, report, "before_remediation"
    )

    assert result["total_scenarios"] == 2
    assert result["evaluated_scenarios"] == 2
    assert result["inconclusive_scenarios"] == 0
    assert result["evaluation_coverage"] == 1.0
    assert result["metrics"]["tp"] == 1
    assert result["metrics"]["tn"] == 1
    assert result["metrics"]["accuracy"] == 1.0


def test_after_remediation(ground_truth):
    report = make_report(
        ("TEST-01", "PASS"),
        ("TEST-02", "PASS"),
    )

    result = evaluate_results(
        ground_truth, report, "after_remediation"
    )

    assert result["metrics"]["tn"] == 2
    assert result["metrics"]["accuracy"] == 1.0
    assert result["metrics"]["precision"] is None
    assert result["metrics"]["recall"] is None
    assert result["metrics"]["f1_score"] is None


def test_incorrect_predictions(ground_truth):
    report = make_report(
        ("TEST-01", "PASS"),
        ("TEST-02", "VULNERABLE"),
    )

    result = evaluate_results(
        ground_truth, report, "before_remediation"
    )

    assert result["metrics"]["fp"] == 1
    assert result["metrics"]["fn"] == 1
    assert result["metrics"]["accuracy"] == 0.0


def test_failed_result(ground_truth):
    report = make_report(
        ("TEST-01", "FAIL"),
        ("TEST-02", "PASS"),
    )

    result = evaluate_results(
        ground_truth, report, "before_remediation"
    )

    assert result["inconclusive_scenarios"] == 1
    assert result["evaluated_scenarios"] == 1
    assert result["evaluation_coverage"] == 0.5
    assert result["inconclusive_ids"] == ["TEST-01"]
    assert result["metrics"]["fn"] == 0


def test_missing_result(ground_truth):
    report = make_report(
        ("TEST-02", "PASS"),
    )

    result = evaluate_results(
        ground_truth, report, "before_remediation"
    )

    assert result["inconclusive_scenarios"] == 1
    assert result["inconclusive_ids"] == ["TEST-01"]
    assert result["evaluation_coverage"] == 0.5


def test_all_inconclusive(ground_truth):
    result = evaluate_results(
        ground_truth,
        make_report(),
        "before_remediation",
    )

    assert result["evaluated_scenarios"] == 0
    assert result["inconclusive_scenarios"] == 2
    assert result["evaluation_coverage"] == 0.0
    assert result["metrics"] is None


def test_duplicate_ground_truth_ids(ground_truth):
    ground_truth["test_cases"].append(
        ground_truth["test_cases"][0].copy()
    )

    with pytest.raises(ValueError, match="Duplicate Ground Truth"):
        evaluate_results(
            ground_truth,
            make_report(),
            "before_remediation",
        )


def test_duplicate_result_ids(ground_truth):
    report = make_report(
        ("TEST-01", "PASS"),
        ("TEST-01", "PASS"),
    )

    with pytest.raises(ValueError, match="Duplicate scanner"):
        evaluate_results(
            ground_truth, report, "before_remediation"
        )


def test_unknown_result_id(ground_truth):
    report = make_report(
        ("UNKNOWN-01", "PASS"),
    )

    with pytest.raises(ValueError, match="Unknown scanner"):
        evaluate_results(
            ground_truth, report, "before_remediation"
        )


def test_invalid_phase(ground_truth):
    with pytest.raises(ValueError, match="Invalid evaluation phase"):
        evaluate_results(
            ground_truth,
            make_report(),
            "invalid_phase",
        )


def test_empty_ground_truth():
    with pytest.raises(ValueError, match="Empty Ground Truth"):
        evaluate_results(
            {"test_cases": []},
            make_report(),
            "before_remediation",
        )


def test_invalid_ground_truth_label(ground_truth):
    ground_truth["test_cases"][0]["before_remediation"] = 2

    with pytest.raises(ValueError, match="Invalid Ground Truth label"):
        evaluate_results(
            ground_truth,
            make_report(),
            "before_remediation",
        )