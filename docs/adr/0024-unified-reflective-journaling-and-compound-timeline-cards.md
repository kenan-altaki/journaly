---
status: accepted (subject-confounded)
supersedes: ADR-0011
---

> **Note (2026-10-17)**: Contingent. The linkage and orphan-preservation mechanics below are sound and strongly supported by alpha usage. The surrounding assumption about how much narrative writing users want is subject-confounded — see ADR-0028. Journaling is a byproduct of the measurement effort, not its purpose; see [the problem statement](../problem-statement.md).

# Unified Reflective Journaling and Compound Timeline Cards

Rather than maintaining fragmented, ad-hoc string annotations across distinct check-in entities (`note`, `notes`, `reflection_note`), Journaly unifies all narrative text under the first-class `JournalEntry` domain entity. Any check-in (Momentary Emotion, Sleep Anchor, or Daily Mood) can be created with or subsequently linked to an optional `JournalEntry` via polymorphic linkage (`linked_affect_type` and `linked_affect_id`). On the Timeline, when an affective event has a linked reflection, it is rendered as a single cohesive compound card rather than two disconnected entries, while unlinked journal entries remain distinct standalone items. When an affective event is deleted, the linked reflection is preserved as a standalone entry to guarantee orphan preservation.
