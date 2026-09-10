# Issue 02: Research Context Factor Grouping and Unlogged Factor Reminders

Status: resolved
Type: research
Author: Kenan
Date: 2026-09-09
Blocked by: 

## Objective
Investigate optimal cognitive grouping, visual categorization, and reminder mechanisms for the canonical 15-factor context taxonomy ([ADR-0025](file:///home/kenan/Documents/MTI/journaly/docs/adr/0025-fifteen-factor-canonical-context-taxonomy.md)) to eliminate UI clutter and user fatigue during check-ins.

## Working Hypothesis
Option A: Three distinct visual life domains:
1. **Body & Rest**: Sleep, Exercise, Health, Nutrition, Mindfulness
2. **Productivity**: Work, Chores, Commute, Growth
3. **Social & Personal**: Partner, Dating, Family, Social, Hobbies, Solitude

With pinned/starred user essentials that trigger gentle nudges if unlogged during designated daily windows.

## Questions to Investigate
1. What grouping patterns are clinically proven in Experience Sampling Method (ESM) and Day Reconstruction Method (DRM) to prevent selection bias and tap fatigue?
2. How should "special factor reminders" operate without crossing into guilt or coercive nagging ([ADR-0012](file:///home/kenan/Documents/MTI/journaly/docs/adr/0012-streak-free-non-punitive-cadence.md))?
3. What is the optimal UI presentation (e.g. segmented chips, multi-column cards, accordion drawer, or time-of-day contextual elevation)?

## Answer
Resolved via UX Grilling on 2026-09-10. This issue has been decomposed into two dedicated, first-class epics:
1. **Context Factor Grouping & UI Presentation**: Spun out into [`.scratch/context-factor-grouping/`](../context-factor-grouping/map.md) to research ESM/DRM cognitive categorization and prototype visual layouts without tap fatigue.
2. **Non-Punitive Discipline & Habit Mechanics**: Spun out into [`.scratch/non-punitive-discipline/`](../non-punitive-discipline/map.md) to specify Bounded Nudges, Check-in Windows, and Pinned Factor cues, ratified in [ADR-0027](file:///home/kenan/Documents/MTI/journaly/docs/adr/0027-bounded-nudges-and-pinned-factor-reminders.md).

## Comments
- Decomposed and superseded by `.scratch/context-factor-grouping/` and `.scratch/non-punitive-discipline/`.
