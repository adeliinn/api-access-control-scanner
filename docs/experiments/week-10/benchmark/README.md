# Manual vs Automated Security Testing Benchmark

## Objective

The objective of this experiment was to compare the execution time of manual and automated REST API access control testing.

## Experimental Methodology

Both testing approaches used the same local REST API after vulnerability remediation and the same dataset of 19 predefined test scenarios, including 9 BOLA and 10 BFLA scenarios.

Automated testing was performed using the developed Python scanner. Manual testing was performed using Postman.

Five automated executions and one manual execution were conducted.

## Automated Testing Results

| Run | Execution Time (s) |
|---|---:|
| 1 | 0.57 |
| 2 | 0.32 |
| 3 | 0.32 |
| 4 | 0.32 |
| 5 | 0.32 |
| Mean | 0.37 |
| Median | 0.32 |
| Minimum | 0.32 |
| Maximum | 0.57 |

All five automated runs were successfully validated, resulting in 95 successful scenario executions with no failures or vulnerability findings.

## Manual Testing Results

- Total scenarios: 19
- Matching HTTP status codes: 19
- Unexpected HTTP status codes: 0
- Estimated execution time: approximately 720 seconds
- Minimum API response time: 28 ms
- Maximum API response time: 121 ms

## Comparative Results

| Metric | Manual | Automated |
|---|---:|---:|
| Number of runs | 1 | 5 |
| Scenarios per run | 19 | 19 |
| HTTP status agreement | 100% | 100% |
| Execution time (s) | Approximately 720 | 0.37 (mean) |
| Estimated speedup | Baseline | 1,946x |
| Estimated time reduction | Baseline | 99.95% |

## Experimental Limitations

- The manual benchmark was based on a single execution.
- Manual execution time was approximate rather than precisely measured.
- Manual testing performance depends on operator experience.
- The experiment was conducted in a controlled local environment.
- Manual and automated reporting formats were not identical.
- Full equivalence of preliminary authentication and response-content checks was not independently verified.
- The estimated speedup cannot be generalized to arbitrary REST APIs.

## Conclusion

The preliminary benchmark demonstrates the potential of automated access control testing to substantially reduce execution time and repetitive manual effort while maintaining agreement with expected HTTP status codes across the predefined experimental scenarios.