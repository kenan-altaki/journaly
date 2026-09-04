"""FastAPI application for Journaly Alpha Dogfooding Prototype."""

import os
from datetime import datetime, timezone, date, timedelta
from typing import Optional, List

from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.db import init_db, get_db_path
from app.storage.repository import JournalyRepository
from app.domain.affect_grid import validate_grid_coordinate, classify_quadrant, get_quadrant_info
from app.domain.models import (
    MomentaryEmotion,
    MomentaryEmotionCreate,
    DailyMood,
    DailyMoodCreate,
    SleepAnchor,
    SleepAnchorCreate,
    JournalEntry,
    JournalEntryCreate
)
from app.domain.timeline import build_unified_timeline, TimelineItem
from app.domain.safety import evaluate_safety_card, SafetyCardPayload
from app.domain.analytics import (
    build_engine_diagnostic_summary,
    EngineDiagnosticSummary,
    compute_baseline_affect,
    compute_trigger_matrix,
    TriggerMatrixItem
)

app = FastAPI(
    title="Journaly Alpha Prototype API",
    description="Offline-first personal journaling & mood-tracking engine for 30-day solitary alpha dogfooding.",
    version="0.1.0"
)

# Template setup
templates_dir = os.path.join(os.path.dirname(__file__), "templates")
templates = Jinja2Templates(directory=templates_dir)

# Repository singleton dependency
repo = JournalyRepository()


@app.on_event("startup")
def startup_event():
    db_path = get_db_path()
    init_db(db_path)


# ============================================================================
# API Endpoints
# ============================================================================

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "database": get_db_path(),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/api/timeline", response_model=List[TimelineItem])
def get_timeline(stream_type: Optional[str] = None):
    """Retrieves the unified decoupled multi-stream timeline (ADR-0011)."""
    emotions = repo.get_momentary_emotions()
    moods = repo.get_daily_moods()
    anchors = repo.get_sleep_anchors()
    journals = repo.get_journal_entries()

    items = build_unified_timeline(emotions, moods, anchors, journals)
    if stream_type:
        items = [i for i in items if i.stream_type == stream_type]
    return items


@app.post("/api/emotions", response_model=dict)
def create_momentary_emotion(payload: MomentaryEmotionCreate):
    """Logs an acute Momentary Emotion on the discrete 5x5 Affect Grid."""
    v, e = validate_grid_coordinate(payload.valence, payload.energy)
    created_at = payload.created_at or datetime.now(timezone.utc)

    emotion = MomentaryEmotion(
        created_at=created_at,
        valence=v,
        energy=e,
        emotion_descriptors=payload.emotion_descriptors,
        context_factors=payload.context_factors,
        note=payload.note
    )
    saved = repo.insert_momentary_emotion(emotion)

    # Passive distress safety check (ADR-0013)
    recent = repo.get_momentary_emotions(limit=5)
    safety_card = evaluate_safety_card(recent)

    return {
        "record": saved.model_dump(),
        "quadrant_info": saved.quadrant_info,
        "safety_card": safety_card.model_dump()
    }


@app.post("/api/daily-moods", response_model=DailyMood)
def create_daily_mood(payload: DailyMoodCreate):
    """Logs an aggregate Daily Mood with retrospective recall bias detection (ADR-0014)."""
    v, e = validate_grid_coordinate(payload.valence, payload.energy)
    created_at = payload.created_at or datetime.now(timezone.utc)
    today_str = created_at.strftime("%Y-%m-%d")
    target_date = payload.date or today_str

    # Evaluate retrospective bias flag (ADR-0014)
    is_retro = payload.is_retrospective
    if is_retro is None:
        # If target date is before today, it's retrospective
        target_dt = date.fromisoformat(target_date)
        current_dt = created_at.date()
        is_retro = (target_dt < current_dt)

    mood = DailyMood(
        date=target_date,
        created_at=created_at,
        valence=v,
        energy=e,
        is_retrospective=is_retro,
        reflection_note=payload.reflection_note,
        context_factors=payload.context_factors
    )
    return repo.insert_daily_mood(mood)


