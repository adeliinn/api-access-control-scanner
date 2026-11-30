def calculate_risk_score(likelihood, impact):
    if type(likelihood) is not int or not 1 <= likelihood <= 5:
        raise ValueError("Likelihood must be an integer between 1 and 5")

    if type(impact) is not int or not 1 <= impact <= 5:
        raise ValueError("Impact must be an integer between 1 and 5")

    return likelihood * impact


def get_severity(score):
    if type(score) is not int or not 1 <= score <= 25:
        raise ValueError("Risk score must be an integer between 1 and 25")

    if score >= 20:
        return "CRITICAL"

    if score >= 12:
        return "HIGH"

    if score >= 6:
        return "MEDIUM"

    return "LOW"


RISK_PROFILES = {
    "BOLA": {
        "likelihood": 4,
        "impact": 4,
    },
    "BFLA": {
        "likelihood": 4,
        "impact": 5,
    },
}


def assess_risk(finding_type):
    finding_type = finding_type.upper()

    if finding_type not in RISK_PROFILES:
        raise ValueError(
            f"Unsupported finding type: {finding_type}"
        )

    profile = RISK_PROFILES[finding_type]

    likelihood = profile["likelihood"]
    impact = profile["impact"]

    score = calculate_risk_score(likelihood, impact)

    return {
        "likelihood": likelihood,
        "impact": impact,
        "risk_score": score,
        "severity": get_severity(score),
    }