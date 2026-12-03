---
status: provisional
---

> **Note (2026-10-17)**: Provisional pending re-validation against [the problem statement](../problem-statement.md). The attribution mathematics is unchanged, but its input is: under ADR-0029 and ADR-0032 the coordinates it consumes are descriptor-derived and provenance-gated. Baseline-delta attribution is what makes ADR-0030's stability-over-objectivity trade acceptable — deltas are invariant to a consistent offset.

# Baseline Delta and Lag-1 Event Attribution

To differentiate between instantaneous situational triggers and delayed cumulative stressors without requiring heavy cloud machine learning, Journaly employs a dual-scale statistical attribution engine on-device. Acute impacts are calculated as delta shifts from the user's rolling 14-day baseline immediately following a tagged event, while multi-day carryover effects are evaluated using a cross-day Lag-1 correlation matrix.
