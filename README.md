# Journaly

An offline-first personal journaling and mood-tracking system. Journaly captures emotional states, sleep baselines, and reflective writing in a privacy-first, local-only architecture — with no cloud sync, no remote server, and no external dependencies.

---

## Domain Model

Start here: [`docs/problem-statement.md`](docs/problem-statement.md) states what Journaly is actually trying to solve. Where an ADR disagrees with it, the ADR is wrong.

Then [`CONTEXT.md`](CONTEXT.md), which defines the canonical vocabulary for all domain concepts (Bearing, Intensity, Emotion Descriptor, Momentary Emotion, Sleep Anchor, Daily Mood, Trigger Matrix, Linked Reflection, etc.). Use it as the reference when reading code, ADRs, or issues.

---

## Architecture Decisions

All architectural decisions live in [`docs/adr/`](docs/adr/). Key decisions by area:

| Area | ADR |
| :--- | :--- |
| Polar affect model (bearing · intensity · breadth) | [ADR-0029](docs/adr/0029-polar-affect-model-with-descriptor-direction-and-user-intensity.md) |
| Lexicon-derived descriptors with measured borders | [ADR-0030](docs/adr/0030-lexicon-derived-descriptor-coordinates-with-measured-borders.md) |
| Occurrence vs. record timestamps | [ADR-0031](docs/adr/0031-separated-occurrence-and-record-timestamps.md) |
| Measurement provenance & power gating | [ADR-0032](docs/adr/0032-measurement-provenance-and-statistical-power-gating.md) |
| Tech stack (React Native + Expo + SQLite) | [ADR-0002](docs/adr/0002-react-native-expo-sqlite.md) |
| Local-only storage (no cloud) | [ADR-0001](docs/adr/0001-local-only-storage-with-encrypted-pc-export.md) |
| Affect grid accessibility (superseded by ADR-0029) | [ADR-0018](docs/adr/0018-discrete-5x5-affect-grid-as-universal-default.md) |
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
| Affect measurement reliability (Prototype 3) | Active — core effort | [map.md](.scratch/affect-measurement-reliability/map.md) |
| Alpha prototype feedback (44-day N-of-1) | Closed → problem statement + ADR-0029–0032 | [map.md](.scratch/alpha-prototype-feedback/map.md) |
| Affect grid granularity (Prototype 2) | Closed — question abolished by ADR-0029 | [map.md](.scratch/affect-grid-granularity/map.md) |
| Context factors research | Resolved → ADR-0025 | [map.md](.scratch/context-factors-research/map.md) |
| Emotional ambivalence research | Resolved → ADR-0026 | [map.md](.scratch/emotional-ambivalence-research/map.md) |

---

## 🧪 Alpha Dogfooding Runner (FastAPI + Docker + SQLite)

> **Note**: This is a throwaway prototype used to run the 30-day N-of-1 solitary alpha dogfooding protocol ([ADR-0009](docs/adr/0009-alpha-data-gathering-and-engine-feasibility-validation.md) & [ADR-0023](docs/adr/0023-n-of-1-solitary-dogfooding-alpha.md)). It is not the target product architecture — see [ADR-0002](docs/adr/0002-react-native-expo-sqlite.md) for the real stack (React Native + Expo + SQLite).

A lightweight FastAPI + Docker + SQLite web runner that showcases the decoupled multi-stream architecture, the discrete 5×5 Affect Grid, and on-device analytical engines with zero external dependencies and persistent local SQLite storage.

### Quick Start (One Command)

Run with Docker Compose:

```bash
docker compose up --build
```

The application will be running at:

- **Interactive Alpha UI**: [http://localhost:8000](http://localhost:8000)
- **Interactive OpenAPI / Swagger Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Health Check**: [http://localhost:8000/api/health](http://localhost:8000/api/health)

To run locally without Docker:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Persistent Storage

- **Host Path**: `./data/journaly.db`
- **Container Path**: `/app/data/journaly.db`
- **Clean Slate**: The database initializes with clean SQLite tables (no mock/fake seed data), ensuring your 30-day alpha dataset reflects genuine longitudinal biological and psychological data.
- **Git Clean**: `./data/*.db` is ignored by `.gitignore` so your personal check-ins remain strictly private on your machine.

### Implemented Domain Capabilities

**1. Decoupled Multi-Stream Architecture ([ADR-0024](docs/adr/0024-unified-reflective-journaling-and-compound-timeline-cards.md))**  
Four independent first-class streams: **Momentary Emotion** (5×5 Affect Grid, sub-5-second friction) · **Sleep Anchor** (sleep quality + dream narrative + baseline modifier $B_0$, [ADR-0007](docs/adr/0007-morning-sleep-and-dream-anchor-for-affect-normalization.md)) · **Daily Mood** (end-of-day aggregate with retrospective flagging, [ADR-0014](docs/adr/0014-permissive-retrospective-mood-logging-with-bias-flag.md)) · **Journal Entry** (reflective writing with optional Reflect Action linking to an affective event).

**2. Discrete 5×5 Affect Grid ([ADR-0018](docs/adr/0018-discrete-5x5-affect-grid-as-universal-default.md))**  
Valence $\in \{-1.0, -0.5, 0.0, 0.5, 1.0\}$, Energy $\in \{-1.0, -0.5, 0.0, 0.5, 1.0\}$. Homeostasis at $(0.0, 0.0)$. Four circumplex quadrants: 🟡 High Energy · Pleasant · 🔴 High Energy · Unpleasant · 🟢 Low Energy · Pleasant · 🔵 Low Energy · Unpleasant.

**3. Engine Diagnostic View ([ADR-0009](docs/adr/0009-alpha-data-gathering-and-engine-feasibility-validation.md))**  
Live-calculates: Rolling 14-day baseline ($\bar{V}$, $\bar{E}$, $N$, $\sigma$) · Trigger Matrix ([ADR-0021](docs/adr/0021-association-only-attribution-transparency-in-trigger-matrix.md)) with $\Delta V$, $\Delta E$ and sample size thresholds ($N \ge 3$ emerging, $N \ge 10$ robust) · Predicted Daily Score vs Subjective Daily Mood divergence · Recovery Latency.

**4. Passive Distress Safety Card ([ADR-0013](docs/adr/0013-on-device-distress-safety-card.md))**  
Triggers on $V \le -0.8$, consecutive agitated negative states, or distress descriptors. Renders 5-4-3-2-1 and Box Breathing grounding exercises with crisis helpline contacts and a non-diagnostic disclaimer.

### REST API Reference

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Service and SQLite database status |
| `GET` | `/api/timeline` | Unified reverse-chronological timeline |
| `POST` | `/api/emotions` | Record Momentary Emotion (returns Safety Card check) |
| `POST` | `/api/sleep-anchors` | Record morning Sleep Anchor & Dream Entry |
| `POST` | `/api/daily-moods` | Record Daily Mood (with retrospective bias check) |
| `POST` | `/api/journal-entries` | Record Journal Entry (with optional Reflect link) |
| `DELETE` | `/api/timeline/{type}/{id}` | Delete item from database |
| `GET` | `/api/analytics/diagnostics` | Full 30-day alpha Engine Diagnostic summary |
| `GET` | `/api/analytics/trigger-matrix` | Trigger Matrix association table |
| `GET` | `/api/safety/check` | Evaluates distress safety card thresholds |
