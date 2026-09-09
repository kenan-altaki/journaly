# Research: Context Factor Taxonomies and Ontologies for Digital Journaling

**Date:** September 2026  
**Objective:** Establish an empirically grounded, inclusive, and statistically robust situational context factor taxonomy for Journaly's Momentary Emotion, Daily Mood, and Trigger Matrix attribution engine.  
**Decision produced:** [ADR-0025 — Fifteen-Factor Canonical Context Taxonomy and Intimacy Deprecation](../adr/0025-fifteen-factor-canonical-context-taxonomy.md)

---

## Executive Summary

Alpha dogfooding revealed that Journaly's initial default context factors (`Work`, `Personal`, `Sleep`, `Social`, `Family`, `Health`, `Exercise`, `Hobbies`, `Commute`, `Nutrition`, `Solitude`) left critical blind spots in romantic life and personal growth. While `Intimacy` and `Growth` were temporarily introduced, this research investigates the underlying psychology, established ecological momentary assessment (EMA) taxonomies, and human-computer interaction (HCI) trade-offs to define an optimal, permanent taxonomy.

### Key Conclusions
1. **Tripartite Separation of Situation**: Established Experience Sampling Method (ESM) frameworks (Larson & Csikszentmihalyi, 1983; Kahneman et al., 2004) separate situation into three orthogonal vectors: **Where** (physical environment), **Who** (social accompaniment), and **What** (activity/task). Mobile personal informatics collapses these into a curated flat list to satisfy a sub-5-second interaction budget.
2. **Romantic Life Architecture**: The term `Intimacy` suffers from severe semantic ambiguity (conflating physical sexuality with emotional openness) and excludes active courtship, dating apps, and early romance. Following modern clinical implementations (Apple HealthKit `HKStateOfMind.Association`, iOS 17+), romantic life should be bifurcated into **`Partner`** (committed/bonded relationship) and **`Dating`** (romantic exploration, courtship), or encapsulated holistically as **`Romance`** if limited to a single factor.
3. **Eudaimonic Growth vs. Restorative Mindfulness**: Personal growth is validated as a foundational dimension of psychological well-being (Ryff, 1989; Ryan & Deci, 2000). However, conflating active intellectual mastery (`Learning` / `Growth`) with contemplative restoration (`Mindfulness` / `Self-Care`) obscures divergent affective signatures in the Trigger Matrix (high-energy challenge vs. low-energy restoration).
4. **The 3-Tier Hybrid Taxonomy**: A purely open tagging system causes the *curse of dimensionality* and sparse matrix failure in the Trigger Matrix ($N < 5$, high variance). A purely rigid system causes user abandonment (Choe et al., 2014; Epstein et al., 2015). The optimal solution is a **Tier 1 curated canonical set of 14–16 factors** (powering pooled statistical attribution), paired with **Tier 2 freeform custom user tags** and **Tier 3 optional rollup aliasing**.

---

## 1. Standardized Ecological Momentary Assessment (EMA) & ESM Taxonomies

Situational taxonomy research spans five decades of psychology, sociology, and digital health. Five primary frameworks establish the state of the art:

### 1.1 Larson & Csikszentmihalyi's ESM Tripartite Taxonomy (1983, 2014)
* **Primary Source:** Larson, R., & Csikszentmihalyi, M. (1983). *The Experience Sampling Method*. In H. T. Reis (Ed.), *Naturalistic Approaches to Studying Social Interaction*. New Directions for Methodology of Social and Behavioral Science, 15, 41–56. Also in Csikszentmihalyi, M. (2014). *Flow and the Foundations of Positive Psychology*. Springer.
* **Mechanism:** In the original Experience Sampling Method (ESM), participants carried electronic pagers and filled out booklets upon signaling. Context was strictly partitioned into three independent dimensions:
  1. **Physical Location ("Where?"):** Home, Work/School, Transit, Public/Commercial, Outdoors.
  2. **Interpersonal Company ("Who?"):** Alone, Romantic Partner/Spouse, Friends, Family/Children, Co-workers, Strangers.
  3. **Primary Activity ("What?"):** Productive (work, study), Maintenance (chores, hygiene, eating, cooking), Leisure (active sports, passive media, social interaction).
