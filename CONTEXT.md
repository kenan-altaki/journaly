# Journaly

Core domain model for Journaly, an offline-first personal journaling and mood-tracking system.

## Language

### Journaling

**Journal Entry**:
An unconstrained or template-guided reflective written record created by a user at a point in time.
_Avoid_: Post, article, note, log

**Attachment**:
A locally stored image or photograph linked to a Journal Entry.
_Avoid_: Asset, file, upload, media

**Template**:
A structured set of predefined prompts or sections used to seed the initial content of a Journal Entry.
_Avoid_: Form, questionnaire, preset

**Prompt**:
A targeted guiding question or reflection trigger contained within a Template.
_Avoid_: Question, suggestion, placeholder

**Adaptive Prompt**:
A context-aware reflection question suggested in the editor based on the user's immediate or linked Affect Grid position.
_Avoid_: Smart prompt, AI question, feeling prompt, suggested question

**Reflect Action**:
A contextual trigger from an existing Momentary Emotion, Sleep Anchor, or Daily Mood that initiates a Journal Entry explicitly linked to that affective event.
_Avoid_: Convert to note, reply, quote, attach note

**Linked Reflection**:
A Journal Entry created in direct association with an affective event (Momentary Emotion, Sleep Anchor, or Daily Mood), presented together with that event on the Timeline while maintaining independent persistence.
_Avoid_: Attached note, comment, sub-entry, caption

**Compound Card**:
A cohesive Timeline presentation unit that renders an affective event together with its Linked Reflection in a single visual card container.
_Avoid_: Merged card, grouped item, bundle, dual card

**Standalone Entry**:
A Journal Entry authored without linkage to an affective event, rendered as an independent narrative card on the Timeline.
_Avoid_: Unlinked note, free entry, orphan entry

### Emotional States

**Momentary Emotion**:
An acute, in-the-moment check-in capturing how the user feels right now, measured by valence and energy along with optional emotion descriptors and context factors.
_Avoid_: Mood swing, feeling, state, temporary mood

**Daily Mood**:
An aggregate, reflective evaluation of the user's overall affective disposition across an entire day, captured on the Affect Grid.
_Avoid_: Daily rating, daily score, day grade

**Predicted Daily Score**:
An algorithmically derived estimation of daily affect computed on-device from the day's Momentary Emotions to offer a comparison against the user's subjective Daily Mood.
_Avoid_: AI mood, day calculation, average score

**Valence**:
The degree of pleasantness or unpleasantness of an emotional state, ranging from negative to positive.
_Avoid_: Happiness score, positivity, mood value

**Energy**:
The level of physiological or psychological activation associated with an emotional state, ranging from lethargic to energized.
_Avoid_: Intensity, arousal, excitement level

**Emotion Descriptor**:
A precise vocabulary term used to label an affective state, guided by emotional granularity scaffolding.
_Avoid_: Tag, emotion label, feeling chip

**Context Factor**:
A situational or environmental attribute linked to an emotional state or entry, selected from the canonical 15-factor taxonomy (Work, Chores, Social, Family, Partner, Dating, Solitude, Sleep, Exercise, Health, Nutrition, Growth, Mindfulness, Hobbies, Commute).
_Avoid_: Category, activity tag, trigger

**Pinned Factor**:
A user-selected Context Factor designated for intentional daily tracking and gentle in-app elevation during check-ins.
_Avoid_: Goal, habit, target, required factor

**Affect Grid**:
A discrete 5×5 matrix mapping Energy across Valence to capture emotional states with universal accessibility and optimal cognitive resolution.
_Avoid_: Mood grid, feeling matrix, continuous plane, affect coordinate

**Homeostasis**:
The central equilibrium state (Neutral Valence, Moderate Energy) on the Affect Grid representing baseline physiological balance.
_Avoid_: Zero point, center cell, neutral coordinate, default state

**Sleep Anchor**:
A foundational morning check-in capturing sleep quality and dream presence to establish the day's baseline affect.
_Avoid_: Sleep log, sleep rating

