# Week 10 — Experimental Evaluation

## 1. Research Objective

The objective of this experiment is to evaluate the effectiveness of the developed automated REST API access control scanner in detecting Broken Object Level Authorization (BOLA) and Broken Function Level Authorization (BFLA) vulnerabilities before and after remediation.

## 2. Experimental Environment

| Component | Technology |
|---|---|
| REST API | Laravel |
| Authentication | Laravel Sanctum |
| Database | PostgreSQL 16 |
| Infrastructure | Docker Compose |
| Security Scanner | Python |
| Testing Framework | Pytest |
| Target API | http://localhost:8000 |

## 3. Experimental Dataset

The labeled dataset consists of 19 predefined security testing scenarios.

| Category | Total | Positive | Negative |
|---|---:|---:|---:|
| BOLA | 9 | 2 | 7 |
| BFLA | 10 | 2 | 8 |
| Total | 19 | 4 | 15 |

Ground truth labels were established through source code analysis and access control policy verification.

The dataset includes authenticated users, administrators, unauthenticated requests, and requests with invalid authentication tokens.

The ground truth dataset is stored in `scanner/evaluation/ground-truth.json`.

## 4. Experimental Methodology

The evaluation was conducted in two phases:

1. Before remediation: scanning the API containing intentionally vulnerable authorization mechanisms.
2. After remediation: repeating the same security testing scenarios after implementing the missing authorization checks.

The scanner implementation, test configurations, endpoints, and evaluation criteria remained unchanged between the two phases.

### Remediation Measures

- BOLA: implemented object-level authorization using Laravel Gate and OrderPolicy.
- BFLA: implemented administrator role verification before granting access to restricted functionality.

## 5. Experimental Results

| Indicator | Before Remediation | After Remediation |
|---|---:|---:|
| Total scenarios | 19 | 19 |
| Passed | 15 | 19 |
| Failed | 0 | 0 |
| BOLA findings | 2 | 0 |
| BFLA findings | 2 | 0 |
| Total findings | 4 | 0 |
| HIGH severity | 2 | 0 |
| CRITICAL severity | 2 | 0 |

The number of detected access control violations decreased from four to zero, representing a 100% reduction within the evaluated dataset.

The four findings correspond to four testing scenarios involving two underlying authorization vulnerabilities.

## 6. Detection Performance Metrics

| Metric | Before Remediation | After Remediation |
|---|---:|---:|
| True Positive | 4 | 0 |
| True Negative | 15 | 19 |
| False Positive | 0 | 0 |
| False Negative | 0 | 0 |
| Accuracy | 100% | 100% |
| Precision | 100% | N/A |
| Recall | 100% | N/A |
| F1-score | 100% | N/A |
| Specificity | 100% | 100% |
| Evaluation Coverage | 100% | 100% |
| Inconclusive scenarios | 0 | 0 |

Precision, Recall, and F1-score are undefined after remediation because their respective denominators are zero.

Across both experimental phases, the scanner correctly classified all 38 observations. These observations represent repeated evaluations of the same 19 scenarios rather than 38 independent test cases.

## 7. Software Quality Assurance

| Indicator | Week 9 | Week 10 |
|---|---:|---:|
| Automated tests | 91 | 117 |
| Covered statements | 325 | 403 |
| Total statements | 341 | 434 |
| Statement coverage | 95.31% | 92.86% |

All 117 automated tests passed successfully.

The metrics calculation module achieved 100% statement coverage, while the experimental evaluation module achieved 75.81% coverage.

The decrease in overall coverage is associated with the introduction of additional evaluation functionality, particularly command-line and file-handling operations.

## 8. Experimental Reproducibility

| Experimental Phase | Git Commit |
|---|---|
| Before Remediation | `f572179` |
| After Remediation | `6524264` |

The experimental reports are available in the following directories:

- [Before Remediation](before-remediation/)
- [After Remediation](after-remediation/)

Each directory contains:

- `bola-results.json`
- `bfla-results.json`
- `combined-results.json`
- `evaluation-results.json`
- `security-report.html`

## 9. Research Limitations

- The evaluation was conducted in a controlled local environment.
- The dataset contains a limited number of predefined testing scenarios.
- The scanner relies on known endpoints, user identities, roles, and resource ownership.
- The experimental scenarios focus on GET requests.
- Authentication-related scenarios are included as negative observations.
- The risk assessment model uses predefined likelihood and impact values.
- The results do not establish universal detection accuracy across arbitrary REST APIs.

## Performance Benchmark

A comparative benchmark was conducted to evaluate the execution time of manual and automated REST API access control testing after vulnerability remediation.

| Metric | Manual Testing | Automated Testing |
|---|---:|---:|
| Number of runs | 1 | 5 |
| Scenarios per run | 19 | 19 |
| HTTP status agreement | 100% | 100% |
| Execution time | Approximately 720 s | 0.37 s (mean) |
| Estimated speedup | Baseline | 1,946x |
| Estimated time reduction | Baseline | 99.95% |

The automated scanner successfully completed all 95 scenario executions across five runs without failures or vulnerability findings.

The manual benchmark was based on a single execution with an approximate duration. Therefore, the calculated speedup represents a preliminary estimate rather than a statistically validated performance improvement.

Detailed experimental methodology and benchmark results are available in the [Performance Benchmark](benchmark/README.md).

Raw experimental data:

- [Execution Times](benchmark/execution-times.csv)
- [Manual Testing Results](benchmark/manual-results.csv)
- 
## 10. Conclusion

The experimental evaluation demonstrated that the developed scanner successfully identified all four labeled access control violation scenarios before remediation and produced no false positive findings after remediation.

The results support the effectiveness of automated access control testing and remediation verification within the controlled experimental environment.