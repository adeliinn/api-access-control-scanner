# api-access-control-scanner
Automated detection of broken access control vulnerabilities in REST APIs

## Python scanner in PyCharm

The scanner is in `scanner/main.py`. Open the repository root in PyCharm, enable
the Python plugin, and configure a Python 3 interpreter in **Settings >
Project > Python Interpreter**. PyCharm will then detect Python files and the
shared **BOLA Scanner** run configuration will be available.

The scanner uses only the Python standard library. Its test settings are in
`scanner/config/bola-test-config.json`.

## Experimental Evaluation

The scanner was evaluated using a labeled dataset of 19 predefined REST API access control scenarios, including 9 BOLA and 10 BFLA scenarios.

### Detection Performance

| Metric | Before Remediation | After Remediation |
|---|---:|---:|
| Total scenarios | 19 | 19 |
| True Positives | 4 | 0 |
| True Negatives | 15 | 19 |
| False Positives | 0 | 0 |
| False Negatives | 0 | 0 |
| Accuracy | 100% | 100% |
| Precision | 100% | N/A |
| Recall | 100% | N/A |
| F1-score | 100% | N/A |
| Specificity | 100% | 100% |

Precision, Recall and F1-score are undefined after remediation because no positive scenarios or positive predictions remain.

The results demonstrate successful detection of all four predefined vulnerable scenarios within the controlled experimental dataset.

### Performance Benchmark

| Metric | Manual Testing | Automated Testing |
|---|---:|---:|
| Number of runs | 1 | 5 |
| Scenarios per run | 19 | 19 |
| Execution time | Approximately 720 s | 0.37 s (mean) |
| Estimated speedup | Baseline | 1,946x |
| Estimated time reduction | Baseline | 99.95% |

The manual execution time was approximate. Therefore, the performance comparison represents a preliminary estimate rather than a statistically validated result.

### Software Quality

- Automated tests: 117 passed.
- Statement coverage: 92.86%.
- Evaluation metrics module coverage: 100%.
- Experimental evaluation module coverage: 75.81%.
- Integration scenarios: 19.
- Integration test failures: 0.

### Experimental Documentation

Detailed methodology, evaluation metrics, benchmark data and experimental reports are available in the [Week 10 Experimental Evaluation](docs/experiments/week-10/README.md).

### Research Environment and Safety

The intentionally vulnerable endpoints are provided exclusively for controlled local security research.

- Vulnerable routes are registered only in the Laravel local environment.
- API authentication is implemented using Laravel Sanctum.
- The API and PostgreSQL ports are bound to the loopback interface.
- The demonstration API must not be deployed to production environments.

The remediated API implementation is preserved in commit `6524264`.

### Research Limitations

The evaluation was conducted using predefined endpoints, known user identities, roles and resource ownership within a controlled local environment. The reported detection performance should not be generalized to arbitrary REST APIs.
