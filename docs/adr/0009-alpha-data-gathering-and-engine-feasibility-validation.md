---
status: accepted
relates to: ADR-0013, ADR-0023
---

# Alpha Data Gathering and Engine Feasibility Validation

To avoid delivering noisy, statistically ungrounded insights to end users, Journaly phases its analytical rollouts: Phase 1 functions as a 30-day solitary alpha data collection period. An internal Engine Diagnostic view exposes sample size, variance, and correlation significance ($p < 0.05$) to mathematically validate the Trigger Matrix, Recovery Latency, and Safety Card distress threshold algorithms (ADR-0013) before releasing them to closed beta.
