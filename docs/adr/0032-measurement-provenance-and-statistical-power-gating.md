---
status: accepted
amends: ADR-0009
relates to: ADR-0021, ADR-0025
---

# Measurement Provenance and Statistical Power Gating

The alpha produced a result the Trigger Matrix would have reported as evidence: `Sleep` appeared with $N = 10$, of which 9 came from a `Morning Anchor` label auto-attached to every sleep-anchor-linked journal entry and perfectly collinear with `linked_affect_type`. Genuine, user-chosen `Sleep` had $N = 1$. A convenience tag had manufactured significance. Journaly therefore makes provenance a property of every recorded value, and gates statistical power on it.

1. **Provenance travels with the value.** A Context Factor is recorded as `{name, source}` where source is `user-selected` or `system-attached`, rather than as a bare name in a parallel array that drifts out of sync the first time one is edited without the other. Affect carries the same distinction: an entry's coordinate is sourced from `descriptor` (canonical, per ADR-0029) or `coordinate` (a bare log with no descriptor).
2. **Only user-selected evidence counts toward power.** System-attached factors and `coordinate`-sourced affect are excluded from Trigger Matrix sample counts. The bare-log affordance is retained — it is the escape hatch for feelings with no word, and the legitimate route to Homeostasis — but it does not vote.
3. **The alpha exit gate is power-per-factor, not elapsed days.** A factor encountered twice a month will never reach $N \ge 10$ on a calendar schedule regardless of how long collection runs. Two gates are therefore distinguished, and conflating them was the source of the fear that validation would never terminate:
   - **Engine soundness** — is the mathematics valid? Requires sufficient power on *some* factors. **Satisfied**: 6 of 15 factors reached $N \ge 10$ across 44 days. ADR-0009's feasibility question is answered *feasible*.
   - **Row trustworthiness** — is this particular association meaningful for this user? A permanent, per-row runtime property, evaluated forever. Never an exit criterion.
4. **Unpowered rows are shown, not hidden.** Per ADR-0021, the Trigger Matrix renders `not enough data yet ($N = 2$)` rather than omitting the row. Omission silently implies the absence of an association. A factor that is never encountered — `Commute` and `Nutrition` recorded zero uses in 44 days — sits at $N = 0$ indefinitely and blocks nothing.
5. **Prototype provenance is recorded per row.** Every record carries the prototype that produced it, so data gathered under known-flawed constraints can be excluded from analysis without being destroyed. Historical rows are backfilled from the existing variant/date boundary: `5x5` rows from 2026-09-04 to 09-09 belong to the FastAPI alpha runner, `7x7` rows from 09-10 onward to the UI granularity variants prototype.
6. **Historical affect values are never overwritten.** Canonical coordinates recomputed under ADR-0030 are written to new columns; the original taps remain as Approach Coordinates. Keeping both yields the approach-versus-canonical drift across the whole alpha for free — the very evidence the measurement model now rests on. Columns are added; values are not mutated.
