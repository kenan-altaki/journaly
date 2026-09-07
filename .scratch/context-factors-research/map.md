# Map: Context Factors Research

Investigation into situational context factor ontologies, romantic life categorization, personal growth representation, and tag architecture for Journaly.

## Decisions-so-far

- **2026-09-07 — Context Factor Taxonomy and Ontologies Resolved**:
  - Investigated canonical ESM/EMA frameworks (Larson & Csikszentmihalyi, 1983; Kahneman et al., 2004 DRM; Rauthmann et al., 2014 DIAMONDS; Apple HealthKit iOS 17/18).
  - Recommended replacing ambiguous/restrictive `Intimacy` with dual **`Partner`** and **`Dating`** factors (or unified **`Romance`**).
  - Recommended pairing **`Growth`** (eudaimonic mastery/milestones) with **`Mindfulness`** (contemplative parasympathetic restoration) to prevent affective cancellation in the Trigger Matrix.
  - Recommended a **3-Tier Hybrid Architecture**: Tier 1 curated canonical chips (15 factors, sub-5-second friction, pooled attribution), Tier 2 user custom `#tags`, and Tier 3 optional rollup aliasing.
  - Full research document: [context-factor-taxonomies.md](file:///home/kenan/Documents/MTI/journaly/docs/research/context-factor-taxonomies.md).
- **2026-09-07 — ADR-0025 Accepted (15-Factor Canonical Context Taxonomy)**:
  - Formally adopted 15 canonical factors: `Work`, `Chores`, `Social`, `Family`, `Partner`, `Dating`, `Solitude`, `Sleep`, `Exercise`, `Health`, `Nutrition`, `Growth`, `Mindfulness`, `Hobbies`, `Commute`.
  - Replaced `Intimacy` with `Partner` and `Dating`.
  - Split restorative practice out of `Growth` into `Mindfulness`.
  - Added `Chores` for domestic administration.
  - Decided on automated SQLite data migration rewriting `"Intimacy"` $\to$ `"Partner"`.
- **2026-09-07 — Execution Scope & UI Layout Settled**:
  - Scope: Phase 1 focused execution (15 canonical factors, UI update, SQLite migration rewriting `"Intimacy"` $\to$ `"Partner"`). Tier 2 custom `#tags` deferred to future phase.
  - UI Presentation: Compact categorized layout with micro-subheadings (`Duty`, `People`, `Body`, `Mind`, `Life`) to give semantic visual structure while maintaining minimal vertical height and sub-5-second friction.
  - Frontier empty; ready for implementation.

## Notes

- The Trigger Matrix engine relies on baseline delta shifts ($\Delta V, \Delta E$). Maintaining high sample density per factor ($N \ge 10$) is essential for statistical confidence intervals ($p < 0.05$).
- In mobile viewports, limiting canonical factors to 14–16 chips maintains sub-5-second interaction times without vertical scrolling.

## Fog

*(None — all immediate design questions resolved).*
