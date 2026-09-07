# Map: Emotional Ambivalence Research

Investigation into emotional ambivalence, circumplex core affect mathematics, ecological momentary assessment (EMA) methodologies, human-computer interaction (HCI) friction, and statistical attribution validity for Journaly.

## Decisions-so-far

- **2026-09-07 — Single-Coordinate Affect Grid Invariance & Rapid Multi-Entry Check-Ins Validated**:
  - Investigated Russell's circumplex model (Russell 1980, 2003), Evaluative Space Model (Cacioppo & Berntson 1994, 1999; Larsen et al. 2001, 2009), Barrett's Conceptual Act Theory (2006, 2017), and modern EMA frameworks (Apple HealthKit iOS 17/18, Yale *How We Feel*).
  - Rejected multi-cell selection on the 5×5 Affect Grid: violates the mathematical definition of instantaneous core affect as a single vector $(v, e)$, destroys WAI-ARIA 1.2 grid accessibility (ADR-0018), induces decision paralysis, and causes catastrophic vector cancellation ($\Delta V \to 0$) in the Trigger Matrix.
  - Validated **Permissive Rapid Multi-Entry**: Real-world ambivalence is stimulus-specific (e.g., joy regarding `Partner` vs. anxiety regarding `Work`). Steering users to log consecutive discrete check-ins cleanly separates causal context attribution, eliminates factor cross-talk, preserves unbiased sample accumulation ($N$), and maintains a sub-5-second interaction budget.
  - Validated **Cross-Spectrum Emotion Descriptors**: For single-entry ambivalence (e.g. bittersweet moments), users anchor core affect to a single coordinate (or Homeostasis) while selecting multi-adjective granularity across positive and negative zone vocabularies.
  - Full research document: [emotional-ambivalence-and-multi-entry.md](file:///home/kenan/Documents/MTI/journaly/docs/research/emotional-ambivalence-and-multi-entry.md).
  - Child ticket resolved: [01-research-emotional-ambivalence-and-multi-entry.md](file:///home/kenan/Documents/MTI/journaly/.scratch/emotional-ambivalence-research/issues/01-research-emotional-ambivalence-and-multi-entry.md).

## Notes

- Vector cancellation proof: Averaging opposing valence coordinates within an entry $(+1.0) + (-1.0) = 0.0$ neutralizes net factor delta ($\Delta V \to 0$), producing severe Type II error (masking acute emotional drivers).
- Distributing unassigned multi-coordinates across attached context factors explodes within-factor error variance, degrades $t$-statistics, inflates $p$-values, and violates observation independence (i.i.d.).
- Rapid consecutive check-ins maintain discrete sample counts ($N \to N + 2$), accelerating progression toward statistical confidence ($N \ge 10$ for "Robust" in the Trigger Matrix).

## Fog

*(None — all immediate research questions resolved).*
