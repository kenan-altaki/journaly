# Problem Statement

This document states what Journaly is trying to solve. It is not a decision record — it is the thing decisions are measured against. Where an ADR and this document disagree, this document wins and the ADR is wrong.

## The problem

> Can a person record how they feel, repeatedly over months, such that the same felt state yields the same label, different felt states yield different labels, and the labelling holds up when they are least able to introspect — without the act of recording becoming work?

Everything else in Journaly — the timeline, the analytics, the journaling, the export — is downstream of that question or decorative. If affect labelling is unreliable, every engine built on top of it is computing precisely on noise.

## Why "accurate" is the wrong word

Accuracy requires a ground truth to be accurate *against*. No external instrument knows what a person actually felt at 14:32, so emotional accuracy is unfalsifiable and cannot be optimised. Two properties can be measured, and they are what the problem above is really asking for:

**Reliability** — the same felt state produces the same label on two occasions. This is the "repeatable" half. It is directly measurable, and it is where the current design was found wanting: across the three descriptor palettes authored in a single sitting, 61 of 77 shared descriptors were placed at different coordinates, with `Radiant` moving 1.33 units — two thirds of the energy axis.

**Discrimination** — two states that feel different produce different labels. This is what intensity and overlapping descriptors are about. An instrument with perfect reliability and no discrimination returns the same answer always and tells you nothing.

## The one available validity check

Reliability and discrimination are internal properties; neither proves the readings correspond to anything real. Journaly has exactly one external referent available without a second instrument: **the divergence between the Predicted Daily Score and the subjective Daily Mood** (ADR-0009). If labelling is sound, a day's momentary readings should aggregate toward that day's reflective verdict. Persistent divergence is an error signal about the instrument, not about the user.

This is weak evidence — both sides come from the same person — but it is the only convergent check compatible with the N-of-1 privacy constraint (ADR-0023).

## The binding constraint

**Reliability under low introspective capacity outranks speed.**

Alpha feedback reported that descriptor selection became fuzzy "due to the mental state at the time of selection" — the instrument's reliability degrades as a function of the quantity it is measuring. A method that is reliable at $v = 0.0$ and unreliable at $v = -0.8$ is broken exactly where the Safety Card (ADR-0013) depends on it most.

The sub-5-second check-in budget remains a goal, but it is now secondary. Make it work, then make it fast. This reverses the ordering assumed by ADR-0018, ADR-0024 and ADR-0026.

## What is not the problem

- **Journaling.** Valuable as a byproduct — it keeps the subject logging daily and is the only qualitative record of *why* a label felt wrong — but it is not what the product is for. Of 130 entries recorded during the alpha, 129 were captions on affect events and 1 was standalone.
- **Analytics surface area.** The Trigger Matrix, Recovery Latency and Reflection Card are consumers of the measurement. None of them can be better than their input.
- **Resolution of the input grid.** Once the stored coordinate derives from the descriptor (ADR-0029), grid resolution is a navigation detail, not a measurement property.

## How this document came to exist

28 ADRs were written before this statement. Roughly a third of them are decisions about a measurement instrument whose requirements had never been recorded — which is why a 44-day alpha kept dislodging them. Those ADRs are marked `provisional`. They are not wrong by default; they are simply unjustified until re-tested against the criteria above.
