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

## Fog

- Issue 01 resolved. Awaiting dogfooding feedback to determine winning variant.
