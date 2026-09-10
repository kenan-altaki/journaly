# Issue 01: Specification: Bounded Nudge State Machine and Pinned Factor Delivery

Status: ready-for-agent
Type: task
Author: Kenan
Date: 2026-09-10
Blocked by: 

## Objective
Specify the local notification scheduling state machine, wake-unlock trigger mechanics, and user-pinned factor persistence schema implementing [ADR-0027](file:///home/kenan/Documents/MTI/journaly/docs/adr/0027-bounded-nudges-and-pinned-factor-reminders.md).

## Requirements
1. **Notification State Machine**:
   - Model the two-nudge bounded lifecycle for evening Daily Mood Check-in Windows:
     - $T_0$ (Window Open, e.g., Bedtime − 3h): Post initial invitation.
     - $T_{\text{nudge}}$ (Pre-Close, e.g., Bedtime − 30m): If unlogged, post single accountability nudge.
     - Completion / Dismissal: Immediately cancel pending alerts upon successful check-in.
     - Midnight Transition: Transition window to Retrospective Log eligibility per [ADR-0014](file:///home/kenan/Documents/MTI/journaly/docs/adr/0014-permissive-retrospective-mood-logging-with-bias-flag.md) with hard cutoff at 12:00 PM next day.
2. **Morning Wake & Dream Anchor**:
   - Define first-device-unlock detection trigger at or after target wake time, delivering an actionable 1-tap "Record Dream" notification affordance.
3. **Pinned Factor Schema & UI Cue**:
   - SQLite schema / preferences model allowing the user to mark up to 4 canonical factors as `pinned`.
   - Notification text synthesizer formatting single combined awareness messages (e.g. *"Evening check-in window open • 2 daily essentials unlogged"*).
   - In-app visual accent specifications (subtle unlogged indicator dots on factor chips).

## Comments
- Spun out from Issue 02 in `alpha-prototype-feedback` to formalize non-punitive accountability.
