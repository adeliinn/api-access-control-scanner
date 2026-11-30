import pytest

from scanner.html_reporter import (
    build_html_report,
    save_html_report,
)


@pytest.fixture
def report():
    return {
        "target": "http://localhost:8000",
        "scan_mode": "all",
        "total_tests": 3,
        "summary": {
            "passed": 1,
            "failed": 0,
            "total_findings": 2,
            "bola_findings": 1,
            "bfla_findings": 1,
        },
        "severity_summary": {
            "LOW": 0,
            "MEDIUM": 0,
            "HIGH": 1,
            "CRITICAL": 1,
        },
        "test_results": [
            {
                "test_id": "BOLA-01",
                "actor": "alice",
                "result": "PASS",
            },
            {
                "test_id": "BOLA-06",
                "actor": "alice",
                "result": "VULNERABLE",
                "likelihood": 4,
                "impact": 4,
                "risk_score": 16,
                "severity": "HIGH",
            },
            {
                "test_id": "BFLA-04",
                "actor": "bob",
                "result": "VULNERABLE",
                "likelihood": 4,
                "impact": 5,
                "risk_score": 20,
                "severity": "CRITICAL",
            },
        ],
    }


def test_build_html_report(report):
    html = build_html_report(report)

    assert "<!DOCTYPE html>" in html
    assert "REST API Security Report" in html
    assert "http://localhost:8000" in html
    assert "Scan mode: ALL" in html
    assert "Risk Distribution" in html
    assert "Detected Findings" in html


def test_html_contains_findings(report):
    html = build_html_report(report)

    assert "<td>BOLA-06</td>" in html
    assert "<td>BFLA-04</td>" in html
    assert "<td>16</td>" in html
    assert "<td>20</td>" in html
    assert 'class="high">HIGH</td>' in html
    assert 'class="critical">CRITICAL</td>' in html

    assert "<td>BOLA-01</td>" not in html


def test_findings_sorted_by_risk(report):
    html = build_html_report(report)

    assert html.index("BFLA-04") < html.index("BOLA-06")


def test_html_without_findings(report):
    report["test_results"] = [
        report["test_results"][0]
    ]

    report["total_tests"] = 1
    report["summary"]["total_findings"] = 0
    report["summary"]["bola_findings"] = 0
    report["summary"]["bfla_findings"] = 0

    report["severity_summary"] = {
        "LOW": 0,
        "MEDIUM": 0,
        "HIGH": 0,
        "CRITICAL": 0,
    }

    html = build_html_report(report)

    assert "No vulnerabilities detected" in html
    assert "<td>BOLA-06</td>" not in html
    assert "<td>BFLA-04</td>" not in html


def test_html_escapes_special_characters(report):
    report["test_results"][1]["actor"] = "<test-user>"

    html = build_html_report(report)

    assert "&lt;test-user&gt;" in html
    assert "<test-user>" not in html


def test_save_html_report(report, tmp_path):
    report_dir = tmp_path / "reports"

    report_path = save_html_report(
        report,
        report_dir,
    )

    assert report_path.exists()
    assert report_path.name == "security-report.html"
    assert report_path.parent == report_dir

    content = report_path.read_text(encoding="utf-8")

    assert content == build_html_report(report)