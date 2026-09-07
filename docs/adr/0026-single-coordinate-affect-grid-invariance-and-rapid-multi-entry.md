---
status: accepted
---

# Single-Coordinate Affect Grid Invariance and Rapid Multi-Entry

Alpha dogfooding raised the question of whether emotional ambivalence (e.g., feeling acute anxiety and high excitement simultaneously) should be supported by allowing users to select multiple cells on the 5×5 Affect Grid.

Journaly strictly mandates that every Momentary Emotion check-in represents exactly **one discrete coordinate pair** $(v, e) \in \{-1.0, -0.5, 0.0, 0.5, 1.0\}^2$, rejecting multi-cell selection in favor of **Rapid Multi-Entry** and **cross-spectrum Emotion Descriptors**:

1. **Theoretical & Psychometric Integrity**: In Russell's circumplex model (Russell 1980, 2003), core affect is a unitary, instantaneous neurophysiological state. Multi-cell selection breaks WAI-ARIA 1.2 screen reader grid accessibility (ADR-0018) and induces decision paralysis, destroying the sub-5-second interaction budget.
2. **Attribution Engine Preservation**: In the Trigger Matrix (`compute_trigger_matrix`), multi-coordinate entries trigger catastrophic **vector cancellation**: averaging opposing valences ($(1.0) + (-1.0) = 0.0$) wipes out factor deltas ($\Delta V \to 0$), falsely indicating zero emotional impact. Distributing unassigned coordinates across attached factors explodes error variance and destroys statistical power.
3. **Rapid Multi-Entry**: Real-world ambivalence is stimulus-specific (e.g., excitement about `Growth` vs. dread regarding `Work`). Users can record consecutive discrete Momentary Emotions in rapid succession with zero friction or navigation penalties, cleanly partitioning causal attribution in the Trigger Matrix.
4. **Cross-Spectrum Descriptors**: For integrated ambivalent moments (e.g., bittersweetness) captured in a single check-in, users anchor core affect to a single coordinate (or Homeostasis) while selecting multi-adjective granularity across positive and negative zone vocabularies.
