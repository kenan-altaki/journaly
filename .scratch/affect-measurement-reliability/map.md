# Map: Affect Measurement Reliability

The core effort. Everything else in Journaly is downstream of the question in [`docs/problem-statement.md`](../../docs/problem-statement.md): can a person label how they feel, repeatedly, over months, reliably enough that the engines built on top are computing on signal rather than noise?

Coordinates Prototype 3.

## Decisions-so-far

- **2026-10-17 — Alpha concluded (44 days) and the approach was reframed**:
  - The 30-day N-of-1 alpha ran 44 days: 112 Momentary Emotions, 29 Daily Moods, 24 Sleep Anchors, 130 Journal Entries. Source feedback: [`prototype-feedback.md`](../../prototype-feedback.md).
  - **The mistake the alpha exposed was ordering, not design**: 28 ADRs existed before the problem being solved had ever been written down, roughly a third of them decisions about a measurement instrument with no recorded requirements. Problem statement written; the affected ADRs marked `provisional` rather than mass-superseded.
  - **"Accurate" replaced by reliability + discrimination.** Accuracy has no referent for emotion. Validity is checked by the one external signal available: Predicted Daily Score vs. subjective Daily Mood divergence (ADR-0009).
  - **Reliability under low introspective capacity outranks speed.** Alpha feedback located the failure in mental state at selection time, not in latency. Make it work, then make it fast.
  - Polar affect model ratified ([ADR-0029](../../docs/adr/0029-polar-affect-model-with-descriptor-direction-and-user-intensity.md)): bearing picks *which*, intensity says *how much*, breadth says *how precisely named*. Affect Grid demoted to a navigation device.
  - Descriptor coordinates and borders derived from published affective-norms lexica ([ADR-0030](../../docs/adr/0030-lexicon-derived-descriptor-coordinates-with-measured-borders.md)).
  - Occurrence/record timestamps separated across all four streams ([ADR-0031](../../docs/adr/0031-separated-occurrence-and-record-timestamps.md)).
  - Measurement provenance and power gating ratified ([ADR-0032](../../docs/adr/0032-measurement-provenance-and-statistical-power-gating.md)); ADR-0009's feasibility question answered **feasible**.
  - Full spec for Prototype 3: [spec.md](spec.md).

## Notes

- **Three findings the alpha was not looking for, which mattered most:**
  1. Descriptor placement was unstable across the author's own palettes — 61 of 77 shared words placed at different coordinates, 26 beyond one grid step, `Radiant` by 1.33 units. This is what killed hand-authored mappings.
  2. `Morning Anchor` was perfectly collinear with `linked_affect_type = 'sleep_anchor'`, inflating `Sleep` from a genuine $N = 1$ to a reported $N = 10$. A convenience tag had manufactured significance.
  3. `tap_time_ms` was displayed in the live panel and never persisted to a column, so 44 days produced zero evidence on the sub-5-second criterion. **Instrument before you run.**
- Historical rows are never mutated. Recomputed values go to new columns; original taps survive as Approach Coordinates.

## Fog

- Lexicon selection (NRC-VAD vs. Warriner et al.) not yet made — see [01-lexicon-selection-and-palette-derivation.md](issues/01-lexicon-selection-and-palette-derivation.md).
- Does reliability degrade as $|v|$ rises? Computable from existing alpha data; nobody has run it.
- Intensity cannot be backfilled, so the 44-day dataset can validate bearing stability but not intensity.
- Second subject blocked behind Vault export + written consent (ADR-0023). Every preference-level finding stays unvalidated until then.
