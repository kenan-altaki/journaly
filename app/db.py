"""SQLite database connection and schema setup for Journaly Alpha."""

import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

DEFAULT_DB_PATH = (
    os.getenv("DATABASE_PATH") or os.getenv("DATA_DIR", "./data") + "/journaly.db"
)


def get_db_path() -> str:
    path = os.getenv("DATABASE_PATH")
    if not path:
        data_dir = os.getenv("DATA_DIR", "./data")
        path = os.path.join(data_dir, "journaly.db")
    return path


def init_db(db_path: str | None = None) -> None:
    """Initializes SQLite schema and WAL mode."""
    target_path = db_path or get_db_path()
    Path(target_path).parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(target_path)
    try:
        cursor = conn.cursor()
        # Enable WAL mode for high concurrency
        cursor.execute("PRAGMA journal_mode = WAL;")
        cursor.execute("PRAGMA foreign_keys = ON;")

        # 1. Momentary Emotions (ADR-0011, ADR-0018)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS momentary_emotions (
            id TEXT PRIMARY KEY,
            created_at TEXT NOT NULL,
            valence REAL NOT NULL,
            energy REAL NOT NULL,
            emotion_descriptors TEXT NOT NULL DEFAULT '[]',
            context_factors TEXT NOT NULL DEFAULT '[]',
            note TEXT,
            grid_variant TEXT NOT NULL DEFAULT '5x5'
        );
        """)
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_emotions_created ON momentary_emotions(created_at);"
        )

        # 2. Daily Moods (ADR-0011, ADR-0014)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS daily_moods (
            id TEXT PRIMARY KEY,
            date TEXT NOT NULL,
            created_at TEXT NOT NULL,
            valence REAL NOT NULL,
            energy REAL NOT NULL,
            is_retrospective INTEGER NOT NULL DEFAULT 0,
            reflection_note TEXT,
            context_factors TEXT NOT NULL DEFAULT '[]',
            grid_variant TEXT NOT NULL DEFAULT '5x5'
        );
        """)
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_moods_date ON daily_moods(date);"
        )

        # 3. Sleep Anchors (ADR-0007, ADR-0011)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS sleep_anchors (
            id TEXT PRIMARY KEY,
            date TEXT NOT NULL,
            created_at TEXT NOT NULL,
            sleep_quality INTEGER NOT NULL,
            dream_recalled INTEGER NOT NULL DEFAULT 0,
            dream_entry TEXT,
            baseline_modifier REAL NOT NULL DEFAULT 0.0,
            notes TEXT
        );
        """)
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_sleep_date ON sleep_anchors(date);"
        )

        # 4. Journal Entries (ADR-0011)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS journal_entries (
            id TEXT PRIMARY KEY,
            created_at TEXT NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            template_name TEXT,
            linked_affect_id TEXT,
            linked_affect_type TEXT,
            context_factors TEXT NOT NULL DEFAULT '[]'
        );
        """)
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_journal_created ON journal_entries(created_at);"
        )

        conn.commit()
    finally:
        conn.close()

    # Automatically check and migrate on startup (ADR-0024, ADR-0025, grid_variant column)
    try:
        from app.storage.migration import (
            migrate_add_grid_variant_column,
            migrate_legacy_context_factors,
            migrate_legacy_notes_to_journal_entries,
        )

        migrate_legacy_notes_to_journal_entries(target_path)
        migrate_legacy_context_factors(target_path)
        migrate_add_grid_variant_column(target_path)
    except Exception as e:
        print(f"[DB] Migration notice: {e}")


@contextmanager
def get_connection(db_path: str | None = None):
    """Context manager for SQLite connection with Row factory."""
    target_path = db_path or get_db_path()
    conn = sqlite3.connect(target_path)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()
