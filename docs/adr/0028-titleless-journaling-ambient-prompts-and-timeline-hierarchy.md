---
status: accepted (subject-confounded)
---

> **Note (2026-10-17)**: Contingent and unvalidated. This ADR's premise — that long-form authoring needs a prominent door alongside affect check-ins — was tested on a single subject who does not enjoy long-form journaling. Of 130 entries recorded during the 44-day alpha, 129 were captions on affect events (median 70.5 characters) and 1 was standalone. That is evidence about the subject, not about the design. Re-testing requires a second subject, which is blocked behind Vault export and written consent (ADR-0023). Nothing here says journaling lacks purpose — only that this alpha could not test it.

# Title-less Journaling, Ambient Adaptive Prompts, and Unified Timeline Hierarchy

To balance unconstrained long-form reflective writing with sub-5-second momentary affective tracking ([ADR-0024](0024-unified-reflective-journaling-and-compound-timeline-cards.md)), Journaly establishes the navigation hierarchy, editor mechanics, and card presentation for freeform journaling:

1. **Unified Timeline Navigation**: Rather than segregating the app into disjoint tabs for mood tracking versus diary writing, Journaly uses a single, chronological Timeline feed. A persistent central creation action (`+`) opens a clean multi-action sheet providing instant access to momentary affect logging, unconstrained journal writing, and active anchor windows.
2. **Title-less Journal Entries**: The `JournalEntry` domain entity completely eliminates title fields from both database schema and authoring UI. All reflections are captured as pure, frictionless stream-of-consciousness text, identified on the Timeline by timestamp and opening excerpt. Major milestone entries may utilize standard Markdown headings (`# Heading`) directly within the body text without schema overhead.
3. **Ambient Adaptive Prompts**: When authoring reflections linked to affective events, the editor opens directly to a blank canvas with cursor auto-focused. Non-intrusive [Adaptive Prompts](../../CONTEXT.md) float quietly as ambient suggestion chips above the keyboard based on deterministic, offline Circumplex quadrant and context factor rules, requiring zero cloud/LLM inference.
4. **Timeline Compound Card Density**: Narrative entries on the Timeline are bounded to a clean 3-line excerpt fading into an in-place expansion affordance. [Compound Cards](../../CONTEXT.md) unify the affective badge and linked narrative in a single container.
5. **Affect-Anchored Chronology**: Compound Cards remain chronologically anchored to the timestamp of the originating affective event, preserving the causal temporal progression of the user's day while displaying a secondary reflection timestamp footnote.
6. **Bi-Directional Decoupling Safety**: Standalone journal entries and bare affect check-ins can be retroactively linked or unlinked safely via contextual menus without data loss or orphan deletion.
