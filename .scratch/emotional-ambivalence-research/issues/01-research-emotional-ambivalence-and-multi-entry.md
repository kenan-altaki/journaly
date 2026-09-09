# Research Emotional Ambivalence: Multi-Cell Affect Grid Selection vs Multiple Check-ins

Status: resolved
Type: research

## Context
During alpha dogfooding, the user raised the question of emotional ambivalence (experiencing conflicting emotions, e.g. feeling both high positive excitement and acute anxiety). Selecting multiple coordinates/cells on a single 5×5 Affect Grid was rejected because an affect coordinate represents a single instantaneous vector $(v, e)$ in Russell's circumplex model. The user suggested investigating whether steering users to record multiple discrete check-in entries is the optimal psychological pattern for capturing complex or ambivalent emotional states.

## Research Questions
1. Does the Russell (1980) circumplex model mathematically permit co-activation of opposing valence/energy states, or does instantaneous core affect represent a single vector $(v, e)$?
2. How do modern EMA (Ecological Momentary Assessment) studies handle emotional ambivalence and mixed feelings (e.g. bittersweet, anxious excitement)?
3. What is the cognitive friction and UX impact of prompting or steering a user to log two consecutive check-ins versus selecting multiple points on an affect plane?
4. How does single-coordinate check-in logging affect the statistical validity of the Trigger Matrix and Baseline Attribution models compared to multi-coordinate representations?

## Answer

Comprehensive research has been completed and documented in [docs/research/emotional-ambivalence-and-multi-entry.md](file:///home/kenan/Documents/MTI/journaly/docs/research/emotional-ambivalence-and-multi-entry.md).

### 1. Russell's Circumplex & Instantaneous Core Affect
- In Russell's circumplex model (Russell, 1980; Russell & Barrett, 1999; Russell, 2003), **core affect** is an elementary, neurophysiological state consciously accessible as a single integrated feeling of pleasure/displeasure and activation/deactivation.
- Because valence is a continuous bipolar axis ($[-1.0, 1.0]$), an organism at instant $t$ occupies exactly **one coordinate position $(v, e)$**. Opposing somatic activations mathematically sum into a single resultant vector.
- While the Evaluative Space Model (ESM; Cacioppo & Berntson, 1994, 1999; Larsen, McGraw, & Cacioppo, 2001) proves the brain possesses separable appetitive and aversive circuits that can be concurrently activated (bivariate substrates), projecting these onto a Valence × Energy circumplex plane yields an integrated net coordinate.
- Barrett's Conceptual Act Theory (Barrett, 2006, 2017) clarifies that the coordinate $(v, e)$ represents the low-dimensional somatic state, while ambivalence/mixed emotions reside in high-dimensional **conceptual categorization (emotional granularity)**.

### 2. EMA Methodologies for Mixed Emotions
- Standard clinical Affect Grid protocols (Russell, Weiss, & Mendelsohn, 1989) strictly mandate placing a **single mark ("X")**; there is no psychometric precedent for multi-mark Affect Grids.
- In bivariate measures like the Evaluative Space Grid (ESG; Larsen et al., 2009), axes are Positivity (0–4) × Negativity (0–4), yet participants still place only a single point.
- Modern clinical and mobile health standards (Apple HealthKit `HKStateOfMind`, Yale *How We Feel*) employ a **Two-Tier Architecture**: Tier 1 captures a single core affect point; Tier 2 permits **multi-select emotion descriptors** across the entire vocabulary (e.g., selecting both "Grateful" and "Anxious").
- For conflicting affective reactions to distinct life events, EMA standard practice relies on **discrete event-contingent sampling** (multiple check-ins across time).

### 3. Cognitive Friction & UX Trade-offs
- **Multi-Cell Grid Selection Rejected**: Selecting multiple cells on a 5×5 grid violates WAI-ARIA 1.2 screen-reader grid accessibility (violating ADR-0018), creates decision paralysis (destroying the sub-5-second interaction budget), and produces user alienation when opposing cells average into an emotionally flat "Neutral" state.
- **Permissive Rapid Multi-Entry Recommended**: Ambivalence in daily life is almost always stimulus-specific (e.g., excitement about `Partner` vs. anxiety about `Work`). Allowing/steering users to log two consecutive check-ins cleanly mirrors human cognition, preserves independent context attribution, and maintains a sub-5-second interaction budget per entry without intrusive modals.
- **In-Entry Adjective Granularity**: For single-entry ambivalent states (e.g., bittersweet moments), users anchor to a single core coordinate (or Homeostasis) and multi-select cross-spectrum Emotion Descriptors.

### 4. Mathematical Validity of Trigger Matrix & Attribution Models
- In Journaly's attribution engine (`compute_trigger_matrix`):
  - **Averaging Multi-Coordinates**: Results in catastrophic **vector cancellation**. Opposing valences ($+1.0$ and $-1.0$) average to $0.0$, driving factor impact deltas ($\Delta V$) toward zero and completely masking acute emotional drivers (severe Type II error).
  - **Unbundled Factor Cross-Talk**: Distributing multiple coordinates across all attached context factors explodes within-factor variance ($s^2$), inflates $p$-values, violates sample independence (i.i.d.), and destroys statistical power.
- **Discrete Multi-Entry Integrity**: Logging discrete check-ins ensures clean, orthogonal causal attribution ($\Delta V_{\text{Partner}} > 0, \Delta V_{\text{Work}} < 0$), true variance estimation, unbiased rolling baselines, legitimate sample size accumulation ($N \ge 10$ for "Robust" confidence), and preserves temporal resolution for recovery latency tracking.