* **Implication for Journaly:** In an unconstrained desktop survey, asking three separate questions is feasible. On a mobile check-in interface with a 5-second target duration, asking three separate dropdowns induces severe assessment fatigue. A compressed flat taxonomy must selectively represent the highest-variance facets of all three dimensions.

### 1.2 Kahneman et al.'s Day Reconstruction Method (DRM, 2004)
* **Primary Source:** Kahneman, D., Krueger, A. B., Schkade, D. A., Schwarz, N., & Stone, A. A. (2004). *A Survey Method for Characterizing Daily Life Experience: The Day Reconstruction Method*. *Science*, 306(5702), 1776–1780. [DOI: 10.1126/science.1103572](https://doi.org/10.1126/science.1103572).
* **Mechanism:** 909 employed women reconstructed the preceding day as a sequence of discrete episodes, rating affective valence and identifying situational factors.
* **Standardized Activity Taxonomy:**
  - *Intimate relations* (Net affect: +4.74 — highest positive affect of all activities)
  - *Socializing* (Net affect: +4.12)
  - *Relaxing* (Net affect: +3.91)
  - *Praying/worshipping/meditating* (Net affect: +3.76)
  - *Eating* (Net affect: +3.75)
  - *Exercising* (Net affect: +3.82)
  - *Watching TV* (Net affect: +3.80)
  - *Shopping* (Net affect: +3.21)
  - *Preparing food* (Net affect: +3.24)
  - *Taking care of children* (Net affect: +2.95)
  - *Housework* (Net affect: +2.96)
  - *Working* (Net affect: +2.65)
  - *Commuting* (Net affect: +2.09 — lowest net affect)
* **Interpersonal Accompaniment:** Friends, Relatives, Spouse/Significant Other, Children, Clients/Customers, Co-workers, Boss, Alone.
* **Key Finding:** Intimate relations and prayer/meditation were isolated as distinct, top-tier affective drivers that could not be subsumed under generic "Socializing" or "Relaxing."

### 1.3 The Situational Eight DIAMONDS Taxonomy (Rauthmann et al., 2014)
* **Primary Source:** Rauthmann, J. F., Sherman, R. A., Nave, C. S., & Funder, D. C. (2014). *The Situational Eight DIAMONDS: A taxonomy of major dimensions of situation characteristics*. *Journal of Personality and Social Psychology*, 107(4), 677–718. [DOI: 10.1037/a0037250](https://doi.org/10.1037/a0037250).
* **Mechanism:** Empirically established the primary dimensional characteristics of human situations:
  1. **Duty:** Tasks that must be completed, work obligations, conscientiousness.
  2. **Intellect:** Deep cognitive processing, learning, intellectual engagement.
  3. **Adversity:** Criticism, conflict, interpersonal friction, danger.
  4. **Mating:** Romantic or sexual attraction, potential partners, dating, romance.
  5. **pOsitivity:** Playfulness, lightheartedness, humor, enjoyment.
  6. **Negativity:** Anxiety, tension, emotional strain.
  7. **Deception:** Betrayal, distrust, lack of safety.
  8. **Sociality:** Warm interpersonal connection, community, companionship.
* **Key Finding:** "Mating" (romantic/sexual pursuit) and "Intellect" (learning/cognitive growth) emerged as fundamental, irreducible dimensions of psychological situations alongside Duty and Sociality.

### 1.4 Apple HealthKit State of Mind Architecture (`HKStateOfMind.Association`, iOS 17+)
* **Primary Source:** Apple Inc. (2023–2024). *HealthKit Documentation: HKStateOfMind.Association*. [Apple Developer Documentation](https://developer.apple.com/documentation/healthkit/hkstateofmind/association).
* **Mechanism:** Apple researched situational factors with mental health clinicians across large-scale mobile cohorts to develop an 18-factor canonical enumeration:
  ```swift
  public enum HKStateOfMindAssociation: Int, Sendable {
      case community      // Civic, neighborhood, collective groups
      case currentEvents  // News, politics, global events
      case dating         // Courtship, dating apps, romantic search
      case education      // School, studying, structured courses
      case family         // Parents, siblings, children, relatives
      case fitness        // Exercise, sports, physical workouts
      case friends        // Platonic companions, peer social circle
      case health         // Physical wellness, illness, bodily symptoms
      case hobbies        // Creative pursuits, gaming, crafts
      case identity       // Self-concept, gender, values, personal orientation
      case money          // Finances, bills, budget, career compensation
      case partner        // Committed romantic partner, spouse
      case selfCare       // Therapy, relaxation, mindfulness, personal boundaries
      case spirituality   // Faith, meditation, existential reflection
      case tasks          // Chores, errands, domestic administration
      case travel         // Commutes, road trips, vacations, transit
      case weather        // Seasonal affect, rain, sunshine, climate
      case work           // Professional employment, career projects
  }
  ```
* **Clinical UX Validation:** Apple chose to explicitly separate `dating` from `partner`, and `education` from `selfCare` and `spirituality`. This avoids forcing uncommitted daters into marital terminology and cleanly isolates restorative practices from cognitive work.

### 1.5 The Yale Mood Meter & How We Feel System (Brackett et al., 2022)
* **Primary Source:** Brackett, M. A. (2019). *Permission to Feel*. Celadon Books. Yale Center for Emotional Intelligence & How We Feel Project (2022).
* **Mechanism:** In the *How We Feel* mobile implementation, after selecting an emotional descriptor on the 4-quadrant grid, the user is presented with three compact horizontal chip categories:
  - **Who are you with?** `Alone`, `Partner`, `Friends`, `Family`, `Co-workers`, `Pets`, `Strangers`.
  - **What are you doing?** `Work`, `Exercise`, `Commute`, `Chores`, `Relaxing`, `Eating`, `Hobbies`, `Sleep`, `Learning`.
  - **Where are you?** `Home`, `Work`, `School`, `Outdoors`, `Transit`.

---

## 2. Categorizing Romantic Life: Intimacy, Dating, Romance, and Partnership

Alpha dogfooding flagged that the initial list contained `Social` and `Family`, but omitted romantic existence entirely. A temporary factor `Intimacy` was introduced. We now evaluate the semantic, psychological, and UX viability of this terminology.

### 2.1 The Linguistic and Psychological Pitfalls of "Intimacy"
1. **Semantic Ambiguity (Clinical vs. Colloquial):**
   In interpersonal psychology (Reis & Shaver, 1988, *Intimacy as an interpersonal process*), "intimacy" refers to an interactive dynamic where one person discloses core personal feelings and feels understood, validated, and cared for. This occurs in deep platonic friendships, therapy, and family ties. Conversely, in everyday colloquial English, "intimacy" is frequently used as a polite euphemism for sexual intercourse. This dual meaning creates cognitive dissonance: users hesitate to tap "Intimacy" after a deep late-night chat with a friend (fearing it implies sex), yet also feel uncomfortable tapping it for a casual date.
2. **Exclusion of Courtship and Dating:**
   A first date, texting on a dating app, or experiencing romantic infatuation/heartbreak cannot accurately be tagged as "Intimacy" (intimacy has not yet developed). Nor is it "Social" (which connotes platonic peers) or "Family."
3. **Stigmatization and Privacy Hesitation:**
   When using a smartphone in public transit, cafes, or near colleagues, tapping a brightly colored chip labeled "Intimacy" can provoke privacy self-consciousness.

### 2.2 Comparative Evaluation of Candidate Terms

| Term | Psychological Construct | Coverage & Inclusivity | Social/Privacy Comfort | Recommended Role |
| :--- | :--- | :--- | :--- | :--- |
| **`Intimacy`** | Deep vulnerability (Reis & Shaver) or sexual contact | Ambiguous. Conflates emotional openness with physical sex. Excludes early dating. | Low-Moderate (feels clinical or sexually euphemistic) | Not recommended as a primary universal chip; better as an optional user custom tag. |
| **`Partner`** | Interpersonal company (committed dyad) | High for committed couples (married, cohabiting, non-binary, polyamorous). Excludes single people and dating. | High (standard, respectful, non-stigmatizing) | **Strongest candidate** for committed interpersonal presence. |
| **`Dating`** | Romantic exploration / courtship (DIAMONDS "Mating") | High for singles, active daters, early relationships. Excludes established long-term routine moments. | High (clear, modern, non-judgmental) | **Strongest candidate** for courtship, dating apps, and romantic seeking. |
| **`Romance`** | Broad romantic affect (both established and emerging) | Covers dating, romantic gestures, spousal dates, crushes, and heartbreak. | High (warm, non-euphemistic, universally understood) | **Best unified single-chip candidate** if UI space permits only one romantic factor. |
| **`Relationship`**| Generic interpersonal bond | Too broad: conflates platonic, familial, and romantic ties. | High | Poor attribution power (overlaps with Family and Social). |

### 2.3 Structural Recommendation for Journaly
- **If two chips are allocated:** Adopt Apple Health's proven dual structure: **`Partner`** (for interactions, friction, or closeness with a significant other) and **`Dating`** (for dates, dating apps, courtship, and romantic exploration). This provides maximum precision for the Trigger Matrix without awkward overlap.
- **If one chip is allocated:** Adopt **`Romance`** (or **`Partner / Dating`**). `Romance` gracefully spans both committed relationship milestones and active dating life without clinical awkwardness or sexual euphemism.

---

## 3. Representing Personal Growth, Learning, Spirituality, and Mindfulness

Alpha dogfooding introduced `Growth` as a provisional tag. Does a single `Growth` factor suffice, or does it conflate conflicting psychological states?

### 3.1 Theoretical Underpinnings of Growth
1. **Ryff's Dimensions of Psychological Well-Being (1989):**
   Carol Ryff's seminal empirical validation (*Journal of Personality and Social Psychology*, 57(6), 1069–1081) separates subjective hedonic happiness from eudaimonic well-being across six distinct scales. Two of these are:
   - **Personal Growth:** Continual development, self-realization, openness to new experiences, feeling that one is improving over time.
   - **Purpose in Life:** Goals, intentions, a sense of directedness.
2. **Self-Determination Theory (Deci & Ryan, 1985, 2000):**
   The innate need for **Competence** (mastery, understanding, skill acquisition) operates as a primary psychological driver of intrinsic motivation and positive affect.
3. **The Divergent Affective Signatures of Mastery vs. Contemplation:**
   In Russell's circumplex model (ADR-0006, ADR-0018):
   - **Intellectual Learning & Personal Mastery (`Learning` / `Growth`):** Characterized by high arousal / energy coupled with positive or fluctuating valence (focused engagement, flow, intellectual struggle followed by insight).
   - **Mindfulness, Meditation & Contemplation (`Mindfulness` / `Spirituality`):** Characterized by low arousal / energy coupled with neutral or positive valence (parasympathetic activation, calm, emotional stillness, centering).
   - *Statistical Consequence in the Trigger Matrix:* If a user tags both intense coding/reading sessions and calming 20-minute meditation sessions with a single `Growth` chip, the Trigger Matrix averages high-energy activation ($\Delta E > 0$) with low-energy deactivation ($\Delta E < 0$), flattening $\Delta E$ toward zero and hiding both signals.

### 3.2 Comparative Analysis for Journaly

| Candidate Factor | Psychological Domain | Affective Signature on Affect Grid | Typical User Activities |
| :--- | :--- | :--- | :--- |
| **`Growth`** | Broad eudaimonic evolution (Ryff, 1989) | Variable Energy, Moderate-High Valence | Therapy, reflection, journaling, milestones, self-improvement |
| **`Learning`** | Cognitive competence & intellect (DIAMONDS, SDT) | High Energy, Variable Valence (challenge) | Reading, studying, courses, acquiring skills, research |
| **`Mindfulness`** | Contemplative calm & self-regulation (Kahneman DRM) | Low Energy, Positive/Neutral Valence (homeostatic) | Meditation, breathwork, somatic grounding, nature stillness |
| **`Spirituality`** | Existential/faith connection (Apple Health, DRM) | Low-Moderate Energy, High Valence | Prayer, sacred study, philosophical contemplation |
| **`Self-Care`** | Restorative maintenance and boundary preservation | Low Energy, Positive Valence | Rest, therapy, digital detox, bath, emotional retreat |

### 3.3 Recommendation for Journaly
- Retain **`Growth`** as the umbrella term for self-development, therapeutic reflection, personal milestones, and journaling.
- Introduce **`Mindfulness`** (or **`Self-Care`**) as a distinct factor to isolate intentional restorative, meditative, and self-regulatory practices.
- This creates clean orthogonality: `Growth` captures expansive upward development, while `Mindfulness` captures centering downward regulation.

---

## 4. Curated Defaults vs. Custom User Tags: The Optimal Hybrid Architecture

A core question in personal informatics system design is how much structure to impose.

### 4.1 The Cognitive and Interaction Constraints (HCI)
* **Hick-Hyman Law ($T = b \cdot \log_2(n + 1)$):** Reaction time to choose among items scales logarithmically with the number of choices. If 35 tags are displayed indiscriminately on a mobile screen, the visual search time exceeds 3–4 seconds for tag selection alone.
* **Miller's Working Memory Capacity ($7 \pm 2$) & Visual Chunking:** When scanning mobile tap targets, users parse categorical chips in visual clusters of 3–5 items. A flat list exceeding 16 items causes cognitive fatigue and encourages skipping the step entirely.
* **Assessment Fatigue & Attrition (Shiffman et al., 2008):** In clinical EMA, requiring users to navigate submenus or type text tags reduces compliance by over 40% after the first 14 days. Journaly’s sub-5-second Momentary Emotion check-in requirement (ADR-0018) demands that all primary context factors be selectable with a single tap.

### 4.2 The Statistical Attribution Problem (The Trigger Matrix Engine)
Journaly’s analytics engine (`app/domain/analytics.py`, ADR-0008, ADR-0021) computes baseline delta shifts for each context factor:
$$\Delta V_k = \frac{1}{N_k} \sum_{i=1}^{N_k} (V_i - \text{baseline}(V_i))$$
$$\Delta E_k = \frac{1}{N_k} \sum_{i=1}^{N_k} (E_i - \text{baseline}(E_i))$$
$$\text{Standard Error: } SE = \frac{\sigma_k}{\sqrt{N_k}}$$

* **The Curse of Dimensionality & Matrix Sparsity:**
  If users create bespoke tags for every micro-activity (e.g., `#bad-coffee`, `#slack-ping`, `#leg-day`, `#dating-app-ghosting`), the sample size per tag remains $N = 1$ or $N = 2$.
  - At $N = 1$, $SE$ is undefined or equal to full sample variance.
  - A single aberrant day (e.g., catching a flu during a workout) skews the tag's attribution to $\Delta V = -0.8$, presenting the user with spurious, unscientific causal associations.
  - ADR-0009 and ADR-0021 require a minimum sample threshold ($N \ge 3$ or $N \ge 5$) before displaying correlations in the Trigger Matrix. With highly fragmented custom tags, almost no tags ever reach statistical significance.
* **The Power of Pooled Canonical Categories:**
  With 14–16 curated standard factors, a user logging 3 times a day accumulates $N \ge 10$ across core factors (`Work`, `Sleep`, `Partner`, `Exercise`) within 2 to 3 weeks, unlocking reliable statistical confidence intervals ($p < 0.05$).

### 4.3 User Autonomy and Lived Informatics
In empirical personal informatics research (Choe et al., CHI 2014; Epstein et al., UbiComp 2015), rigid closed-vocabulary systems fail because users cannot record personal idiosyncrasies (e.g., chronic migraine triggers, specific hobbies, parenting, creative writing). Users feel alienated when the tool does not mirror their lived reality.

### 4.4 The Proposed Solution: 3-Tier Hybrid Architecture

```mermaid
graph TD
    subgraph UI ["User Interface Tier"]
        T1["Tier 1: Canonical Factor Chips (14-16 Chips, 1-Tap Toggle)"]
        T2["Tier 2: Custom User #Tags (Autocomplete / Freeform)"]
    end

    subgraph Storage ["Domain & Storage Model"]
        CF["context_factors: list[str] (Canonical)"]
        UT["custom_tags: list[str] (Bespoke)"]
    end

    subgraph Engine ["Attribution & Discovery Engines"]
        TM["Trigger Matrix (Computes ΔV, ΔE on Canonical Factors)"]
        FS["Facet Search & Timeline Filtering (Filters on both CF and UT)"]
        AL["Tier 3: Tag Rollup / Aliasing (Optional: #bouldering → Exercise)"]
    end

    T1 --> CF
    T2 --> UT
    CF --> TM
    CF --> FS
    UT --> FS
    UT -.->|Optional Rollup| AL
    AL -.->|Pooled Δ| TM
```

1. **Tier 1: Curated Universal Factors (14–16 Canonical Chips)**:
   - Always visible on the check-in modal.
   - Zero-typing, 1-tap toggling.
   - Primary inputs for the Trigger Matrix attribution model.
2. **Tier 2: Custom User Tags (Bespoke `#tags`)**:
   - Optional input field with inline tokenization / chips.
   - Enables rich qualitative specificity (e.g., `#piano`, `#headache`, `#sarah`).
   - Fully indexed for Facet Search and Timeline filtering.
3. **Tier 3: Rollup Aliasing (Extensible Attribution)**:
   - Custom tags can optionally inherit or map to a parent canonical factor (e.g., `#running` $\rightarrow$ `Exercise`; `#therapy` $\rightarrow$ `Growth`).
   - Allows users to maintain personal vocabulary while their data automatically pools into the statistical engine.

---

## 5. Recommended Context Factor Taxonomy for Journaly

Synthesizing the empirical literature, Apple HealthKit clinical validation, and the needs of Journaly’s offline-first architecture, we recommend a revised canonical set of **15 Standard Context Factors**.

### 5.1 The 15 Standard Factors

| Category | Factor Name | Emoji | Scope & Guidance | Psychological Grounding |
| :--- | :--- | :---: | :--- | :--- |
| **Productive / Duty** | **`Work`** | 💼 | Employment, career projects, professional duties | DIAMONDS (Duty); DRM |
| | **`Chores`** | 🧹 | Domestic administration, errands, cooking, cleaning | DRM (Housework/Maintenance) |
| **Interpersonal / Social** | **`Social`** | 👥 | Friends, peers, gatherings, general community | DIAMONDS (Sociality); ESM |
| | **`Family`** | 🏡 | Parents, children, siblings, extended relatives | DRM (Relatives/Children); Apple Health |
| | **`Partner`** | 🤍 | Spouse, committed romantic partner, cohabitation | Apple Health (`partner`); Reis & Shaver |
| | **`Dating`** | 💫 | Courtship, romantic search, first dates, dating apps | DIAMONDS (Mating); Apple Health (`dating`) |
| | **`Solitude`** | 🧘 | Intentional time alone, self-contained independence | ESM (Alone); Larson (1990) |
| **Physical / Somatic** | **`Sleep`** | 🌙 | Sleep quality, waking state, dreams (ADR-0007) | Morning Sleep Anchor |
| | **`Exercise`** | 🏃 | Workouts, sports, walks, physical training | DRM (Exercising); Apple Health (`fitness`) |
| | **`Health`** | 🩺 | Physical symptoms, bodily vitality, illness, meds | Apple Health (`health`) |
| | **`Nutrition`** | 🥗 | Meals, eating habits, hydration, fasting | DRM (Eating) |
| **Eudaimonic / Restorative**| **`Growth`** | 🌱 | Personal development, therapy, journaling milestones | Ryff (1989 Personal Growth) |
| | **`Mindfulness`**| 🕯️ | Meditation, somatic grounding, contemplation | DRM (Praying/Meditating); Apple Health |
| **Leisure & Environment** | **`Hobbies`** | 🎨 | Creative crafts, gaming, music, personal passions | ESM (Active Leisure) |
| | **`Commute`** | 🚆 | Transit, driving, travel, relocation | DRM (Commuting); Apple Health (`travel`) |

*Note on Romance:* In deployments where 15 chips must be compacted to 14, `Partner` and `Dating` can be merged into **`Romance`** (❤️).

### 5.2 Visual Layout & Cognitive Grouping
On the mobile check-in view, chips should be clustered into subtle functional rows or grouped with distinct muted color tints (e.g., blue for Productive, purple for Interpersonal, green for Physical, amber for Restorative) to enable instant pre-attentive visual chunking under 1 second.

---

## 6. Primary Sources & Citations

1. **Brackett, M. A.** (2019). *Permission to Feel: Unlocking the Power of Emotions to Help Our Kids, Ourselves, and Our Society Thrive*. Celadon Books / Macmillan.
2. **Choe, E. K., Lee, N. B., Lee, B., Pratt, W., & Kientz, J. A.** (2014). *Understanding serious curious self-trackers: tracking mental states with mobile technology*. Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '14), 1143–1152. [DOI: 10.1145/2556288.2557187](https://doi.org/10.1145/2556288.2557187).
3. **Csikszentmihalyi, M., & Larson, R.** (1987). *Validity and reliability of the Experience-Sampling Method*. *The Journal of Nervous and Mental Disease*, 175(9), 526–536. [DOI: 10.1097/00005053-198709000-00004](https://doi.org/10.1097/00005053-198709000-00004).
4. **Epstein, D. A., Ping, A., Fogarty, J., & Munson, S. A.** (2015). *A lived informatics model of personal informatics*. Proceedings of the 2015 ACM International Joint Conference on Pervasive and Ubiquitous Computing (UbiComp '15), 731–742. [DOI: 10.1145/2750858.2804250](https://doi.org/10.1145/2750858.2804250).
5. **Kahneman, D., Krueger, A. B., Schkade, D. A., Schwarz, N., & Stone, A. A.** (2004). *A Survey Method for Characterizing Daily Life Experience: The Day Reconstruction Method*. *Science*, 306(5702), 1776–1780. [DOI: 10.1126/science.1103572](https://doi.org/10.1126/science.1103572).
6. **Larson, R., & Csikszentmihalyi, M.** (1983). *The Experience Sampling Method*. In H. T. Reis (Ed.), *Naturalistic Approaches to Studying Social Interaction*. New Directions for Methodology of Social and Behavioral Science, 15, 41–56.
7. **Parrigon, S., Woo, S. E., Tay, L., & Wang, T.** (2017). *CAPTION-ing the situation: A lexically-derived taxonomy of psychological situation characteristics*. *Journal of Personality and Social Psychology*, 112(4), 642–681. [DOI: 10.1037/pspp0000111](https://doi.org/10.1037/pspp0000111).
8. **Rauthmann, J. F., Sherman, R. A., Nave, C. S., & Funder, D. C.** (2014). *The Situational Eight DIAMONDS: A taxonomy of major dimensions of situation characteristics*. *Journal of Personality and Social Psychology*, 107(4), 677–718. [DOI: 10.1037/a0037250](https://doi.org/10.1037/a0037250).
9. **Reis, H. T., & Shaver, P.** (1988). *Intimacy as an interpersonal process*. In S. Duck (Ed.), *Handbook of Personal Relationships*, 367–389. John Wiley & Sons.
10. **Reis, H. T., & Wheeler, L.** (1991). *Studying social interaction with the Rochester Interaction Record*. *Advances in Experimental Social Psychology*, 24, 269–318. [DOI: 10.1016/S0065-2601(08)60332-9](https://doi.org/10.1016/S0065-2601(08)60332-9).
11. **Ryan, R. M., & Deci, E. L.** (2000). *Self-determination theory and the facilitation of intrinsic motivation, social development, and well-being*. *American Psychologist*, 55(1), 68–78. [DOI: 10.1037/0003-066X.55.1.68](https://doi.org/10.1037/0003-066X.55.1.68).
12. **Ryff, C. D.** (1989). *Happiness is everything, or is it? Explorations on the meaning of psychological well-being*. *Journal of Personality and Social Psychology*, 57(6), 1069–1081. [DOI: 10.1037/0022-3514.57.6.1069](https://doi.org/10.1037/0022-3514.57.6.1069).
13. **Shiffman, S., Stone, A. A., & Hufford, M. R.** (2008). *Ecological momentary assessment*. *Annual Review of Clinical Psychology*, 4, 1–32. [DOI: 10.1146/annurev.clinpsy.3.022806.091415](https://doi.org/10.1146/annurev.clinpsy.3.022806.091415).
14. **Apple Inc.** (2023). *HKStateOfMind.Association*. Apple Developer Documentation.
