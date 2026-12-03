---
status: accepted
relates to: ADR-0032
---

> **Note (2026-10-17) — alpha reconciliation**: Two off-taxonomy labels appeared in 44 days of real data.
>
> - **`Personal`** ($N = 9$, all between 2026-09-05 and 09-07, never used since): pre-taxonomy residue, not a sixteenth factor. Retired. Historical rows are left intact — rewriting alpha data would violate the same truthfulness principle as ADR-0031.
> - **`Morning Anchor`** ($N = 9$, still in use): not legacy but a live defect. Every occurrence is a journal entry with `linked_affect_type = 'sleep_anchor'`, making it perfectly collinear with the link type and informationally empty. Reclassified as derived; stripped from the factor field. Its removal corrects `Sleep` from a reported $N = 10$ to a genuine $N = 1$ (ADR-0032).
>
> **`Commute`** and **`Nutrition`** recorded zero uses. `Commute` is structurally dead for this subject but may not be for others — flagged, not deleted. `Nutrition`'s absence is more likely a UI-salience failure than a real one, given that `Health` and `Exercise` were both used.

# Fifteen-Factor Canonical Context Taxonomy and Intimacy Deprecation

Alpha dogfooding revealed that provisional context factors `Intimacy` and `Growth` were semantically flawed. In particular, `Intimacy` suffered from acute ambiguity (conflating physical sexuality with emotional openness) while entirely excluding courtship, dating apps, and early romantic exploration. Furthermore, conflating intellectual challenge with meditative calm under a single `Growth` umbrella caused opposing energy shifts ($\Delta E$) to cancel each other out in Trigger Matrix attribution.

Journaly standardizes on a curated, 15-factor canonical taxonomy grounded in empirical Experience Sampling Method (ESM) and Day Reconstruction Method (DRM) frameworks:

1. **Romantic Life Bifurcation**: Deprecates `Intimacy` in favor of two non-stigmatizing factors: **`Partner`** (committed relationship moments and cohabitation) and **`Dating`** (courtship, dates, dating apps, and romantic search), aligning with Apple HealthKit clinical validation.
2. **Restorative vs. Eudaimonic Separation**: Retains **`Growth`** for developmental milestones, learning, and therapy, and introduces **`Mindfulness`** for meditation, breathwork, and somatic restoration to preserve orthogonal energy signals on the 5×5 Affect Grid.
3. **Domestic Labor Recognition**: Adds **`Chores`** as an independent daily maintenance factor distinct from career **`Work`**.
4. **Canonical Set**: The 15 factors are `Work`, `Chores`, `Social`, `Family`, `Partner`, `Dating`, `Solitude`, `Sleep`, `Exercise`, `Health`, `Nutrition`, `Growth`, `Mindfulness`, `Hobbies`, and `Commute`.
5. **Data Migration**: Existing alpha database records containing `"Intimacy"` in JSON array columns are automatically migrated to `"Partner"`.
