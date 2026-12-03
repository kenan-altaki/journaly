---
status: superseded by ADR-0029
supersedes: ADR-0006
---

> **Note (2026-10-17)**: Honoured, not reversed. The accessibility requirement below stands and is better served by ADR-0029's two independent 1D controls than by a 25-cell grid. The *measurement* rationale — that 5 steps match the limit of human self-report — is retired: the 44-day alpha confirmed self-report imprecision but located it in the user's aim rather than in the scale, and ADR-0029 removes the grid's measurement authority entirely. The 5×5 discretisation turns out to have been an implementation of a constraint rather than the constraint itself.

# Discrete 5x5 Affect Grid as Universal Default

Continuous 2D coordinates provide excessive precision that exceeds human emotional self-reporting accuracy while creating an accessibility divide between touch gestures and assistive screen readers. Journaly standardizes on a discrete 5×5 stepped grid (Energy × Valence, 25 discrete cells) as the universal primary input for all users, guaranteeing natural keyboard and screen reader parity without requiring a separate "accessible" mode. Internally and in SQLite persistence, the 25 cells are represented as normalized discrete floating-point values: valence $\in \{-1.0, -0.5, 0.0, 0.5, 1.0\}$ and energy $\in \{-1.0, -0.5, 0.0, 0.5, 1.0\}$, centered at Homeostasis $(0.0, 0.0)$ to cleanly align with circumplex mathematics without translation overhead.
