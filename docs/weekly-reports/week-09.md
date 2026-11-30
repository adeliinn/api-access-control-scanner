# Week 9 — Scanner Refactoring, Risk Assessment and Reporting

## Current Progress

- Refactored the scanner into a modular architecture with separate configuration, HTTP client, detection and reporting components.
- Implemented a command-line interface supporting BOLA, BFLA and combined scanning modes.
- Developed a quantitative risk assessment model based on likelihood and impact.
- Implemented LOW, MEDIUM, HIGH and CRITICAL severity classification.
- Integrated risk scores and severity levels into JSON reports.
- Implemented combined JSON reporting and standalone HTML report generation.
- Expanded the automated test suite from 43 to 91 tests.
- Increased source code statement coverage from 92.27% to 95.31%.
- Successfully completed all 91 automated tests.
- Validated all 19 integration scenarios: 15 passed, 0 failed and 4 vulnerability findings.
- Classified two BOLA findings as HIGH and two BFLA findings as CRITICAL.
- Completed regression testing across all three scanning modes.

## Next Steps

- Prepare a labeled experimental dataset.
- Evaluate detection performance using Accuracy, Precision, Recall and F1-score.
- Conduct comparative experiments before and after vulnerability remediation.
- Compare manual and automated security testing performance.
- Analyze experimental results and prepare scientific visualizations.
- Finalize project documentation and research conclusions.
-  