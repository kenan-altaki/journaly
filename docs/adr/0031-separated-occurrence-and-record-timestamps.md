---
status: accepted
relates to: ADR-0014
---

# Separated Occurrence and Record Timestamps

Alpha feedback asked for manual timestamping of entries and immediately identified the hazard: if editing a timestamp rewrites the only temporal fact held about a record, then the record can no longer be trusted. The hazard is real because a single `created_at` field was doing two different jobs. Journaly separates them across all four streams.

1. **`occurred_at`** — when the affect or reflection happened. User-editable. This is what the Timeline, the rolling baseline and lag-1 attribution read.
2. **`recorded_at`** — when the record was made. Set once by the system, never editable.

Editing occurrence time therefore destroys nothing, because record time is independent and preserved. The *gap* between the two becomes data rather than a loss: it is a recall-bias signal, generalising ADR-0014's retrospective flag from Daily Mood to every stream. A visible recall-gap indicator appears when the gap exceeds a threshold.

## Consequences

- **The existing `date` columns are folded in.** `daily_moods` and `sleep_anchors` already carried both a `date` and a `created_at`, giving two streams the ability to say "this is about yesterday" while `momentary_emotions` and `journal_entries` could not. That asymmetry is removed: `date` becomes a derived view of `occurred_at`, not a parallel truth.
- **Truthfulness is strengthened, not weakened.** The question the alpha raised — "do we lose truthfulness if I can edit a journal?" — is answered by making both facts durable. Accuracy is not lost; it becomes measurable.
