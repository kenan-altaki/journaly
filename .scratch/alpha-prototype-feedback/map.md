# Map: Alpha Prototype Feedback

30-day N-of-1 solitary dogfooding alpha ([ADR-0023](../../docs/adr/0023-n-of-1-solitary-dogfooding-alpha.md)) on the FastAPI alpha runner (`prototype/fastapi-alpha-runner`). This effort tracks UX observations, decisions, and open research questions arising from the alpha, to be used as input for subsequent prototypes and product decisions.

## Decisions-so-far

- **2026-09-09 — Round 1 UX Grilling Decisions (day 7 of alpha)**:
  - Adopted OhLife-style local notification pattern for Daily Mood: two-nudge bounded cadence (Bedtime − 3h invitation, Bedtime − 30m accountability nudge). Retrospective Log eligibility begins after midnight; hard cutoff at midday the following day (per ADR-0014).
  - Adopted opt-in accountability reminders for morning Sleep Anchor and evening Daily Mood windows. Strictly rejects coercive locking, mandatory gating, or forced meditation.
  - Prototype 2 scope confirmed: multi-variant UI prototype for Affect Grid granularity (5×5 per-cell palettes vs. 7×5 vs. 7×7). Full spec: [spec.md](../spec.md).
  - Context Factor UI grouping deferred to research ([02-research-context-factor-grouping.md](issues/02-research-context-factor-grouping.md)).
  - Traditional journaling hierarchy deferred to future discussion ([03-discussion-traditional-journaling-hierarchy.md](issues/03-discussion-traditional-journaling-hierarchy.md)).
  - Full source: [01-raw-ux-feedback.md](issues/01-raw-ux-feedback.md).

- **2026-09-09 — Round 2 UX Grilling Decisions (day 7 of alpha)**:
  - Sleep Anchor: local notification at target wake time with first-device-unlock detection; direct 1-tap "Record Dream" affordance for hypnopompic recall.
  - Descriptor granularity: curated 2–3 precise adjectives per grid cell; instant fast-log on adjective selection.
  - Prototype 2 hosted on `prototype/ui-granularity-variants` branch off `prototype/fastapi-alpha-runner`.

## Notes

- Alpha is in-progress (30-day N-of-1). This map will grow as observations accumulate.
- Lessons learned from the FastAPI alpha runner prototype are to be captured here; implementation details of the prototype itself are documented on the `prototype/*` branches, not on `master`.
- The handoff skill (`/handoff`) should be used at alpha conclusion to compact findings into a formal lessons-learned document.

## Fog

- Prototype 2 (UI granularity variants) not yet built.
- Issue 02 (context factor grouping UI) open and ready for agent.
- Issue 03 (traditional journaling hierarchy) open, pending future design phase.
