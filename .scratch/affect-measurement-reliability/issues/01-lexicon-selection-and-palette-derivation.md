# Issue 01: Lexicon Selection and Descriptor Palette Derivation

Status: ready-for-agent
Type: research
Author: Kenan
Date: 2026-10-17
Blocked by:

## Objective

Choose the affective-norms lexicon that will supply Emotion Descriptor centres and Descriptor Borders under [ADR-0030](../../../docs/adr/0030-lexicon-derived-descriptor-coordinates-with-measured-borders.md), and derive the Prototype 3 palette from it.

This is the load-bearing data in the whole measurement model. Hand placement has already been measured and found unrepeatable: across the three Prototype 2 palettes authored in one sitting, 61 of 77 shared descriptors were placed at different coordinates, 26 of them by more than one grid step, and `Radiant` by 1.33 units.

## Questions

1. **Which lexicon?** NRC-VAD and Warriner et al. (2013) are the two candidates. Compare on: coverage of affect adjectives (not general vocabulary), whether per-word rating **standard deviations** are published (required — borders depend on them), licence terms compatible with an offline bundled app, and availability of multilingual extensions.
2. **Rescaling.** How are the lexicon's native scales mapped onto Journaly's $[-1, 1]$ valence and energy axes, and does the mapping preserve relative distances?
3. **Border sizing.** How does a published rating SD become a Descriptor Border radius in that space? What SD threshold marks a word as too vague to keep?
4. **Palette composition.** Which descriptors survive, and how many? The 44-day alpha used 58 distinct descriptors out of roughly 98 available in the 7×7 palette — report which of the previously-used words have lexicon entries and which do not.
5. **Overrides.** Produce the explicit override list, each with a written reason. An empty list is the preferred outcome.
6. **Definitions.** Confirm whether the chosen source supplies, or can be paired with, plain-language glosses for the non-native-speaker requirement.

## Deliverable

A research document under `docs/research/` following the existing convention, plus the derived palette data ready to drop into Prototype 3.

## Comments

- Spun out from the 2026-10-17 grilling of [`prototype-feedback.md`](../../../prototype-feedback.md); see [map.md](../map.md).
