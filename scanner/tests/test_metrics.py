import pytest

from scanner.evaluation.metrics import calculate_metrics


def test_perfect_predictions():
    result = calculate_metrics(
        [1, 1, 0, 0],
        [1, 1, 0, 0],
    )

    assert result["total"] == 4
    assert result["tp"] == 2
    assert result["tn"] == 2
    assert result["fp"] == 0
    assert result["fn"] == 0

    assert result["accuracy"] == 1.0
    assert result["precision"] == 1.0
    assert result["recall"] == 1.0
    assert result["f1_score"] == 1.0
    assert result["specificity"] == 1.0


def test_mixed_predictions():
    result = calculate_metrics(
        [1, 1, 0, 0],
        [1, 0, 1, 0],
    )

    assert result["tp"] == 1
    assert result["tn"] == 1
    assert result["fp"] == 1
    assert result["fn"] == 1

    assert result["accuracy"] == 0.5
    assert result["precision"] == 0.5
    assert result["recall"] == 0.5
    assert result["f1_score"] == 0.5
    assert result["specificity"] == 0.5


def test_all_incorrect_predictions():
    result = calculate_metrics(
        [1, 1, 0, 0],
        [0, 0, 1, 1],
    )

    assert result["tp"] == 0
    assert result["tn"] == 0
    assert result["fp"] == 2
    assert result["fn"] == 2

    assert result["accuracy"] == 0.0
    assert result["precision"] == 0.0
    assert result["recall"] == 0.0
    assert result["f1_score"] == 0.0
    assert result["specificity"] == 0.0


def test_all_negative_predictions():
    result = calculate_metrics(
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    )

    assert result["tn"] == 4
    assert result["accuracy"] == 1.0
    assert result["specificity"] == 1.0

    assert result["precision"] is None
    assert result["recall"] is None
    assert result["f1_score"] is None


def test_all_positive_predictions():
    result = calculate_metrics(
        [1, 1, 1, 1],
        [1, 1, 1, 1],
    )

    assert result["tp"] == 4
    assert result["accuracy"] == 1.0
    assert result["precision"] == 1.0
    assert result["recall"] == 1.0
    assert result["f1_score"] == 1.0
    assert result["specificity"] is None


def test_no_detected_positives():
    result = calculate_metrics(
        [1, 1, 0, 0],
        [0, 0, 0, 0],
    )

    assert result["fn"] == 2
    assert result["tn"] == 2
    assert result["accuracy"] == 0.5
    assert result["precision"] is None
    assert result["recall"] == 0.0
    assert result["f1_score"] == 0.0
    assert result["specificity"] == 1.0


def test_mismatched_lengths():
    with pytest.raises(ValueError):
        calculate_metrics([1, 0], [1])


def test_empty_dataset():
    with pytest.raises(ValueError):
        calculate_metrics([], [])


@pytest.mark.parametrize("invalid_label", [
    -1,
    2,
    "1",
    0.5,
    True,
    None,
])
def test_invalid_labels(invalid_label):
    with pytest.raises(ValueError):
        calculate_metrics([invalid_label], [1])

    with pytest.raises(ValueError):
        calculate_metrics([1], [invalid_label])