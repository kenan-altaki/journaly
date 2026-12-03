# Map: Alpha Prototype Feedback

30-day N-of-1 solitary dogfooding alpha ([ADR-0023](../../docs/adr/0023-n-of-1-solitary-dogfooding-alpha.md)) on the FastAPI alpha runner (`prototype/fastapi-alpha-runner`). This effort tracks UX observations, decisions, and open research questions arising from the alpha, to be used as input for subsequent prototypes and product decisions.

## Decisions-so-far

- **2026-09-09 — Round 1 UX Grilling Decisions (day 7 of alpha)**:
  - Adopted OhLife-style local notification pattern for Daily Mood: two-nudge bounded cadence (Bedtime − 3h invitation, Bedtime − 30m accountability nudge). Retrospective Log eligibility begins after midnight; hard cutoff at midday the following day (per ADR-0014).
  - Adopted opt-in accountability reminders for morning Sleep Anchor and evening Daily Mood windows. Strictly rejects coercive locking, mandatory gating, or forced meditation.
  - Prototype 2 scope confirmed: multi-variant UI prototype for Affect Grid granularity (5×5 per-cell palettes vs. 7×5 vs. 7×7). Full spec: [spec.md](spec.md).
  - Context Factor UI grouping deferred to research ([02-research-context-factor-grouping.md](issues/02-research-context-factor-grouping.md)).
  - Traditional journaling hierarchy deferred to future discussion ([03-discussion-traditional-journaling-hierarchy.md](issues/03-discussion-traditional-journaling-hierarchy.md)).
  - Full source: [01-raw-ux-feedback.md](issues/01-raw-ux-feedback.md).

- **2026-09-09 — Round 2 UX Grilling Decisions (day 7 of alpha)**:
  - Sleep Anchor: local notification at target wake time with first-device-unlock detection; direct 1-tap "Record Dream" affordance for hypnopompic recall.
  - Descriptor granularity: curated 2–3 precise adjectives per grid cell; instant fast-log on adjective selection.
  - Prototype 2 hosted on `prototype/ui-granularity-variants` branch off `prototype/fastapi-alpha-runner`.

- **2026-09-10 — Three Core Pillars Decomposed into Dedicated Epics**:
  - Issue 02 resolved and decomposed into two dedicated epics: Context Factor Grouping ([`.scratch/context-factor-grouping/`](../context-factor-grouping/map.md)) and Non-Punitive Discipline ([`.scratch/non-punitive-discipline/`](../non-punitive-discipline/map.md)).
  - Affect Grid Granularity and Emotion Descriptors elevated to dedicated epic ([`.scratch/affect-grid-granularity/`](../affect-grid-granularity/map.md)) coordinating Prototype 2 (`prototype/ui-granularity-variants`).
  - Ratified [ADR-0027](../../docs/adr/0027-bounded-nudges-and-pinned-factor-reminders.md) governing Bounded Nudges and Pinned Context Factors.

- **2026-09-10 — Traditional Journaling vs. Affect Check-in UI Hierarchy Settled ([ADR-0028](../../docs/adr/0028-titleless-journaling-ambient-prompts-and-timeline-hierarchy.md))**:
  - Adopted unified Timeline tab with central multi-action sheet (`+`) providing distinct entry doors for unconstrained journal authoring alongside momentary affect check-ins and contextual anchors.
  - Eliminated titles completely from `JournalEntry` domain model and UI; all reflections are pure, frictionless stream-of-consciousness text (with Markdown `# Heading` support within body).
  - Adopted ambient, non-intrusive `Adaptive Prompt` suggestion chips floating above the keyboard driven by an offline deterministic circumplex dictionary; zero cloud/LLM dependency.
  - Adopted bounded 3-line card preview with in-place expansion for compound cards and standalone entries.
  - Preserved causal chronology by anchoring compound cards to the originating affect event timestamp.
  - Sourced from [03-discussion-traditional-journaling-hierarchy.md](issues/03-discussion-traditional-journaling-hierarchy.md).

- **2026-10-17 — Alpha concluded at 44 days; effort closed**:
  - Dataset: 112 Momentary Emotions, 29 Daily Moods, 24 Sleep Anchors, 130 Journal Entries across 2026-09-04 → 10-17.
  - [ADR-0009](../../docs/adr/0009-alpha-data-gathering-and-engine-feasibility-validation.md)'s feasibility question answered **feasible**; exit gate changed from elapsed days to power-per-factor ([ADR-0032](../../docs/adr/0032-measurement-provenance-and-statistical-power-gating.md)).
  - Prototype 2's grid-resolution question **abolished rather than answered**: the 7×7 preference was uncontrolled (7×5 never used; 5×5 only used before per-cell palettes existed), and [ADR-0029](../../docs/adr/0029-polar-affect-model-with-descriptor-direction-and-user-intensity.md) removes cells altogether.
  - [ADR-0028](../../docs/adr/0028-titleless-journaling-ambient-prompts-and-timeline-hierarchy.md) marked subject-confounded: 129 of 130 entries were captions (median 70.5 characters), 1 standalone.
  - Context factor cleanup: `Personal` retired as pre-taxonomy residue, `Morning Anchor` reclassified as derived, `Commute`/`Nutrition` flagged unused ([ADR-0025](../../docs/adr/0025-fifteen-factor-canonical-context-taxonomy.md)).
  - Approach reframed around [`docs/problem-statement.md`](../../docs/problem-statement.md); continuation moves to [`.scratch/affect-measurement-reliability/`](../affect-measurement-reliability/map.md).

## Notes

- Alpha concluded 2026-10-17 after 44 days. Findings and continuation live in [`.scratch/affect-measurement-reliability/`](../affect-measurement-reliability/map.md).
- Lessons learned from the FastAPI alpha runner prototype are captured here; implementation details of the prototype itself are documented on the `prototype/*` branches, not on `master`.

## Fog

- Effort complete. All issues resolved; continuation tracked under [`.scratch/affect-measurement-reliability/`](../affect-measurement-reliability/map.md).
