# Map: Affect Grid Granularity and Emotion Descriptors

Empirical evaluation and prototyping of Affect Grid resolution (5×5 vs. 7×5 vs. 7×7) and per-cell Emotion Descriptor palettes to optimize emotional granularity, cognitive clarity, and sub-5-second check-in speed.

## Decisions-so-far

- **2026-09-09 — Prototype 2 Granite Architecture Settled**:
  - Adopted multi-variant floating UI switcher on `prototype/ui-granularity-variants` off `prototype/fastapi-alpha-runner`.
  - Variants: 5×5 (25 discrete palettes), 7×5 (valence-stretched), 7×7 (high resolution).
  - Descriptor policy: Curated 2–3 precise adjectives per grid cell with instant fast-log affordance.
  - Sourced from Alpha UX Feedback ([alpha-prototype-feedback/issues/01-raw-ux-feedback.md](../alpha-prototype-feedback/issues/01-raw-ux-feedback.md)).

## Notes

- Preserves single-coordinate invariance per [ADR-0026](../../docs/adr/0026-single-coordinate-affect-grid-invariance-and-rapid-multi-entry.md).
- Adjectives must be clinically validated against Russell's Circumplex Model and Barrett's Emotional Granularity scaffolding.

## Fog

- Issue 01 (multi-variant grid prototype implementation) ready for agent on `prototype/ui-granularity-variants`.
