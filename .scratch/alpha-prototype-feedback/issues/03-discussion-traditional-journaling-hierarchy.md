# Issue 03: Discussion: Traditional Diary/Journaling vs. Affect Check-in UI Hierarchy

Status: resolved
Type: grilling
Author: Kenan
Date: 2026-09-09
Blocked by: 

## Objective
Explore the relationship and top-level navigation hierarchy between traditional freeform long-form journaling (diary) and rapid affective check-ins (Affect Grid, Sleep Anchor, Daily Mood) per [ADR-0024](../../docs/adr/0024-unified-reflective-journaling-and-compound-timeline-cards.md).

## Grilling Decisions (2026-09-10)

1. **Top-Level Navigation**: Adopted unified Timeline tab with central persistent `+` action sheet providing distinct entry doors: *Log Emotion* (Affect Grid), *Write Journal Entry* (blank canvas), and active anchor window triggers (*Sleep Anchor*, *Daily Mood*).
2. **Title-less Journal Entries**: Completely eliminated title fields from database schema and UI. All reflections are pure, frictionless stream-of-consciousness text, identified by timestamp and opening excerpt. Milestone headers can be authored organically using Markdown `# Headings` within the body.
3. **Ambient Adaptive Prompts**: Quiet suggestion chips float above the keyboard driven by a local deterministic Circumplex quadrant and context factor dictionary; zero cloud or LLM reliance.
4. **Timeline Compound Card Density**: Bounded 3-line excerpt fading into an in-place expansion affordance.
5. **Temporal Anchoring**: Compound Cards remain anchored to the timestamp of the originating affective event to preserve chronological narrative integrity.
6. **Bi-Directional Decoupling Safety**: Standalone entries and affect check-ins can be linked or unlinked retroactively via contextual menus without data loss.
7. **Unified Search**: Single search experience querying both SQLite FTS5 narrative text and affective descriptors/tags.

Formally ratified in [ADR-0028](../../docs/adr/0028-titleless-journaling-ambient-prompts-and-timeline-hierarchy.md).

## Comments
- Grilling completed 2026-09-10; frontier empty and shared understanding reached.

