# Journaly

An offline-first personal journaling and mood-tracking system. Journaly captures emotional states, sleep baselines, and reflective writing in a privacy-first, local-only architecture — with no cloud sync, no remote server, and no external dependencies.

---

## Domain Model

Start here: [`CONTEXT.md`](CONTEXT.md) defines the canonical vocabulary for all domain concepts (Affect Grid, Momentary Emotion, Sleep Anchor, Daily Mood, Trigger Matrix, Linked Reflection, etc.). Use it as the reference when reading code, ADRs, or issues.

---

## Architecture Decisions

All architectural decisions live in [`docs/adr/`](docs/adr/). Key decisions by area:

| Area | ADR |
| :--- | :--- |
| Tech stack (React Native + Expo + SQLite) | [ADR-0002](docs/adr/0002-react-native-expo-sqlite.md) |
| Local-only storage (no cloud) | [ADR-0001](docs/adr/0001-local-only-storage-with-encrypted-pc-export.md) |
| Discrete 5×5 Affect Grid | [ADR-0018](docs/adr/0018-discrete-5x5-affect-grid-as-universal-default.md) |
| Decoupled multi-stream timeline | [ADR-0024](docs/adr/0024-unified-reflective-journaling-and-compound-timeline-cards.md) |
| 15-factor context taxonomy | [ADR-0025](docs/adr/0025-fifteen-factor-canonical-context-taxonomy.md) |
| Emotional ambivalence & rapid multi-entry | [ADR-0026](docs/adr/0026-single-coordinate-affect-grid-invariance-and-rapid-multi-entry.md) |
| Passcode-first authentication | [ADR-0016](docs/adr/0016-passcode-first-authentication-with-opt-in-biometrics.md) |
| On-device distress safety card | [ADR-0013](docs/adr/0013-on-device-distress-safety-card.md) |
| Alpha dogfooding protocol | [ADR-0023](docs/adr/0023-n-of-1-solitary-dogfooding-alpha.md) |

---

## Research

Background research documents that informed the ADRs live in [`docs/research/`](docs/research/):

- [`mood-measurement-models.md`](docs/research/mood-measurement-models.md) — circumplex model, EMA frameworks, Apple State of Mind → ADR-0006 / ADR-0018
- [`context-factor-taxonomies.md`](docs/research/context-factor-taxonomies.md) — ESM/DRM taxonomies, romantic life categorization, 3-tier tag architecture → ADR-0025
- [`emotional-ambivalence-and-multi-entry.md`](docs/research/emotional-ambivalence-and-multi-entry.md) — core affect mathematics, multi-cell grid rejection, rapid multi-entry validation → ADR-0026

---

## Work in Progress

Active research efforts, UX feedback, and open design questions live in [`.scratch/`](.scratch/):

| Effort | Status | Map |
| :--- | :--- | :--- |
| Alpha prototype feedback (30-day N-of-1) | In progress | [map.md](.scratch/alpha-prototype-feedback/map.md) |
| Context factors research | Resolved → ADR-0025 | [map.md](.scratch/context-factors-research/map.md) |
| Emotional ambivalence research | Resolved → ADR-0026 | [map.md](.scratch/emotional-ambivalence-research/map.md) |
