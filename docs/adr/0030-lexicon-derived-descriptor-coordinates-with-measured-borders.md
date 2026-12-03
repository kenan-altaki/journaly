---
status: accepted
relates to: ADR-0029, ADR-0018
---

# Lexicon-Derived Descriptor Coordinates with Measured Borders

Under ADR-0029 the Emotion Descriptor carries the canonical affect coordinate, which makes the descriptor-to-coordinate mapping the single load-bearing fact in the measurement model. Hand placement has already failed its repeatability test: across the three palettes authored in one sitting during Prototype 2, 61 of 77 shared descriptors were placed at different coordinates, 26 of them by more than one full grid step, and `Radiant` by 1.33 units. Journaly therefore derives descriptor coordinates and borders from published affective-norms lexica rather than authoring them.

1. **Centres from published norms.** Each descriptor's direction is derived from an established valence/arousal norms lexicon (NRC-VAD, or Warriner et al. 2013), rescaled to Journaly's $[-1, 1]$ space. Any deviation is an explicit, individually listed override with a written reason — never a silent re-placement.
2. **Borders from measured rater disagreement.** Each descriptor carries a **Descriptor Border** derived from its published rating standard deviation. Overlap between adjacent descriptors is therefore a measured property of the language rather than a tuning knob: words raters agree on (`Exhausted`) get tight borders, words raters disagree on (`Mellow`, `Restless`) get wide ones. Notably, the words with the widest published disagreement are the same ones the Prototype 2 palettes placed most inconsistently.
3. **Borders double as a pruning diagnostic.** A descriptor whose border is wide enough to overlap a large fraction of the plane is too vague to function as a label and is cut from the palette rather than tuned.
4. **Definitions ship with the lexicon.** The plain-language gloss needed by non-native speakers is authored once as domain data, surfaced only through progressive disclosure (long-press / info), never inline — inline definitions would consume the check-in budget they are meant to protect.

## Consequences

- **The mapping is stable, not objective.** Population norms are not ground truth for an individual, and this ADR does not claim they are. What it buys is *consistency*: ADR-0008 attributes affect by delta against the user's own rolling baseline, so a consistently-offset scale yields correct deltas where an inconsistent well-centred one does not.
- **Translation becomes tractable.** Attaching coordinates to English words would make every translation an unaudited re-placement decision. Multilingual norm extensions give translated descriptors a derivation rather than a guess.
- **The existing dataset is recoverable.** 111 of 112 recorded Momentary Emotions carry a descriptor, so canonical coordinates can be computed for nearly the whole alpha. They are written to new columns; the original taps are retained as Approach Coordinates and never overwritten (ADR-0032).
