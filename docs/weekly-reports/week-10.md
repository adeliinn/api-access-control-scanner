# Week 10 — Experimental Evaluation and Performance Analysis

## Current Progress

- Developed a labeled experimental dataset containing 19 BOLA and BFLA test scenarios.
- Established Ground Truth labels through source code analysis and access control policy verification.
- Implemented automated calculation of Accuracy, Precision, Recall, F1-score and Specificity.
- Implemented confusion matrix calculation and experimental result validation.
- Conducted comparative experiments before and after vulnerability remediation.
- Successfully detected all four predefined vulnerable scenarios before remediation, with no false positives or false negatives.
- Confirmed zero vulnerability findings after remediation.
- Expanded the automated test suite from 91 to 117 tests.
- Successfully completed all 117 automated tests with 92.86% statement coverage.
- Conducted five automated performance benchmark runs with a mean execution time of 0.37 seconds.
- Conducted a manual testing benchmark using Postman with an approximate execution time of 12 minutes.
- Estimated a preliminary speedup of approximately 1,946x compared with manual testing.
- Documented experimental results, methodology and research limitations.
- Restored the intentionally vulnerable demonstration endpoints for local security research.
- Restricted API network exposure to the loopback interface.
- Successfully completed final integration testing across all 19 scenarios.
- Updated project documentation with experimental findings and performance evaluation results.

## Next Steps

- Consolidate research findings and formulate final conclusions.
- Analyze the effectiveness and limitations of the proposed detection approach.
- Finalize the research methodology and experimental evaluation chapters.
- Prepare scientific visualizations for the dissertation.
- Prepare the final project demonstration and presentation.