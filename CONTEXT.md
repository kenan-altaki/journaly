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

### Scheduling & Cadence

**Check-in Window**:
A user-configured daily timeframe for triggering local reminders for Momentary Emotions or Daily Moods.
_Avoid_: Alarm, alert, notification time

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
