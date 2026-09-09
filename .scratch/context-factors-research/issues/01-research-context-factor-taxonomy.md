# Research Context Factor Taxonomy and Ontologies

Status: resolved
Type: research

## Context
During alpha dogfooding, the user noted that the current default Context Factors (`Work`, `Personal`, `Sleep`, `Social`, `Family`, `Health`, `Exercise`, `Hobbies`, `Commute`, `Nutrition`, `Solitude`) lack adequate representation for romantic life and personal growth. While temporary terms `Intimacy` and `Growth` were adopted, the user requested that this taxonomy be researched thoroughly in the future.

## Research Questions
1. What standardized ecological momentary assessment (EMA) or psychological taxonomies exist for situational context factors (e.g., ESM, Experience Sampling Method)?
2. How should intimate relationships, dating, romance, and partnership be categorized without stigmatizing or restrictive phrasing?
3. How should personal growth, self-development, spirituality, learning, and mindfulness be represented in self-directed journaling?
4. What is the optimal balance between a curated, universal default taxonomy and user-defined custom tags in minimizing logging friction while preserving Trigger Matrix attribution power?

## Answer

Comprehensive research has been completed and saved to [context-factor-taxonomies.md](file:///home/kenan/Documents/MTI/journaly/docs/research/context-factor-taxonomies.md). Key findings by research question:

### 1. Standardized EMA and Situational Taxonomies
- **Tripartite ESM Framework (Larson & Csikszentmihalyi, 1983; 2014):** Canonical ESM decomposes situations into three orthogonal dimensions: *Where* (location), *Who* (interpersonal presence), and *What* (activity). In mobile personal informatics, these are compressed into a flat list to prevent multi-dropdown survey fatigue.
- **Kahneman et al. (2004) Day Reconstruction Method (DRM):** In a study of 909 individuals, "Intimate relations" was identified as producing the highest net positive affect (+4.74), followed by "Socializing" (+4.12) and "Praying/worshipping/meditating" (+3.76), with "Working" (+2.65) and "Commuting" (+2.09) producing the lowest. Intimacy and contemplative practice are distinct, high-leverage affective drivers.
- **Situational Eight DIAMONDS (Rauthmann et al., 2014):** Empirically derived psychological situation dimensions: *Duty*, *Intellect*, *Adversity*, *Mating*, *pOsitivity*, *Negativity*, *Deception*, and *Sociality*. Notice that *Mating* (courtship/romance) and *Intellect* (learning/growth) are primary orthogonal dimensions.
- **Apple HealthKit (`HKStateOfMind.Association`, iOS 17+):** Defines 18 clinically vetted associations: `community`, `currentEvents`, `dating`, `education`, `family`, `fitness`, `friends`, `health`, `hobbies`, `identity`, `money`, `partner`, `selfCare`, `spirituality`, `tasks`, `travel`, `weather`, and `work`.

### 2. Romantic Life Categorization: Beyond "Intimacy"
- **Pitfalls of `Intimacy`:** The term suffers from semantic ambiguity between psychological vulnerability (Reis & Shaver, 1988) and sexual euphemism. It also completely excludes active dating, dating apps, crushes, and heartbreak, while inducing privacy self-consciousness in public settings.
- **Primary Recommendations:**
  - **Preferred (Dual-Chip):** Adopt Apple Health's clinical separation into **`Partner`** (committed dyadic presence/interactions) and **`Dating`** (courtship, dates, dating apps, romantic search).
  - **Single-Chip Alternative:** If constrained to one chip, use **`Romance`** (warm, non-euphemistic, universally understood across both dating and committed relationships) rather than `Intimacy`.

### 3. Personal Growth, Learning, and Mindfulness
- **Eudaimonic Grounding:** Ryff's (1989) Scales of Psychological Well-Being and Deci & Ryan's (2000) Self-Determination Theory establish *Personal Growth* and *Competence* (mastery/learning) as foundational psychological needs.
- **Opposing Affective Signatures:** Intellectual learning and mastery (`Growth` / `Learning`) generate high-energy cognitive activation ($\Delta E > 0$), whereas contemplative restoration (`Mindfulness` / `Self-Care`) generates low-energy parasympathetic centering ($\Delta E < 0$).
- **Recommendation:** Retain **`Growth`** for developmental milestones, therapy, and learning, and add **`Mindfulness`** (or **`Self-Care`**) to isolate contemplative restoration and emotional self-regulation, preventing signal cancellation in the Trigger Matrix.

### 4. Optimal Balance: Curated Defaults vs. Custom Tags
- **Cognitive Budget (HCI):** Hick-Hyman Law and assessment fatigue (Shiffman et al., 2008) require $< 5$ second logging friction. On mobile viewports, 12–16 chips fit without scrolling; longer flat lists degrade compliance.
- **Statistical Power (Trigger Matrix):** Custom tags suffer from extreme sparsity ($N=1$ or $N=2$), yielding massive standard error $SE = \sigma / \sqrt{N}$ and spurious attributions. Curated factors pool data quickly to reach $N \ge 10$ ($p < 0.05$).
- **The 3-Tier Hybrid Solution:**
  1. **Tier 1:** Curated canonical set of 15 standard factors (1-tap toggle chips, powering pooled Trigger Matrix attribution).
  2. **Tier 2:** Freeform user custom `#tags` (indexed for Facet Search and qualitative depth).
  3. **Tier 3:** Optional rollup aliasing (custom tags can map to a canonical parent factor, e.g., `#running` $\rightarrow$ `Exercise`).

### Synthesized 15 Standard Factors for Journaly
- **Productive / Duty:** `Work`, `Chores`
- **Interpersonal:** `Social`, `Family`, `Partner`, `Dating`, `Solitude`
- **Physical / Somatic:** `Sleep`, `Exercise`, `Health`, `Nutrition`
- **Eudaimonic / Restorative:** `Growth`, `Mindfulness`
- **Leisure & Environment:** `Hobbies`, `Commute`
