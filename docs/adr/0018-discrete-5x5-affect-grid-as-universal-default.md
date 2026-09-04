---
status: accepted
supersedes: ADR-0006
---

# Discrete 5x5 Affect Grid as Universal Default

Continuous 2D coordinates provide excessive precision that exceeds human emotional self-reporting accuracy while creating an accessibility divide between touch gestures and assistive screen readers. Journaly standardizes on a discrete 5×5 stepped grid (Energy × Valence, 25 discrete cells) as the universal primary input for all users, guaranteeing natural keyboard and screen reader parity without requiring a separate "accessible" mode. Internally and in SQLite persistence, the 25 cells are represented as normalized discrete floating-point values: valence $\in \{-1.0, -0.5, 0.0, 0.5, 1.0\}$ and energy $\in \{-1.0, -0.5, 0.0, 0.5, 1.0\}$, centered at Homeostasis $(0.0, 0.0)$ to cleanly align with circumplex mathematics without translation overhead.
