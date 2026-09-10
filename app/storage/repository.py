"""Persistent SQLite repository implementation for Journaly."""

import json
from datetime import datetime

from app.db import get_connection
from app.domain.models import (
    DailyMood,
    DreamEntry,
    JournalEntry,
    MomentaryEmotion,
    SleepAnchor,
)


class JournalyRepository:
    def __init__(self, db_path: str | None = None):
        self.db_path = db_path

    # ==========================================
    # Helper: Linked Journal Entries Map
    # ==========================================
    def get_linked_journal_entries_map(self, affect_type: str) -> dict[str, JournalEntry]:
        with get_connection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id, created_at, title, content, template_name, linked_affect_id, linked_affect_type, context_factors
                FROM journal_entries
                WHERE linked_affect_type = ? AND linked_affect_id IS NOT NULL
                ORDER BY created_at ASC
                """,
                (affect_type,),
            )
            rows = cursor.fetchall()

        mapping: dict[str, JournalEntry] = {}
        for r in rows:
            entry = JournalEntry(
                id=r["id"],
                created_at=datetime.fromisoformat(r["created_at"]),
                title=r["title"],
                content=r["content"],
                template_name=r["template_name"],
                linked_affect_id=r["linked_affect_id"],
                linked_affect_type=r["linked_affect_type"],
                context_factors=json.loads(r["context_factors"]),
            )
            mapping[r["linked_affect_id"]] = entry
        return mapping

    # ==========================================
    # 1. Momentary Emotions
    # ==========================================
    def insert_momentary_emotion(
        self, emotion: MomentaryEmotion, linked_reflection: JournalEntry | None = None
    ) -> MomentaryEmotion:
        with get_connection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO momentary_emotions (
                    id, created_at, valence, energy, emotion_descriptors, context_factors, note, grid_variant
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    emotion.id,
                    emotion.created_at.isoformat(),
                    emotion.valence,
                    emotion.energy,
                    json.dumps(emotion.emotion_descriptors),
                    json.dumps(emotion.context_factors),
                    emotion.note,
                    emotion.grid_variant,
                ),
            )
            if linked_reflection:
                linked_reflection.linked_affect_id = emotion.id
                linked_reflection.linked_affect_type = "momentary_emotion"
                cursor.execute(
                    """
                    INSERT INTO journal_entries (
                        id, created_at, title, content, template_name, linked_affect_id, linked_affect_type, context_factors
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        linked_reflection.id,
                        linked_reflection.created_at.isoformat(),
                        linked_reflection.title,
                        linked_reflection.content,
                        linked_reflection.template_name,
                        linked_reflection.linked_affect_id,
                        linked_reflection.linked_affect_type,
                        json.dumps(linked_reflection.context_factors),
                    ),
                )
                emotion.linked_journal_entry = linked_reflection

            conn.commit()
        return emotion

    def get_momentary_emotions(self, limit: int = 500) -> list[MomentaryEmotion]:
        linked_map = self.get_linked_journal_entries_map("momentary_emotion")
        with get_connection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id, created_at, valence, energy, emotion_descriptors, context_factors, note, grid_variant
                FROM momentary_emotions
                ORDER BY created_at DESC
                LIMIT ?
                """,
                (limit,),
            )
            rows = cursor.fetchall()

        results = []
        for r in rows:
            results.append(
                MomentaryEmotion(
                    id=r["id"],
                    created_at=datetime.fromisoformat(r["created_at"]),
                    valence=r["valence"],
                    energy=r["energy"],
                    grid_variant=r["grid_variant"] if r["grid_variant"] else "5x5",
                    emotion_descriptors=json.loads(r["emotion_descriptors"]),
                    context_factors=json.loads(r["context_factors"]),
                    note=r["note"],
                    linked_journal_entry=linked_map.get(r["id"]),
                )
            )
        return results

    def delete_momentary_emotion(self, item_id: str) -> bool:
        with get_connection(self.db_path) as conn:
            cursor = conn.cursor()
            # Orphan preservation (ADR-0017, ADR-0024): decouple linked reflection
            cursor.execute(
                """
                UPDATE journal_entries
                SET linked_affect_id = NULL, linked_affect_type = NULL
                WHERE linked_affect_type = 'momentary_emotion' AND linked_affect_id = ?
                """,
                (item_id,),
            )
            cursor.execute("DELETE FROM momentary_emotions WHERE id = ?", (item_id,))
            conn.commit()
            return cursor.rowcount > 0

    # ==========================================
    # 2. Daily Moods
    # ==========================================
    def insert_daily_mood(
        self, mood: DailyMood, linked_reflection: JournalEntry | None = None
    ) -> DailyMood:
        with get_connection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO daily_moods (
                    id, date, created_at, valence, energy, is_retrospective, reflection_note, context_factors, grid_variant
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    mood.id,
                    mood.date,
                    mood.created_at.isoformat(),
                    mood.valence,
                    mood.energy,
                    1 if mood.is_retrospective else 0,
                    mood.reflection_note,
                    json.dumps(mood.context_factors),
                    mood.grid_variant,
                ),
            )
            if linked_reflection:
                linked_reflection.linked_affect_id = mood.id
                linked_reflection.linked_affect_type = "daily_mood"
                cursor.execute(
                    """
                    INSERT INTO journal_entries (
                        id, created_at, title, content, template_name, linked_affect_id, linked_affect_type, context_factors
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        linked_reflection.id,
                        linked_reflection.created_at.isoformat(),
                        linked_reflection.title,
                        linked_reflection.content,
                        linked_reflection.template_name,
                        linked_reflection.linked_affect_id,
                        linked_reflection.linked_affect_type,
                        json.dumps(linked_reflection.context_factors),
                    ),
                )
                mood.linked_journal_entry = linked_reflection

            conn.commit()
        return mood

    def get_daily_moods(self, limit: int = 500) -> list[DailyMood]:
        linked_map = self.get_linked_journal_entries_map("daily_mood")
        with get_connection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id, date, created_at, valence, energy, is_retrospective, reflection_note, context_factors, grid_variant
                FROM daily_moods
                ORDER BY date DESC, created_at DESC
                LIMIT ?
                """,
                (limit,),
            )
            rows = cursor.fetchall()

        results = []
        for r in rows:
            results.append(
                DailyMood(
                    id=r["id"],
                    date=r["date"],
                    created_at=datetime.fromisoformat(r["created_at"]),
                    valence=r["valence"],
                    energy=r["energy"],
                    grid_variant=r["grid_variant"] if r["grid_variant"] else "5x5",
                    is_retrospective=bool(r["is_retrospective"]),
                    reflection_note=r["reflection_note"],
                    context_factors=json.loads(r["context_factors"]),
                    linked_journal_entry=linked_map.get(r["id"]),
                )
            )
        return results

    def delete_daily_mood(self, item_id: str) -> bool:
        with get_connection(self.db_path) as conn:
            cursor = conn.cursor()
            # Orphan preservation (ADR-0017, ADR-0024): decouple linked reflection
            cursor.execute(
                """
                UPDATE journal_entries
                SET linked_affect_id = NULL, linked_affect_type = NULL
                WHERE linked_affect_type = 'daily_mood' AND linked_affect_id = ?
                """,
                (item_id,),
            )
            cursor.execute("DELETE FROM daily_moods WHERE id = ?", (item_id,))
            conn.commit()
            return cursor.rowcount > 0

    # ==========================================
    # 3. Sleep Anchors
    # ==========================================
    def insert_sleep_anchor(
        self, anchor: SleepAnchor, linked_reflection: JournalEntry | None = None
    ) -> SleepAnchor:
        dream_json = (
            json.dumps(anchor.dream_entry.model_dump()) if anchor.dream_entry else None
        )
        with get_connection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO sleep_anchors (
                    id, date, created_at, sleep_quality, dream_recalled, dream_entry, baseline_modifier, notes
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    anchor.id,
                    anchor.date,
                    anchor.created_at.isoformat(),
                    anchor.sleep_quality,
                    1 if anchor.dream_recalled else 0,
                    dream_json,
                    anchor.baseline_modifier,
                    anchor.notes,
                ),
            )
            if linked_reflection:
                linked_reflection.linked_affect_id = anchor.id
                linked_reflection.linked_affect_type = "sleep_anchor"
                cursor.execute(
                    """
                    INSERT INTO journal_entries (
                        id, created_at, title, content, template_name, linked_affect_id, linked_affect_type, context_factors
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        linked_reflection.id,
                        linked_reflection.created_at.isoformat(),
                        linked_reflection.title,
                        linked_reflection.content,
                        linked_reflection.template_name,
                        linked_reflection.linked_affect_id,
                        linked_reflection.linked_affect_type,
                        json.dumps(linked_reflection.context_factors),
                    ),
                )
                anchor.linked_journal_entry = linked_reflection

            conn.commit()
        return anchor

    def get_sleep_anchors(self, limit: int = 500) -> list[SleepAnchor]:
        linked_map = self.get_linked_journal_entries_map("sleep_anchor")
        with get_connection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id, date, created_at, sleep_quality, dream_recalled, dream_entry, baseline_modifier, notes
                FROM sleep_anchors
                ORDER BY date DESC, created_at DESC
                LIMIT ?
                """,
                (limit,),
            )
            rows = cursor.fetchall()

        results = []
        for r in rows:
            dream = None
            if r["dream_entry"]:
                d_data = json.loads(r["dream_entry"])
                dream = DreamEntry(**d_data)

            results.append(
                SleepAnchor(
                    id=r["id"],
                    date=r["date"],
                    created_at=datetime.fromisoformat(r["created_at"]),
                    sleep_quality=r["sleep_quality"],
                    dream_recalled=bool(r["dream_recalled"]),
                    dream_entry=dream,
                    baseline_modifier=r["baseline_modifier"],
                    notes=r["notes"],
                    linked_journal_entry=linked_map.get(r["id"]),
                )
            )
        return results

    def delete_sleep_anchor(self, item_id: str) -> bool:
        with get_connection(self.db_path) as conn:
            cursor = conn.cursor()
            # Orphan preservation (ADR-0017, ADR-0024): decouple linked reflection
            cursor.execute(
                """
                UPDATE journal_entries
                SET linked_affect_id = NULL, linked_affect_type = NULL
                WHERE linked_affect_type = 'sleep_anchor' AND linked_affect_id = ?
                """,
                (item_id,),
            )
            cursor.execute("DELETE FROM sleep_anchors WHERE id = ?", (item_id,))
            conn.commit()
            return cursor.rowcount > 0

    # ==========================================
    # 4. Journal Entries
    # ==========================================
    def insert_journal_entry(self, entry: JournalEntry) -> JournalEntry:
        with get_connection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO journal_entries (
                    id, created_at, title, content, template_name, linked_affect_id, linked_affect_type, context_factors
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    entry.id,
                    entry.created_at.isoformat(),
                    entry.title,
                    entry.content,
                    entry.template_name,
                    entry.linked_affect_id,
                    entry.linked_affect_type,
                    json.dumps(entry.context_factors),
                ),
            )
            conn.commit()
        return entry

    def get_journal_entries(self, limit: int = 500) -> list[JournalEntry]:
        with get_connection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id, created_at, title, content, template_name, linked_affect_id, linked_affect_type, context_factors
                FROM journal_entries
                ORDER BY created_at DESC
                LIMIT ?
                """,
                (limit,),
            )
            rows = cursor.fetchall()

        results = []
        for r in rows:
            results.append(
                JournalEntry(
                    id=r["id"],
                    created_at=datetime.fromisoformat(r["created_at"]),
                    title=r["title"],
                    content=r["content"],
                    template_name=r["template_name"],
                    linked_affect_id=r["linked_affect_id"],
                    linked_affect_type=r["linked_affect_type"],
                    context_factors=json.loads(r["context_factors"]),
                )
            )
        return results

    def delete_journal_entry(self, item_id: str) -> bool:
        with get_connection(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM journal_entries WHERE id = ?", (item_id,))
            conn.commit()
            return cursor.rowcount > 0