**Dream Entry**:
A qualitative record of a recalled dream captured during a Sleep Anchor, annotated with an affective tone.
_Avoid_: Dream log, nightmare note

**Retrospective Log**:
A Daily Mood recorded after the day has concluded (permissible until midday the following day), flagged to separate recall bias from real-time baselines.
_Avoid_: Backdated mood, late entry, past rating, yesterday's score

**Emotional Ambivalence**:
The concurrent or rapidly alternating experience of conflicting affective states, represented in Journaly through rapid consecutive Momentary Emotions or cross-spectrum Emotion Descriptors rather than multi-coordinate grid selections.
_Avoid_: Mixed mood, dual score, split emotion, multi-point affect

**Rapid Multi-Entry**:
A low-friction interaction pattern enabling users to record consecutive discrete Momentary Emotions back-to-back without navigation penalties, preserving independent context factor attribution for complex emotional states.
_Avoid_: Batch check-in, multi-log, bulk entry

### Scheduling & Cadence

**Check-in Window**:
A user-configured daily timeframe—customizable per day of the week—for triggering local reminders for Momentary Emotions or Daily Moods.
_Avoid_: Alarm, alert, notification time

**Bounded Nudge**:
A scheduled, strictly non-repeating local notification delivered at a defined offset within a Check-in Window to invite completion without coercive persistence.
_Avoid_: Nag, alarm, re-alert, follow-up ping

### Navigation & Exploration

**Timeline**:
A unified, reverse-chronological stream presenting Journal Entries, Momentary Emotions, Sleep Anchors, and Daily Moods.
_Avoid_: Feed, river, history list, activity stream

**Mood Calendar**:
A monthly visual grid displaying Daily Moods and affective states as a color-coded heatmap.
_Avoid_: Habit grid, date picker, calendar view

**Facet Search**:
A multi-criteria querying interface filtering records across text, affect quadrants, emotion descriptors, context factors, and date ranges.
_Avoid_: Filter bar, advanced search, tag search

### Analytics & Reflection

**Reflection Card**:
An instant daily summary card aggregating momentary check-ins, sleep baselines, and journal highlights for immediate end-of-day review.
_Avoid_: Daily summary, day review, recap widget

**Trigger Matrix**:
A rank-ordered attribution model mapping context factors to their net delta impact on valence and energy.
_Avoid_: Trigger list, cause-and-effect report

**Recovery Latency**:
The measured duration required for an affective state to return to baseline following an acute negative delta shift.
_Avoid_: Bounce-back time, healing speed

**Engine Diagnostic**:
An internal analytical view exposing sample size, variance, and correlation significance to validate statistical power during alpha testing.
_Avoid_: Debug stats, dev mode

### Safety & Wellbeing

**Safety Card**:
A discreet, non-diagnostic on-device prompt offering grounding exercises and crisis contact resources when acute negative affect thresholds are met.
_Avoid_: Crisis popup, alert modal, suicide warning, emergency screen

### Security & Storage

**Vault** (Phase 2):
A password-protected, AES-256 encrypted zip archive containing exported local database records, markdown documents, and attachments for PC extraction and archiving.
_Avoid_: Backup file, export dump, zip container

**Full Restore** (Phase 2):
A complete rehydration of the local database and attachments from a Vault onto a fresh installation.
_Avoid_: Overwrite, wipe, hard reset

**Merge Restore** (Phase 2):
A non-destructive recovery operation that reconciles records from a Vault into an existing active local database without overwriting newer unbacked-up data.
_Avoid_: Sync, import, batch add

**Trash**:
A temporary holding state where deleted records are retained for 30 days before permanent erasure.
_Avoid_: Recycle bin, bin, deleted items

**Passcode**:
A knowledge-based secret (PIN or passphrase) configured by the user to authenticate access to Journaly, providing legal compulsion resistance.
_Avoid_: App PIN, master password, device lock, login code

