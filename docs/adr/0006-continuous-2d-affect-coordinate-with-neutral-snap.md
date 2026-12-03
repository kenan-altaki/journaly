---
status: superseded by ADR-0018, partially revived by ADR-0029
---

> **Note (2026-10-17)**: ADR-0029 reintroduces continuous aiming, and this ADR's neutral snap reappears as the minimum-range dead zone around Homeostasis — arrived at independently, from the opposite direction. The continuous *input* described here returns; the continuous *measurement* does not, since the stored coordinate now derives from the Emotion Descriptor.

# Continuous 2D Affect Coordinate with Neutral Snap

To avoid the artificial polarity of discrete binary quadrant grids while supporting mathematical trend analysis, Journaly captures Momentary Emotions as a continuous two-dimensional coordinate on a Valence × Energy plane (`[-1.0, 1.0]^2`). The interface features a subtle haptic snap-to-center at `(0, 0)` to allow effortless selection of biological homeostasis and neutral baseline states without forcing an artificial lean.
