import json
import sqlite3
from app.db import init_db
from app.storage.migration import migrate_legacy_context_factors


def test_migrate_legacy_context_factors(tmp_path):
    db_path = str(tmp_path / "test_migration.db")
    init_db(db_path)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Insert momentary emotions: one with Intimacy, one without
    cursor.execute(
        """
        INSERT INTO momentary_emotions (
            id, created_at, valence, energy, emotion_descriptors, context_factors, note
        ) VALUES
        ('emo-1', '2026-09-07T10:00:00', 0.5, 0.5, '["Joy"]', '["Work", "Intimacy"]', NULL),
        ('emo-2', '2026-09-07T11:00:00', -0.5, -0.5, '["Sad"]', '["Growth", "Sleep"]', NULL)
        """
    )

    # Insert daily mood with Intimacy
    cursor.execute(
        """
        INSERT INTO daily_moods (
            id, date, created_at, valence, energy, is_retrospective, reflection_note, context_factors
        ) VALUES
        ('mood-1', '2026-09-06', '2026-09-06T20:00:00', 0.0, 0.0, 0, NULL, '["Intimacy"]')
        """
    )

    # Insert journal entry with both Partner and Intimacy (tests deduplication)
    cursor.execute(
        """
        INSERT INTO journal_entries (
            id, created_at, title, content, template_name, linked_affect_id, linked_affect_type, context_factors
        ) VALUES
        ('entry-1', '2026-09-07T12:00:00', 'Title', 'Content', NULL, NULL, NULL, '["Partner", "Intimacy"]')
        """
    )
    conn.commit()
    conn.close()

    # Run migration
    stats = migrate_legacy_context_factors(db_path)
    assert stats["emotions"] == 1
    assert stats["moods"] == 1
    assert stats["journal"] == 1
    assert stats["total"] == 3

    # Check database contents
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT id, context_factors FROM momentary_emotions ORDER BY id")
    rows = cursor.fetchall()
    assert json.loads(rows[0]["context_factors"]) == ["Work", "Partner"]
    assert json.loads(rows[1]["context_factors"]) == ["Growth", "Sleep"]

    cursor.execute("SELECT context_factors FROM daily_moods WHERE id = 'mood-1'")
    assert json.loads(cursor.fetchone()["context_factors"]) == ["Partner"]

    cursor.execute("SELECT context_factors FROM journal_entries WHERE id = 'entry-1'")
    assert json.loads(cursor.fetchone()["context_factors"]) == ["Partner"]
    conn.close()

    # Test idempotency
    stats_repeat = migrate_legacy_context_factors(db_path)
    assert stats_repeat["total"] == 0
