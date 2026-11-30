import pytest

from scanner.risk import (
    calculate_risk_score,
    get_severity,
    assess_risk,
)

@pytest.mark.parametrize(
    "likelihood,impact,expected",
    [
        (1, 1, 1),
        (2, 3, 6),
        (3, 4, 12),
        (4, 4, 16),
        (4, 5, 20),
        (5, 5, 25),
    ],
)
def test_calculate_risk_score(likelihood, impact, expected):
    assert calculate_risk_score(likelihood, impact) == expected


@pytest.mark.parametrize(
    "score,expected",
    [
        (1, "LOW"),
        (5, "LOW"),
        (6, "MEDIUM"),
        (11, "MEDIUM"),
        (12, "HIGH"),
        (19, "HIGH"),
        (20, "CRITICAL"),
        (25, "CRITICAL"),
    ],
)
def test_get_severity(score, expected):
    assert get_severity(score) == expected


@pytest.mark.parametrize(
    "likelihood,impact",
    [
        (0, 3),
        (6, 3),
        (3, 0),
        (3, 6),
        (-1, 3),
        (2.5, 3),
        (3, "4"),
        (True, 3),
    ],
)
def test_invalid_risk_parameters(likelihood, impact):
    with pytest.raises(ValueError):
        calculate_risk_score(likelihood, impact)


@pytest.mark.parametrize("score", [0, 26, -1, 5.5, "10", True])
def test_invalid_risk_score(score):
    with pytest.raises(ValueError):
        get_severity(score)


@pytest.mark.parametrize(
    "finding_type,likelihood,impact,score,severity",
    [
        ("BOLA", 4, 4, 16, "HIGH"),
        ("BFLA", 4, 5, 20, "CRITICAL"),
        ("bola", 4, 4, 16, "HIGH"),
        ("bfla", 4, 5, 20, "CRITICAL"),
    ],
)
def test_assess_risk(
    finding_type,
    likelihood,
    impact,
    score,
    severity,
):
    result = assess_risk(finding_type)

    assert result == {
        "likelihood": likelihood,
        "impact": impact,
        "risk_score": score,
        "severity": severity,
    }


def test_unsupported_finding_type():
    with pytest.raises(ValueError):
        assess_risk("UNKNOWN")