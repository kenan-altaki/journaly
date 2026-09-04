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

### Emotional States

**Momentary Emotion**:
An acute, in-the-moment check-in capturing how the user feels right now, measured by valence and energy along with optional emotion descriptors and context factors.
_Avoid_: Mood swing, feeling, state, temporary mood

**Daily Mood**:
An aggregate, reflective evaluation of the user's overall affective disposition across an entire day.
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
A situational or environmental attribute linked to an emotional state or entry (e.g., Work, Sleep, Social).
_Avoid_: Category, activity tag, trigger

**Affect Coordinate**:
A two-dimensional point on a continuous plane representing valence and energy, with an origin corresponding to physiological equilibrium.
_Avoid_: Mood coordinate, feeling score

**Sleep Anchor**:
A foundational morning check-in capturing sleep quality and dream presence to establish the day's baseline affect.
_Avoid_: Sleep log, sleep rating

**Dream Entry**:
A qualitative record of a recalled dream captured during a Sleep Anchor, annotated with an affective tone.
_Avoid_: Dream log, nightmare note

### Scheduling & Cadence

**Check-in Window**:
A user-configured daily timeframe—customizable per day of the week—for triggering local reminders for Momentary Emotions or Daily Moods.
_Avoid_: Alarm, alert, notification time

### Analytics & Reflection

**Trigger Matrix**:
A rank-ordered attribution model mapping context factors to their net delta impact on valence and energy.
_Avoid_: Trigger list, cause-and-effect report

**Recovery Latency**:
The measured duration required for an affective state to return to baseline following an acute negative delta shift.
_Avoid_: Bounce-back time, healing speed

**Engine Diagnostic**:
An internal analytical view exposing sample size, variance, and correlation significance to validate statistical power during alpha testing.
_Avoid_: Debug stats, dev mode

### Security & Storage

**Vault**:
A password-protected, AES-256 encrypted zip archive containing exported local database records, markdown documents, and attachments for PC extraction and archiving.
_Avoid_: Backup file, export dump, zip container

**Full Restore**:
A complete rehydration of the local database and attachments from a Vault onto a fresh installation.
_Avoid_: Overwrite, wipe, hard reset

**Merge Restore**:
A non-destructive recovery operation that reconciles records from a Vault into an existing active local database without overwriting newer unbacked-up data.
_Avoid_: Sync, import, batch add

**Trash**:
A temporary holding state where deleted records are retained for 30 days before permanent erasure.
_Avoid_: Recycle bin, bin, deleted items
