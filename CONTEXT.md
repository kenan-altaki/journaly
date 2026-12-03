# Journaly

Core domain model for Journaly, an offline-first personal mood-tracking and journaling system.

Affect measurement leads this document because it is what the product is for; see [the problem statement](docs/problem-statement.md). Journaling is a byproduct.

## Language

### Emotional States

**Momentary Emotion**:
An acute, in-the-moment check-in capturing how the user feels right now, expressed as a single Emotion Descriptor at a stated Intensity, along with optional co-present labels and context factors.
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
_Avoid_: Arousal, excitement level

**Bearing**:
The direction of an affective state away from Homeostasis, identifying which feeling it is. Carried by the Emotion Descriptor rather than chosen directly.
_Avoid_: Angle, quadrant, heading, mood type

**Intensity**:
How strongly an affective state is felt, expressed as distance from Homeostasis. Supplied by the user, because magnitude is the one component only the person feeling it can report.
_Avoid_: Severity, strength, magnitude, energy, arousal

**Emotion Descriptor**:
A precise vocabulary term used to label an affective state, carrying the canonical Bearing for that state along with a plain-language definition.
_Avoid_: Tag, emotion label, feeling chip

**Descriptor Border**:
The region of affect space an Emotion Descriptor plausibly covers, sized by how much people disagree about the word. Borders overlap, and the overlap is what makes several descriptors reachable from one search.
_Avoid_: Radius, tolerance, zone, hitbox

**Descriptor Breadth**:
A user-controlled setting governing how wide an area is searched when looking for an Emotion Descriptor, and therefore how many candidates are offered.
_Avoid_: Blast radius, precision, fuzziness, sensitivity

**Primary Descriptor**:
The single confirmed Emotion Descriptor that supplies an entry's Bearing. Exactly one exists per check-in.
_Avoid_: Main emotion, first tag, dominant feeling

**Co-present Label**:
An additional Emotion Descriptor confirmed alongside the Primary Descriptor, recorded without coordinate authority. Labels that sit far apart in affect space are how Emotional Ambivalence becomes detectable.
_Avoid_: Secondary emotion, extra tag, sub-label

**Context Factor**:
A situational or environmental attribute linked to an emotional state or entry, selected from the canonical 15-factor taxonomy (Work, Chores, Social, Family, Partner, Dating, Solitude, Sleep, Exercise, Health, Nutrition, Growth, Mindfulness, Hobbies, Commute). A factor is either chosen by the user or a System-Attached Factor, and only the former counts as evidence.
_Avoid_: Category, activity tag, trigger

**Pinned Factor**:
A user-selected Context Factor designated for intentional daily tracking and gentle in-app elevation during check-ins.
_Avoid_: Goal, habit, target, required factor

**Affect Grid**:
The navigational surface across Energy and Valence on which a user searches for an Emotion Descriptor. It locates words; it does not measure feelings.
_Avoid_: Mood grid, feeling matrix, affect coordinate, 5x5 grid

**Homeostasis**:
The central equilibrium state (Neutral Valence, Moderate Energy) representing baseline physiological balance. It has no Bearing and no Emotion Descriptor, so it is reached directly rather than by searching.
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
The concurrent or rapidly alternating experience of conflicting affective states, represented in Journaly through rapid consecutive Momentary Emotions or distant Co-present Labels rather than multiple coordinates on a single entry.
_Avoid_: Mixed mood, dual score, split emotion, multi-point affect

**Rapid Multi-Entry**:
A low-friction interaction pattern enabling users to record consecutive discrete Momentary Emotions back-to-back without navigation penalties, preserving independent context factor attribution for complex emotional states.
_Avoid_: Batch check-in, multi-log, bulk entry

### Recording & Provenance

**Occurrence Time**:
When an affective state was felt or a reflection took place. Editable by the user, and the time all analysis reads.
_Avoid_: Timestamp, date, created at, entry time

**Record Time**:
When a record was committed to the device. Set once and never editable, so that editing Occurrence Time destroys no fact.
_Avoid_: Timestamp, saved at, modified at

**Recall Gap**:
The interval between Record Time and Occurrence Time, retained as a measure of recall bias rather than treated as an error.
_Avoid_: Delay, lateness, backdating, drift

**Approach Coordinate**:
The point a user aimed at while searching for an Emotion Descriptor, retained as a record of the search and never read by the attribution engines.
_Avoid_: Tap position, raw coordinate, input value, selection

**System-Attached Factor**:
A Context Factor applied automatically rather than chosen by the user, excluded from statistical power counts because it carries no independent evidence.
_Avoid_: Auto tag, implicit factor, inferred factor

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
A context-aware reflection question suggested in the editor based on the user's immediate or linked affective state.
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
