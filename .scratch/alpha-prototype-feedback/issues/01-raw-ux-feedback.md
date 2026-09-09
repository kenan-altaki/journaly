# Issue 01: Raw Alpha Prototype UX Feedback and Second Prototype Requirements

Status: needs-info
Type: grilling
Author: Kenan
Date: 2026-09-09

## Overview
User feedback gathered from 30-day solitary alpha dogfooding (`prototype/fastapi-alpha-runner`) to serve as input for Prototype 2 / UI iteration and architectural decision refinement.

## Raw Feedback

### General
- Should we force the user to meditate and process certain context factors?
- What about the typical idea of a journal/diary?
- Prototype 2 should perhaps focus on the UI.

### Daily Mood
- Previous positive experience with OhLife (programmable email schedule that user responds to, logging a journal entry).
- Journaly should aspire to be that simple.
- Mirror this functionality for Daily Mood to promote discipline.
- Daily Mood should ideally be recorded within a specific window (-3 -> +1 hours around bedtime).

### Momentary Emotion
- 5×5 Affect Grid with 13 divisions is praised: quick descriptor selection, keeps reporting honest with the scale.
- Intermediate grades seem to lack granularity.
- Consider having different emotion descriptors for each cell.
- Consider a 7×7 grid (-1, -0.67, -0.33, 0, 0.33, 0.67, 1) or 7×5 grid simulation to find the sweet spot.
- Intention: provide a shorter, more precise list of descriptors per cell to eliminate user over/under-reporting (e.g. (-1, -1) -> "slightly upset").

### Context Factors
- Needs a more intuitive UI.
- Research needed on:
  - Which factors to include
  - How to group them
  - Reminders about special factors if not logged

### Sleep Anchor
- Simplicity and discipline mirrored here.
- Sleep Anchor should be the first thing the user is "nagged" to input.
- Especially critical when the user decides that dreams are important.

## Round 1 Decisions (2026-09-09)
- **Q1 (OhLife Daily Mood Pattern)**: Adopted Option A. Local interactive push notifications during the bedtime Check-in Window (-3h to +1h) to provide 1-step inline logging into local SQLite with zero cloud transmission, fully upholding ADR-0001.
- **Q2 (Discipline & Accountability)**: Adopted Option A. Opt-in accountability reminders for morning Sleep Anchor and evening Daily Mood windows (re-notifying if uncompleted in the active window). Strictly rejects coercive locking, mandatory gating, or forced meditation.
- **Q3 (Affect Grid Granularity & Simulations)**: Adopted Option A. Prototype 2 will be a multi-variant UI prototype per UI.md with switchable variants (5×5 with 25 per-cell descriptor palettes vs. 7×5 vs. 7×7) to compare touch ergonomics, cognitive speed, and granularity.
- **Q4 (Context Factors UI & Grouping)**: Working hypothesis is Option A (3 categorized life domains + pinned essentials). Marked as **Research TODO** ([02-research-context-factor-grouping.md](02-research-context-factor-grouping.md)).
- **Q5 (Traditional Long-Form Diary)**: Marked as **Future Discussion** ([03-discussion-traditional-journaling-hierarchy.md](03-discussion-traditional-journaling-hierarchy.md)).

## Round 2 Decisions (2026-09-09)
- **Q1 (Sleep Anchor & Dream Trigger)**: Adopted Option A. Local notification scheduled for target wake time (with first-device-unlock detection) displaying a direct 1-tap "Record Dream" affordance to capture hypnopompic recall within the critical 5-minute window.
- **Q2 (Bedtime Daily Mood Re-notification Cadence)**: Adopted Option A. Bounded two-nudge cadence: initial invitation at Bedtime - 3h (e.g. 20:00), followed by a single accountability nudge at Bedtime - 30m (e.g. 22:30). Automatically transitions to Retrospective Log eligibility after midnight (per ADR-0014); hard cutoff at midday the following day.
- **Q3 (Descriptor Granularity per Cell)**: Adopted Option A. Curated 2–3 precise adjectives per grid cell across all variants with instant fast-log (selecting an adjective logs immediately, or tapping "Log" records the bare coordinate).
- **Q4 (Prototype 2 Hosting & Vessel)**: Adopted Option A. Branch `prototype/ui-granularity-variants` off `prototype/fastapi-alpha-runner`, integrating the floating variant switcher on top of the live FastAPI web runner.

Status: ready-for-agent

## Comments
- Kenan approved Round 1 and Round 2 recommended answers. Frontier is empty and shared understanding is reached.
