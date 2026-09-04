# Journaly Alpha Dogfooding Runner (FastAPI + Docker + SQLite)

A lightweight, persistent prototype built to support the creator's **30-day N-of-1 solitary alpha dogfooding protocol** ([ADR-0009](docs/adr/0009-alpha-data-gathering-and-engine-feasibility-validation.md) & [ADR-0023](docs/adr/0023-n-of-1-solitary-dogfooding-alpha.md)).

It showcases the decoupled multi-stream architecture, the discrete 5×5 Affect Grid, and on-device analytical engines with zero external dependencies and persistent local SQLite storage.

---

## 🚀 Quick Start (One Command)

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

---

## 💾 Persistent Storage Architecture

- **Host Path**: `./data/journaly.db`
- **Container Path**: `/app/data/journaly.db`
- **Clean Slate**: The database initializes with clean SQLite tables (no mock/fake seed data), ensuring your 30-day alpha dataset reflects genuine longitudinal biological and psychological data.
- **Git Clean**: `./data/*.db` is ignored by `.gitignore` so your personal check-ins remain strictly private on your machine.

---

## 📐 Implemented Domain Capabilities

### 1. Decoupled Multi-Stream Architecture ([ADR-0011](docs/adr/0011-decoupled-multi-stream-timeline.md))
Journaly decouples logging into four independent, first-class streams:
1. **Momentary Emotion**: In-the-moment check-in on the 5×5 Affect Grid with emotion descriptors, context factors, and optional notes (sub-5-second friction).
2. **Sleep Anchor**: Morning check-in recording sleep quality (1–5 scale), dream presence, optional dream narrative and affective tone, and baseline modifier ($B_0$) ([ADR-0007](docs/adr/0007-morning-sleep-and-dream-anchor-for-affect-normalization.md)).
3. **Daily Mood**: Aggregate end-of-day evaluation on the 5×5 Affect Grid. Supports retrospective logging until midday next day, automatically flagging `is_retrospective = true` ([ADR-0014](docs/adr/0014-permissive-retrospective-mood-logging-with-bias-flag.md)).
4. **Journal Entry**: Reflective written records with templates. Supports **Reflect Action** triggers that link directly back to an earlier affective event.

### 2. Discrete 5×5 Affect Grid ([ADR-0018](docs/adr/0018-discrete-5x5-affect-grid-as-universal-default.md))
- Normalized coordinates: $\text{Valence} \in \{-1.0, -0.5, 0.0, 0.5, 1.0\}$, $\text{Energy} \in \{-1.0, -0.5, 0.0, 0.5, 1.0\}$.
- **Homeostasis**: Centered equilibrium at $(0.0, 0.0)$.
- **Circumplex Quadrants**:
  - 🟡 *High Energy · Pleasant* (Joyful, Excited, Motivated)
  - 🔴 *High Energy · Unpleasant* (Anxious, Stressed, Frustrated)
  - 🟢 *Low Energy · Pleasant* (Calm, Grateful, Content)
  - 🔵 *Low Energy · Unpleasant* (Sad, Drained, Depressed)
  - 🟣 *Homeostasis* (Centered, Balanced)

### 3. Engine Diagnostic View ([ADR-0009](docs/adr/0009-alpha-data-gathering-and-engine-feasibility-validation.md) & [ADR-0023](docs/adr/0023-n-of-1-solitary-dogfooding-alpha.md))
As data accumulates over your 30-day alpha, the right-hand panel live-calculates:
- **Rolling 14-Day Baseline**: Mean valence, mean energy, sample size $N$, and standard deviation.
- **Trigger Matrix ([ADR-0021](docs/adr/0021-association-only-attribution-transparency-in-trigger-matrix.md))**: Situational impacts ($\Delta V$, $\Delta E$) with sample size thresholds ($N \ge 3$ for emerging confidence, $N \ge 10$ for robust confidence) and association transparency disclaimers.
- **Predicted Daily Score vs Subjective Daily Mood**: Quantifies divergence between algorithmic predictions and subjective recall.
- **Recovery Latency**: Duration required to return to baseline after an acute negative delta shift.

### 4. Passive Distress Safety Card ([ADR-0013](docs/adr/0013-on-device-distress-safety-card.md))
- Triggers on acute distress thresholds ($V \le -0.8$, consecutive agitated negative states, or distress descriptors).
- Discreetly renders sensory grounding exercises (5-4-3-2-1, Box Breathing) and crisis helpline contacts with a non-diagnostic disclaimer.

---

## 🧪 REST API Reference

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Service and SQLite database status |
| `GET` | `/api/timeline` | Unified reverse-chronological timeline |
| `POST` | `/api/emotions` | Record Momentary Emotion (returns Safety Card check) |
| `POST` | `/api/sleep-anchors` | Record morning Sleep Anchor & Dream Entry |
| `POST` | `/api/daily-moods` | Record Daily Mood (with retrospective bias check) |
| `POST` | `/api/journal-entries`| Record Journal Entry (with optional Reflect link) |
| `DELETE` | `/api/timeline/{type}/{id}` | Delete item from database |
| `GET` | `/api/analytics/diagnostics` | Full 30-day alpha Engine Diagnostic summary |
| `GET` | `/api/analytics/trigger-matrix` | Trigger Matrix association table |
| `GET` | `/api/safety/check` | Evaluates distress safety card thresholds |
