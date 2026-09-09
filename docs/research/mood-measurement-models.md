# Research: Mood Measurement Models for Digital Journaling

**Date:** September 2026  
**Objective:** Compare clinical, psychological, and industry mood measurement frameworks to establish an optimal data and interaction model for Journaly.  
**Decision produced:** [ADR-0006 — Continuous 2D Affect Coordinate with Neutral Snap](../adr/0006-continuous-2d-affect-coordinate-with-neutral-snap.md) (subsequently superseded by [ADR-0018 — Discrete 5×5 Affect Grid as Universal Default](../adr/0018-discrete-5x5-affect-grid-as-universal-default.md))

---

## 1. Primary Psychological & Clinical Frameworks

### 1.1 The Circumplex Model of Affect (Russell, 1980)
* **Primary Source:** Russell, J. A. (1980). *A circumplex model of affect*. Journal of Personality and Social Psychology, 39(6), 1161–1178.
* **Mechanism:** Represents affective states along two continuous, orthogonal neurophysiological dimensions:
  1. **Valence (Horizontal Axis):** Pleasure vs. Displeasure (Pleasant / Unpleasant).
  2. **Arousal / Activation (Vertical Axis):** Alertness / Energy (High Activation vs. Low Activation / Deactivation).
* **Key Strengths:**
  - Separates states that share identical valence but have opposite physiological states (e.g., *Angry/Anxious* = High Arousal, Negative Valence vs. *Depressed/Fatigued* = Low Arousal, Negative Valence; *Excited* = High Arousal, Positive Valence vs. *Calm/Peaceful* = Low Arousal, Positive Valence).
  - Quantitative, coordinate-based representation (`x: [-1.0, 1.0], y: [-1.0, 1.0]`) enables mathematical time-series modeling, vector math, and clustering.
* **Limitations in UX:** Lay users often struggle with the abstract construct of "Arousal" without visual metaphors or scaffolding.

### 1.2 The Yale Mood Meter & RULER Framework (Brackett et al., 2011)
* **Primary Source:** Brackett, M. A., Rivers, S. E., Reyes, M. R., & Salovey, P. (2012). *Enhancing academic performance and social and emotional competence with the RULER approach to social and emotional learning*. American Educational Research Journal. Also implemented in the *How We Feel* project (Yale Center for Emotional Intelligence).
* **Mechanism:** Adapts Russell's circumplex into a 4-quadrant grid defined by **Energy** (vertical) and **Pleasantness** (horizontal):
  - **Red Quadrant** (High Energy, Unpleasant): Anxious, Frustrated, Angry, Stressed.
  - **Yellow Quadrant** (High Energy, Pleasant): Joyful, Excited, Motivated, Inspired.
  - **Green Quadrant** (Low Energy, Pleasant): Calm, Grateful, Content, Peaceful.
  - **Blue Quadrant** (Low Energy, Unpleasant): Sad, Drained, Lonely, Depressed.
* **Key Strengths:** High visual legibility, proven emotional labeling benefits (labeling an emotion promotes affect regulation), intuitive color scaffolding.

### 1.3 Ecological Momentary Assessment (EMA) Best Practices
* **Primary Source:** Shiffman, S., Stone, A. A., & Hufford, M. R. (2008). *Ecological momentary assessment*. Annual Review of Clinical Psychology, 4, 1-32.
* **Findings for Mobile App Design:**
  - **Assessment Fatigue:** Multi-step surveys suffer drastic drop-offs after 7–14 days. The time-to-log must be under 5–10 seconds for frequent daily capture.
  - **Recall Bias Mitigation:** Real-time momentary captures reflect acute emotional fluctuations far more accurately than retrospective end-of-day summaries, which are warped by peak-end rule cognitive biases.
  - **Two-Tier Flow:** The most adherent clinical EMA apps use a tiered capture: Tier 1 (ultra-fast 1-tap rating) + Tier 2 (optional adjectives, contexts, or triggers if the user chooses to elaborate).

### 1.4 Apple Health "State of Mind" Architecture (iOS 17+)
* **Primary Source:** Apple Inc. (2023). *HealthKit Documentation: HKStateOfMind & HKStateOfMindValence*.
* **Mechanism:**
  1. Distinguishes between **Momentary Emotion** (acute, in-the-moment reaction) and **Daily Mood** (overall affective disposition over 24h).
  2. **Valence Metric:** Continuous visual slider with 7 discrete anchors (`Very Unpleasant`, `Unpleasant`, `Slightly Unpleasant`, `Neutral`, `Slightly Pleasant`, `Pleasant`, `Very Pleasant`), internally represented as a float in `[-1.0, 1.0]`.
  3. **Label Associations:** Multi-select emotion descriptors (e.g., *Stressed, Relieved, Confident, Exhausted*).
  4. **Context / Impact Factors:** Categorical attribution (e.g., *Work, Sleep, Relationships, Health, Family*).
* **Key Strengths:** Seamless balance between low friction and rich analytical data.

---

## 2. Comparison Matrix for Journaly

| Model | Logging Time | Analytical Fidelity | User Cognitive Load | Extensibility & Nuance |
| :--- | :--- | :--- | :--- | :--- |
| **Simple 1–5 Score (e.g. Daylio default)** | ~2 sec | Low (cannot distinguish anger from despair) | Ultra-Low | Very poor |
| **Pure 2D Circumplex (Raw Coordinates)** | ~5 sec | High | Moderate-High | High mathematical rigor |
| **4-Quadrant Mood Meter (Yale/How We Feel)** | ~3–5 sec | High | Low (intuitive color & energy mapping) | Excellent emotional literacy |
| **Apple State of Mind (Valence + Labels + Context)** | ~4–6 sec | High | Low (progressive disclosure) | Excellent correlation with habits/journaling |

---

## 3. Recommended Synthesis for Journaly

1. **Dual Temporal Scope:**
   - **Momentary Emotion:** "How do you feel right now?" (logged throughout the day).
   - **Daily Mood:** "How was your overall day?" (typically logged during evening reflection or retrospectively).
2. **Core Schema:**
   - `valence`: Float from `-1.0` (Very Unpleasant) to `+1.0` (Very Pleasant).
   - `energy` / `arousal` (optional/inferred): Float from `-1.0` (Low Energy/Lethargic) to `+1.0` (High Energy/Activated).
   - `emotions`: Set of emotion labels (e.g., `["anxious", "restless"]`).
   - `contexts` / `tags`: Set of situational factors (e.g., `["work", "poor-sleep"]`).
   - `timestamp`: ISO-8601 with local timezone offset.
3. **Progressive Disclosure Flow:**
   - **Step 1 (Mandatory, 1 tap):** Pick pleasantness / energy quadrant or slider.
   - **Step 2 (Optional, tap-to-select chips):** Pick specific feeling adjectives.
   - **Step 3 (Optional, tap-to-select tags):** Pick contributing contexts.
