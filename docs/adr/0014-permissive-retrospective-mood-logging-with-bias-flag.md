# Permissive Retrospective Mood Logging with Recall Bias Flagging

To prevent punitive user lockouts while maintaining statistical integrity, Journaly allows users to log a missed Daily Mood until midday (12:00 PM) of the subsequent day. Any record created after midnight is persisted with an `is_retrospective = true` attribute, enabling analytical models to isolate or down-weight retrospective entries subject to psychological recall bias.