@app.post("/api/sleep-anchors", response_model=SleepAnchor)
def create_sleep_anchor(payload: SleepAnchorCreate):
    """Logs morning Sleep Anchor and normalizes the baseline modifier B_0 (ADR-0007)."""
    created_at = payload.created_at or datetime.now(timezone.utc)
    target_date = payload.date or created_at.strftime("%Y-%m-%d")

    # Baseline modifier: quality 1 (-0.50), 2 (-0.25), 3 (0.00), 4 (+0.25), 5 (+0.50)
    baseline_mod = round((payload.sleep_quality - 3) * 0.25, 2)

    anchor = SleepAnchor(
        date=target_date,
        created_at=created_at,
        sleep_quality=payload.sleep_quality,
        dream_recalled=payload.dream_recalled or (payload.dream_entry is not None),
        dream_entry=payload.dream_entry,
        baseline_modifier=baseline_mod,
        notes=payload.notes
    )
    return repo.insert_sleep_anchor(anchor)


@app.post("/api/journal-entries", response_model=JournalEntry)
def create_journal_entry(payload: JournalEntryCreate):
    """Logs a reflective Journal Entry, supporting contextual Reflect Action linkage."""
    created_at = payload.created_at or datetime.now(timezone.utc)
    entry = JournalEntry(
        created_at=created_at,
        title=payload.title,
        content=payload.content,
        template_name=payload.template_name,
        linked_affect_id=payload.linked_affect_id,
        linked_affect_type=payload.linked_affect_type,
        context_factors=payload.context_factors
    )
    return repo.insert_journal_entry(entry)


@app.delete("/api/timeline/{stream_type}/{item_id}")
def delete_timeline_item(stream_type: str, item_id: str):
    """Deletes an item from the specified stream."""
    success = False
    if stream_type == "momentary_emotion":
        success = repo.delete_momentary_emotion(item_id)
    elif stream_type == "daily_mood":
        success = repo.delete_daily_mood(item_id)
    elif stream_type == "sleep_anchor":
        success = repo.delete_sleep_anchor(item_id)
    elif stream_type == "journal_entry":
        success = repo.delete_journal_entry(item_id)
    else:
        raise HTTPException(status_code=400, detail="Invalid stream type")

    if not success:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"deleted": True, "id": item_id, "stream_type": stream_type}


@app.get("/api/analytics/diagnostics", response_model=EngineDiagnosticSummary)
def get_engine_diagnostics():
    """Returns longitudinal analytics for the 30-day alpha protocol (ADR-0009, ADR-0023)."""
    emotions = repo.get_momentary_emotions()
    moods = repo.get_daily_moods()
    anchors = repo.get_sleep_anchors()
    journals = repo.get_journal_entries()
    return build_engine_diagnostic_summary(emotions, moods, anchors, journals)


@app.get("/api/analytics/trigger-matrix", response_model=List[TriggerMatrixItem])
def get_trigger_matrix():
    """Returns association-only Trigger Matrix with sample size N (ADR-0021)."""
    emotions = repo.get_momentary_emotions()
    baseline = compute_baseline_affect(emotions)
    return compute_trigger_matrix(emotions, baseline)


@app.get("/api/safety/check", response_model=SafetyCardPayload)
def check_safety_distress():
    """Evaluates whether current affective trajectory warrants distress safety card."""
    recent = repo.get_momentary_emotions(limit=5)
    return evaluate_safety_card(recent)


# ============================================================================
# Web UI Endpoint
# ============================================================================

@app.get("/", response_class=HTMLResponse)
def index_view(request: Request):
    """Serves the interactive alpha dogfooding interface."""
    emotions = repo.get_momentary_emotions(limit=50)
    moods = repo.get_daily_moods(limit=50)
    anchors = repo.get_sleep_anchors(limit=50)
    journals = repo.get_journal_entries(limit=50)

    timeline_items = build_unified_timeline(emotions, moods, anchors, journals)
    diagnostics = build_engine_diagnostic_summary(emotions, moods, anchors, journals)
    safety_card = evaluate_safety_card(emotions[:5])

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "timeline": timeline_items,
            "diagnostics": diagnostics,
            "safety_card": safety_card,
            "db_path": get_db_path()
        }
    )
