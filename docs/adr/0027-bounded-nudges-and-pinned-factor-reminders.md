---
status: accepted
---

# Bounded Nudges and User-Pinned Context Factor Reminders

Alpha dogfooding revealed an inherent product tension: without cadence prompts or accountability triggers, users frequently forget foundational check-ins (Sleep Anchor, Daily Mood) and overlook situational factors, yet coercive notification schemes destroy user trust and generate junk data.

Journaly establishes a non-punitive, bounded accountability model bridging [ADR-0012](0012-streak-free-non-punitive-cadence.md), [ADR-0014](0014-permissive-retrospective-mood-logging-with-bias-flag.md), and [ADR-0022](0022-passive-non-intrusive-notification-policy.md):

1. **Bounded Nudge Cadence**: Notification delivery within any user-configured Check-in Window is strictly capped at a maximum of two bounded alerts (an initial invitation at window opening and a single accountability nudge shortly before window close, e.g., Bedtime − 30m). Bounded nudges never repeat indefinitely and silently cancel once completed.
2. **First-Unlock Hypnopompic Recall**: Morning Sleep Anchor triggers synchronize with the user's first device unlock at or after target wake time, offering an immediate 1-tap "Record Dream" affordance to capture hypnopompic recall within the critical 5-minute waking window.
3. **Pinned Context Factors**: Users may optionally designate up to four canonical context factors as **Pinned Factors** (intentional daily tracking targets, e.g., `Sleep`, `Exercise`, `Mindfulness`).
4. **Single-Notification Multi-Factor Awareness**: Unlogged pinned factors are strictly forbidden from generating standalone push notification alerts. Instead, unlogged essentials are surfaced via quiet in-app visual accents (e.g., subtle dot indicators on factor chips) and optionally summarized within the already-scheduled evening Bounded Nudge copy (e.g., *"Evening check-in window open • 2 daily essentials unlogged"*).
5. **Anti-Coercion Guarantees**: Reminders contain zero guilt-inducing language, zero streak warnings, zero app-blocking gates, and strictly respect OS Focus and Do Not Disturb states. Missed windows silently transition to Retrospective Log eligibility after midnight per ADR-0014.
