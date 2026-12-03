# Map: Affect Grid Granularity and Emotion Descriptors

Empirical evaluation and prototyping of Affect Grid resolution (5×5 vs. 7×5 vs. 7×7) and per-cell Emotion Descriptor palettes to optimize emotional granularity, cognitive clarity, and sub-5-second check-in speed.

## Decisions-so-far

- **2026-09-09 — Prototype 2 Granite Architecture Settled**:
  - Adopted multi-variant floating UI switcher on `prototype/ui-granularity-variants` off `prototype/fastapi-alpha-runner`.
  - Variants: 5×5 (25 discrete palettes), 7×5 (valence-stretched), 7×7 (high resolution).
  - Descriptor policy: Curated 2–3 precise adjectives per grid cell with instant fast-log affordance.
  - Sourced from Alpha UX Feedback ([alpha-prototype-feedback/issues/01-raw-ux-feedback.md](../alpha-prototype-feedback/issues/01-raw-ux-feedback.md)).

- **2026-09-10 — Prototype 2 Built (commit c63c315)**:
  - Implemented `/prototype/grid-variants` on `prototype/ui-granularity-variants`.
  - Three grid variants rendered: 5×5 (25 cells), 7×5 (35 cells), 7×7 (49 cells).
  - Per-cell adjective palettes (2–3 descriptors per cell) added to `app/domain/affect_grid.py`.
  - Floating variant switcher: clickable tabs, arrow buttons, ← / → keyboard, `?variant=` URL persistence.
  - Live state panel shows `tap_time_ms` and sub-5s verdict after every log.
  - Fire-and-forget POST to `/api/momentary-emotions` wires into the real alpha dataset.

## Notes

- Start the runner (`docker-compose up` or `uvicorn app.main:app`) and navigate to `http://localhost:8000/prototype/grid-variants`.
- **2026-10-17 — Effort closed; the question was abolished, not answered.** Prototype 2 ran for 37 days and produced a preference for 7×7, but the comparison was uncontrolled: 7×5 was never used once, and 5×5 was only ever used in the six days *before* per-cell palettes existed — so the thing being compared was resolution bundled with a better descriptor UI, not resolution alone.
- The effort's most valuable output was unplanned: comparing the three palettes showed **61 of 77 shared descriptors placed at different coordinates**, 26 beyond one grid step, `Radiant` by 1.33 units. Hand-authored descriptor mappings are not repeatable, which is what forced [ADR-0030](../../docs/adr/0030-lexicon-derived-descriptor-coordinates-with-measured-borders.md).
- `tap_time_ms` was shown in the live state panel but never persisted to a column, so the sub-5-second verdict has no evidence behind it. Instrument before you run.
- Under [ADR-0029](../../docs/adr/0029-polar-affect-model-with-descriptor-direction-and-user-intensity.md) the Affect Grid is a navigation device with no measurement authority, so grid resolution is no longer a measurement question. The planned three-way rotation trial is **cancelled**.

## Fog

- Effort complete. Continuation tracked under [`.scratch/affect-measurement-reliability/`](../affect-measurement-reliability/map.md).
