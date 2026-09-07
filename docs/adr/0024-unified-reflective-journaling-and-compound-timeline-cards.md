---
status: accepted
supersedes: ADR-0011
---

# Unified Reflective Journaling and Compound Timeline Cards

Rather than maintaining fragmented, ad-hoc string annotations across distinct check-in entities (`note`, `notes`, `reflection_note`), Journaly unifies all narrative text under the first-class `JournalEntry` domain entity. Any check-in (Momentary Emotion, Sleep Anchor, or Daily Mood) can be created with or subsequently linked to an optional `JournalEntry` via polymorphic linkage (`linked_affect_type` and `linked_affect_id`). On the Timeline, when an affective event has a linked reflection, it is rendered as a single cohesive compound card rather than two disconnected entries, while unlinked journal entries remain distinct standalone items. When an affective event is deleted, the linked reflection is preserved as a standalone entry to guarantee orphan preservation.
