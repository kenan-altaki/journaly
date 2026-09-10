"""Safe SQLite migration to convert legacy check-in notes to first-class JournalEntry records (ADR-0024)."""

import json
import os
import shutil
import sqlite3
import uuid
from datetime import datetime


def migrate_legacy_notes_to_journal_entries(db_path: str) -> dict[str, int]:
    """Inspects database for legacy text notes in check-in models and converts them to JournalEntries."""
    if not os.path.exists(db_path):
        return {"emotions": 0, "sleep": 0, "moods": 0, "total": 0}

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # Check if tables exist
    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name IN ('momentary_emotions', 'sleep_anchors', 'daily_moods', 'journal_entries')"
    )
    tables = {r[0] for r in cursor.fetchall()}
    if not {"momentary_emotions", "sleep_anchors", "daily_moods", "journal_entries"}.issubset(tables):
        conn.close()
        return {"emotions": 0, "sleep": 0, "moods": 0, "total": 0}

    # 1. Fetch legacy notes from momentary_emotions
    cursor.execute("""
        SELECT id, created_at, emotion_descriptors, context_factors, note
        FROM momentary_emotions
        WHERE note IS NOT NULL AND TRIM(note) != ''
    """)
    emotions_to_migrate = cursor.fetchall()

    # 2. Fetch legacy notes from sleep_anchors
    cursor.execute("""
        SELECT id, date, created_at, notes
        FROM sleep_anchors
        WHERE notes IS NOT NULL AND TRIM(notes) != ''
    """)
    sleep_to_migrate = cursor.fetchall()

    # 3. Fetch legacy notes from daily_moods
    cursor.execute("""
        SELECT id, date, created_at, reflection_note, context_factors
        FROM daily_moods
        WHERE reflection_note IS NOT NULL AND TRIM(reflection_note) != ''
    """)
    moods_to_migrate = cursor.fetchall()

    total_candidates = len(emotions_to_migrate) + len(sleep_to_migrate) + len(moods_to_migrate)
    if total_candidates == 0:
        conn.close()
        return {"emotions": 0, "sleep": 0, "moods": 0, "total": 0}

    # Create safety backup before executing write transactions
    timestamp_str = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup_path = f"{db_path}.bak-{timestamp_str}"
    try:
        shutil.copy2(db_path, backup_path)
        print(f"[Migration] Created safety backup at: {backup_path}")
    except Exception as e:
        print(f"[Migration] Warning: Could not create backup: {e}")

    emotions_migrated = 0
    sleep_migrated = 0
    moods_migrated = 0

    # Migrate Emotions
    for r in emotions_to_migrate:
        note_text = r["note"].strip()
        cursor.execute(
            "SELECT id, content FROM journal_entries WHERE linked_affect_type = 'momentary_emotion' AND linked_affect_id = ?",
            (r["id"],),
        )
        existing = cursor.fetchone()
        if existing:
            # If an entry already exists and does not yet contain the acute note, merge it in
            if note_text not in existing["content"]:
                new_content = f"**Check-in Note:** {note_text}\n\n{existing['content']}"
                cursor.execute("UPDATE journal_entries SET content = ? WHERE id = ?", (new_content, existing["id"]))
            cursor.execute("UPDATE momentary_emotions SET note = NULL WHERE id = ?", (r["id"],))
            emotions_migrated += 1
            continue

        descriptors = []
        try:
            descriptors = json.loads(r["emotion_descriptors"]) if r["emotion_descriptors"] else []
        except Exception:
            descriptors = []

        context_factors = []
        try:
            context_factors = json.loads(r["context_factors"]) if r["context_factors"] else []
        except Exception:
            context_factors = []

        title = f"Reflection · {', '.join(descriptors)}" if descriptors else "Reflection · Momentary Emotion"
        entry_id = str(uuid.uuid4())
        cursor.execute(
            """
            INSERT INTO journal_entries (
                id, created_at, title, content, template_name, linked_affect_id, linked_affect_type, context_factors
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                entry_id,
                r["created_at"],
                title,
                note_text,
                "Check-in Reflection",
                r["id"],
                "momentary_emotion",
                json.dumps(context_factors),
            ),
        )
        cursor.execute("UPDATE momentary_emotions SET note = NULL WHERE id = ?", (r["id"],))
        emotions_migrated += 1

    # Migrate Sleep Anchors
    for r in sleep_to_migrate:
        note_text = r["notes"].strip()
        cursor.execute(
            "SELECT id, content FROM journal_entries WHERE linked_affect_type = 'sleep_anchor' AND linked_affect_id = ?",
            (r["id"],),
        )
        existing = cursor.fetchone()
        if existing:
            if note_text not in existing["content"]:
                new_content = f"**Sleep Note:** {note_text}\n\n{existing['content']}"
                cursor.execute("UPDATE journal_entries SET content = ? WHERE id = ?", (new_content, existing["id"]))
            cursor.execute("UPDATE sleep_anchors SET notes = NULL WHERE id = ?", (r["id"],))
            sleep_migrated += 1
            continue

        title = f"Sleep Reflection · {r['date']}"
        entry_id = str(uuid.uuid4())
        cursor.execute(
            """
            INSERT INTO journal_entries (
                id, created_at, title, content, template_name, linked_affect_id, linked_affect_type, context_factors
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                entry_id,
                r["created_at"],
                title,
                note_text,
                "Sleep Reflection",
                r["id"],
                "sleep_anchor",
                json.dumps(["Sleep", "Morning Anchor"]),
            ),
        )
        cursor.execute("UPDATE sleep_anchors SET notes = NULL WHERE id = ?", (r["id"],))
        sleep_migrated += 1

    # Migrate Daily Moods
    for r in moods_to_migrate:
        note_text = r["reflection_note"].strip()
        cursor.execute(
            "SELECT id, content FROM journal_entries WHERE linked_affect_type = 'daily_mood' AND linked_affect_id = ?",
            (r["id"],),
        )
        existing = cursor.fetchone()
        if existing:
            if note_text not in existing["content"]:
                new_content = f"**Daily Reflection Note:** {note_text}\n\n{existing['content']}"
                cursor.execute("UPDATE journal_entries SET content = ? WHERE id = ?", (new_content, existing["id"]))
            cursor.execute("UPDATE daily_moods SET reflection_note = NULL WHERE id = ?", (r["id"],))
            moods_migrated += 1
            continue

        context_factors = []
        try:
            context_factors = json.loads(r["context_factors"]) if r["context_factors"] else []
        except Exception:
            context_factors = []

        title = f"Daily Reflection · {r['date']}"
        entry_id = str(uuid.uuid4())
        cursor.execute(
            """
            INSERT INTO journal_entries (
                id, created_at, title, content, template_name, linked_affect_id, linked_affect_type, context_factors
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                entry_id,
                r["created_at"],
                title,
                note_text,
                "Daily Mood Reflection",
                r["id"],
                "daily_mood",
                json.dumps(context_factors),
            ),
        )
        cursor.execute("UPDATE daily_moods SET reflection_note = NULL WHERE id = ?", (r["id"],))
        moods_migrated += 1

    conn.commit()
    conn.close()

    total = emotions_migrated + sleep_migrated + moods_migrated
    print(
        f"[Migration] Successfully processed {total} legacy notes into JournalEntry records "
        f"(Emotions: {emotions_migrated}, Sleep: {sleep_migrated}, Mood: {moods_migrated})."
    )
    return {
        "emotions": emotions_migrated,
        "sleep": sleep_migrated,
        "moods": moods_migrated,
        "total": total,
    }


def migrate_legacy_context_factors(db_path: str) -> dict[str, int]:
    """Inspects database tables for legacy 'Intimacy' context factors and rewrites them to 'Partner' (ADR-0025)."""
    if not os.path.exists(db_path):
        return {"emotions": 0, "moods": 0, "journal": 0, "total": 0}

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # Check if tables exist
    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name IN ('momentary_emotions', 'daily_moods', 'journal_entries')"
    )
    tables = {r[0] for r in cursor.fetchall()}
    if not {"momentary_emotions", "daily_moods", "journal_entries"}.issubset(tables):
        conn.close()
        return {"emotions": 0, "moods": 0, "journal": 0, "total": 0}

    def find_candidates(table_name: str) -> list[tuple[str, str]]:
        cursor.execute(f"SELECT id, context_factors FROM {table_name} WHERE context_factors LIKE '%\"Intimacy\"%'")
        candidates = []
        for r in cursor.fetchall():
            try:
                factors = json.loads(r["context_factors"])
            except Exception:
                factors = []
            if "Intimacy" in factors:
                # Replace "Intimacy" with "Partner", deduplicating while preserving order
                updated = []
                for f in factors:
                    new_f = "Partner" if f == "Intimacy" else f
                    if new_f not in updated:
                        updated.append(new_f)
                candidates.append((r["id"], json.dumps(updated)))
        return candidates

    emotions_to_update = find_candidates("momentary_emotions")
    moods_to_update = find_candidates("daily_moods")
    journal_to_update = find_candidates("journal_entries")

    total_candidates = len(emotions_to_update) + len(moods_to_update) + len(journal_to_update)
    if total_candidates == 0:
        conn.close()
        return {"emotions": 0, "moods": 0, "journal": 0, "total": 0}

    # Create safety backup before write transactions
    timestamp_str = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup_path = f"{db_path}.bak-{timestamp_str}"
    try:
        shutil.copy2(db_path, backup_path)
        print(f"[Migration] Created safety backup at: {backup_path}")
    except Exception as e:
        print(f"[Migration] Warning: Could not create backup: {e}")

    for row_id, new_json in emotions_to_update:
        cursor.execute("UPDATE momentary_emotions SET context_factors = ? WHERE id = ?", (new_json, row_id))

    for row_id, new_json in moods_to_update:
        cursor.execute("UPDATE daily_moods SET context_factors = ? WHERE id = ?", (new_json, row_id))

    for row_id, new_json in journal_to_update:
        cursor.execute("UPDATE journal_entries SET context_factors = ? WHERE id = ?", (new_json, row_id))

    conn.commit()
    conn.close()

    print(
        f"[Migration] Successfully migrated {total_candidates} legacy 'Intimacy' records to 'Partner' "
        f"(Emotions: {len(emotions_to_update)}, Moods: {len(moods_to_update)}, Journal: {len(journal_to_update)})."
    )

    return {
        "emotions": len(emotions_to_update),
        "moods": len(moods_to_update),
        "journal": len(journal_to_update),
        "total": total_candidates,
    }


def migrate_add_grid_variant_column(db_path: str) -> dict[str, bool]:
    """Adds grid_variant column to momentary_emotions and daily_moods (idempotent).

    Uses ALTER TABLE … ADD COLUMN which is a no-op if the column already exists
    in SQLite 3.37+ (IF NOT EXISTS clause). Falls back to checking PRAGMA table_info
    on older SQLite versions.
    """
    if not os.path.exists(db_path):
        return {"momentary_emotions": False, "daily_moods": False}

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    results: dict[str, bool] = {}

    for table in ("momentary_emotions", "daily_moods"):
        # Check if column already exists via PRAGMA (works on all SQLite versions)
        cursor.execute(f"PRAGMA table_info({table})")
        columns = {row["name"] for row in cursor.fetchall()}
        if "grid_variant" in columns:
            results[table] = False  # already migrated
            continue
        cursor.execute(
            f"ALTER TABLE {table} ADD COLUMN grid_variant TEXT NOT NULL DEFAULT '5x5'"
        )
        results[table] = True
        print(f"[Migration] Added grid_variant column to {table}.")

    conn.commit()
    conn.close()
    return results


if __name__ == "__main__":
    from app.db import get_db_path

    path = get_db_path()
    migrate_legacy_notes_to_journal_entries(path)
    migrate_legacy_context_factors(path)
