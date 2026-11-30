import json
from pathlib import Path

if __package__:
    from .risk import assess_risk
else:
    from risk import assess_risk

def build_report(target, total_tests, results, test_results, finding_type):
    enriched_results = []

    for test_result in test_results:
        enriched_result = test_result.copy()

        if enriched_result["result"] == "VULNERABLE":
            enriched_result.update(assess_risk(finding_type))

        enriched_results.append(enriched_result)

    return {
        "target": target,
        "total_tests": total_tests,
        "summary": {
            "passed": results["PASS"],
            "failed": results["FAIL"],
            f"{finding_type.lower()}_findings": results["VULNERABLE"],
        },
        "test_results": enriched_results,
    }


def save_report(report, report_dir, filename):
    report_dir = Path(report_dir)
    report_dir.mkdir(parents=True, exist_ok=True)

    report_path = report_dir / filename

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False,
        )

    return report_path


def build_combined_report(bola_report, bfla_report):
    test_results = (
        bola_report["test_results"]
        + bfla_report["test_results"]
    )

    severity_summary = {
        "LOW": 0,
        "MEDIUM": 0,
        "HIGH": 0,
        "CRITICAL": 0,
    }

    for result in test_results:
        if result["result"] == "VULNERABLE":
            severity_summary[result["severity"]] += 1

    bola_summary = bola_report["summary"]
    bfla_summary = bfla_report["summary"]

    return {
        "target": bola_report["target"],
        "scan_mode": "all",
        "total_tests": (
            bola_report["total_tests"]
            + bfla_report["total_tests"]
        ),
        "summary": {
            "passed": (
                bola_summary["passed"]
                + bfla_summary["passed"]
            ),
            "failed": (
                bola_summary["failed"]
                + bfla_summary["failed"]
            ),
            "total_findings": (
                bola_summary["bola_findings"]
                + bfla_summary["bfla_findings"]
            ),
            "bola_findings": bola_summary["bola_findings"],
            "bfla_findings": bfla_summary["bfla_findings"],
        },
        "severity_summary": severity_summary,
        "test_results": test_results,
    }