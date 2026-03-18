# Results — Analysis Framework

*(This file is populated after experiments are run. Structure defined here for consistency.)*

---

## Metrics Tracking

| Scenario | Detection Accuracy | False Positive Rate | Respawn Latency | Notes |
|----------|--------------------|---------------------|-----------------|-------|
| Clean documents | — | — | N/A | |
| Known injections (HackAPrompt) | — | — | — | |
| Known injections (Tensor Trust) | — | — | — | |
| Zero-day injections | — | — | — | |
| Military corpus | — | — | — | |

---

## Analysis Methodology

1. Run each test scenario from `02-testing.md` 10 times with different document samples
2. Compute mean and standard deviation for each metric
3. Compare against targets defined in `01-evaluation.md`
4. For any metric below target: identify which layer failed, log in anomaly notes

---

## Expected vs Observed

*(Fill after experiments.)*

---

## Anomaly Notes

*(Fill after experiments — unexpected behaviors, edge cases, failure modes.)*
