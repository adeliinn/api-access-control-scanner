from html import escape
from pathlib import Path


def build_html_report(report):
    summary = report["summary"]
    severity = report["severity_summary"]

    findings = [
        result
        for result in report["test_results"]
        if result["result"] == "VULNERABLE"
    ]

    findings.sort(
        key=lambda result: result["risk_score"],
        reverse=True,
    )

    rows = []

    for finding in findings:
        level = escape(finding["severity"])

        rows.append(f"""
            <tr>
                <td>{escape(finding["test_id"])}</td>
                <td>{escape(finding["actor"])}</td>
                <td>{finding["likelihood"]}</td>
                <td>{finding["impact"]}</td>
                <td>{finding["risk_score"]}</td>
                <td class="{level.lower()}">{level}</td>
            </tr>
        """)

    findings_html = "".join(rows)

    if not findings_html:
        findings_html = """
            <tr>
                <td colspan="6">No vulnerabilities detected</td>
            </tr>
        """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">
    <title>REST API Security Report</title>

    <style>
        body {{
            font-family: Arial, sans-serif;
            background: #f1f5f9;
            color: #1e293b;
            margin: 0;
            padding: 32px;
        }}

        .container {{
            max-width: 1100px;
            margin: auto;
        }}

        header {{
            background: #172334;
            color: white;
            padding: 24px;
            border-radius: 12px;
        }}

        .cards {{
            display: grid;
            grid-template-columns: repeat(
                auto-fit, minmax(150px, 1fr)
            );
            gap: 16px;
            margin: 24px 0;
        }}

        .card {{
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 6px #00000010;
        }}

        .number {{
            font-size: 32px;
            font-weight: bold;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            background: white;
        }}

        th, td {{
            padding: 14px;
            text-align: left;
            border-bottom: 1px solid #e2e8f0;
        }}

        th {{
            background: #172334;
            color: white;
        }}

        .critical {{
            color: #b91c1c;
            font-weight: bold;
        }}

        .high {{
            color: #c2410c;
            font-weight: bold;
        }}

        .medium {{
            color: #a16207;
            font-weight: bold;
        }}

        .low, .passed {{
            color: #15803d;
            font-weight: bold;
        }}

        .table-wrapper {{
            overflow-x: auto;
        }}

        footer {{
            margin-top: 32px;
            color: #64748b;
            font-size: 14px;
        }}
    </style>
</head>

<body>
<div class="container">

    <header>
        <h1>REST API Security Report</h1>
        <p>Target: {escape(report["target"])}</p>
        <p>Scan mode: {escape(report["scan_mode"].upper())}</p>
    </header>

    <div class="cards">
        <div class="card">
            Total tests
            <div class="number">{report["total_tests"]}</div>
        </div>

        <div class="card">
            Passed
            <div class="number passed">{summary["passed"]}</div>
        </div>

        <div class="card">
            Failed
            <div class="number">{summary["failed"]}</div>
        </div>

        <div class="card">
            Findings
            <div class="number critical">
                {summary["total_findings"]}
            </div>
        </div>
    </div>

    <h2>Risk Distribution</h2>

    <div class="cards">
        <div class="card low">
            LOW
            <div class="number">{severity["LOW"]}</div>
        </div>

        <div class="card medium">
            MEDIUM
            <div class="number">{severity["MEDIUM"]}</div>
        </div>

        <div class="card high">
            HIGH
            <div class="number">{severity["HIGH"]}</div>
        </div>

        <div class="card critical">
            CRITICAL
            <div class="number">{severity["CRITICAL"]}</div>
        </div>
    </div>

    <h2>Detected Findings</h2>

    <div class="table-wrapper">
        <table>
            <thead>
                <tr>
                    <th>Test ID</th>
                    <th>Actor</th>
                    <th>Likelihood</th>
                    <th>Impact</th>
                    <th>Risk Score</th>
                    <th>Severity</th>
                </tr>
            </thead>
            <tbody>
                {findings_html}
            </tbody>
        </table>
    </div>

    <footer>
        <p>REST API Access Control Scanner</p>
        <p>Risk scores are based on a heuristic assessment model.</p>
        <p>Findings represent detection scenarios,
           not necessarily unique vulnerabilities.</p>
    </footer>

</div>
</body>
</html>
"""


def save_html_report(report, report_dir):
    report_dir = Path(report_dir)
    report_dir.mkdir(parents=True, exist_ok=True)

    report_path = report_dir / "security-report.html"

    report_path.write_text(
        build_html_report(report),
        encoding="utf-8",
    )

    return report_path