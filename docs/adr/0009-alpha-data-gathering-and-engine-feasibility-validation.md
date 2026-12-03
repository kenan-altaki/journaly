---
status: accepted
amended by: ADR-0032
relates to: ADR-0013, ADR-0023
---

> **Answer (2026-10-17)**: **Feasible.** Across 44 days and 112 Momentary Emotions, 6 of 15 context factors reached $N \ge 10$. ADR-0032 replaces the 30-day gate with a power-per-factor gate and splits engine soundness from per-row trustworthiness, so factors that are rarely or never encountered no longer block completion. Two caveats the alpha exposed: `Sleep`'s apparent $N = 10$ was 9 system-attached artefacts over 1 genuine selection, and the sub-5-second criterion has zero evidence because tap latency was displayed but never persisted.

> The divergence between Predicted Daily Score and subjective Daily Mood described below is additionally promoted to Journaly's only available convergent-validity check on affect labelling — see [the problem statement](../problem-statement.md).

# Alpha Data Gathering and Engine Feasibility Validation

To avoid delivering noisy, statistically ungrounded insights to end users, Journaly phases its analytical rollouts: Phase 1 functions as a 30-day solitary alpha data collection period. An internal Engine Diagnostic view exposes sample size, variance, and correlation significance ($p < 0.05$) to mathematically validate the Trigger Matrix, Recovery Latency, and Safety Card distress threshold algorithms (ADR-0013) before releasing them to closed beta.
