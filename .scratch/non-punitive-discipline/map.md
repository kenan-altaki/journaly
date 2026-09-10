# Map: Non-Punitive Discipline and Habit Mechanics

Interaction architecture, notification state machines, and habit mechanics designed to foster user accountability and consistent logging without guilt, coercion, or gamified streak traps.

## Decisions-so-far

- **2026-09-10 — Bounded Nudges and Pinned Factors Ratified ([ADR-0027](../../docs/adr/0027-bounded-nudges-and-pinned-factor-reminders.md))**:
  - Adopted two-nudge bounded cadence within user-configured Check-in Windows (initial invitation + single pre-close accountability nudge).
  - Adopted target-wake first-unlock detection for morning Sleep Anchor with 1-tap hypnopompic dream logging.
  - Adopted user-pinned context factors (up to 4 essentials) with quiet in-app visual cues and combined single-notification awareness; strictly prohibited standalone push notification nags.
  - Aligned with [ADR-0012](../../docs/adr/0012-streak-free-non-punitive-cadence.md), [ADR-0014](../../docs/adr/0014-permissive-retrospective-mood-logging-with-bias-flag.md), and [ADR-0022](../../docs/adr/0022-passive-non-intrusive-notification-policy.md).

## Notes

- Reminders must never block UI access, nag repeatedly, or employ guilt/loss-aversion language.
- Local-only notification scheduling; zero cloud reliance per [ADR-0001](../../docs/adr/0001-local-only-storage-with-encrypted-pc-export.md).

## Fog

- Issue 01 (technical specification of notification state machine and Pinned Factor schema) ready for agent.
