# Spec: Prototype 3 — Polar Affect Capture

## Purpose

Prototype 3 exists to answer one question: **does polar capture produce reliable, discriminating affect labels — including when the user is least able to introspect?**

It is not a UI exploration. Every feature below is either an instrument or the thing being instrumented. Scope is governed by [`docs/problem-statement.md`](../../docs/problem-statement.md); anything not serving reliability or discrimination is out.

## Input model ([ADR-0029](../../docs/adr/0029-polar-affect-model-with-descriptor-direction-and-user-intensity.md))

| Control | Meaning | Supplied by |
| :--- | :--- | :--- |
| Bearing $\theta$ | which feeling | user aims, descriptor decides |
| Intensity $r$ | how much | user |
| Breadth $\rho$ | how precisely named | user |

1. **Two independent 1D controls** for bearing and intensity — not a 2D drag. This is what preserves ADR-0018's accessibility requirement; a drag gesture would forfeit it.
2. **Aim is a query.** The aimed point is stored as the Approach Coordinate and never read by the engines.
3. **Breadth selects candidates.** The query region overlaps every Descriptor Border within $\rho$; all overlapped descriptors are offered.
4. **One primary, many labels.** The user confirms exactly one Primary Descriptor, which supplies the canonical bearing, plus any number of Co-present Labels carrying no coordinate authority.
5. **Homeostasis is a single tap**, outside the aiming surface. It is the only legitimate bare coordinate log.
6. **Definitions on demand.** Every descriptor carries a plain-language gloss, surfaced by long-press only — never inline.

## Descriptor data ([ADR-0030](../../docs/adr/0030-lexicon-derived-descriptor-coordinates-with-measured-borders.md))

- Centres and borders derived from a published valence/arousal norms lexicon, rescaled to $[-1, 1]$. Border radius comes from the published rating standard deviation.
- Overrides are an explicit list with a written reason each. Zero silent re-placements — that failure is what produced the round-4 finding.
- Descriptors whose borders cover an implausibly large share of the plane are cut, not tuned.

## Instrumentation — mandatory, and the reason Prototype 2 half-failed

Prototype 2 displayed tap latency and never wrote it anywhere. Nothing in Prototype 3 ships until its measurement is persisted.

Per check-in, persist:
- Every click/tap event on the aiming surface and on descriptors, timestamped and ordered — granular enough to reconstruct the search path.
- Approach Coordinate, Primary Descriptor, Co-present Labels, Intensity, Breadth.
- Total time to confirm, and number of revisions before confirming.
- `prototype` provenance and factor `source` per [ADR-0032](../../docs/adr/0032-measurement-provenance-and-statistical-power-gating.md).

## What must be measured

**New hypotheses:**
1. **Reliability** — does the same felt state yield the same descriptor? Measured as the spread of Approach Coordinates for repeat uses of a descriptor, and as the approach-vs-canonical drift.
2. **Discrimination** — does separating intensity from bearing resolve the reported "disconnect between coordinate and descriptor"?
3. **Breadth** — does a user-controlled candidate set beat a fixed one, and what breadth do people settle at?
4. **Ambivalence detection** — how often are Co-present Labels distant in affect space, and does that match the subject's reported experience?

**Re-validations — does the earlier finding survive time?**
5. **Reliability vs. $|v|$** — the binding constraint. Does label selection degrade at the extremes, where ADR-0013 depends on it? Compute the baseline on existing alpha data before Prototype 3 runs.
6. **Check-in latency** — the sub-5-second budget, measured for the first time. Secondary to reliability.
7. **Trigger Matrix power** — does the long tail reach $N \ge 3$ with provenance gating in force, now that `Sleep` is known to be $N = 1$?
8. **Variant preference vs. inertia** — 44 days of apparent 7×7 preference were uncontrolled. Any preference claim here must come from assigned conditions, not chosen ones.

## Explicitly out of scope

- **The three-way grid rotation trial is cancelled.** It was designed to answer a measurement question that ADR-0029 abolished; cells no longer exist. Its discipline is retained — forced conditions, granular events, persisted timings — and pointed at the model above.
- **No historical data is mutated.** Recomputed coordinates go to new columns. Intensity is left null for historical rows; no value is inferred.
- **Journaling is kept but not studied.** It costs nothing, keeps the subject logging daily, and is the only qualitative record of *why* a label felt wrong. No journaling hypothesis is tested — the single available subject confounds it (ADR-0028).
