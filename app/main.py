"""FastAPI application for Journaly Alpha Dogfooding Prototype."""

import os
from datetime import date, datetime, timezone

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.db import get_db_path, init_db
from app.domain.affect_grid import (
    CELL_DESCRIPTORS_5x5,
    CELL_DESCRIPTORS_7x5,
    CELL_DESCRIPTORS_7x7,
    CONTEXT_FACTOR_CATEGORIES,
    GRID_STEPS_7,
    STANDARD_CONTEXT_FACTORS,
    ZONE_DESCRIPTORS,
    ZONE_METADATA,
    classify_zone,
    get_zone_info,
    validate_grid_coordinate,
    validate_grid_coordinate_for_variant,
)
from app.domain.analytics import (
    EngineDiagnosticSummary,
    TriggerMatrixItem,
    build_engine_diagnostic_summary,
    compute_baseline_affect,
    compute_trigger_matrix,
)
from app.domain.models import (
    DailyMood,
    DailyMoodCreate,
    JournalEntry,
    JournalEntryCreate,
    MomentaryEmotion,
    MomentaryEmotionCreate,
    SleepAnchor,
    SleepAnchorCreate,
)
from app.domain.safety import SafetyCardPayload, evaluate_safety_card
from app.domain.timeline import TimelineItem, build_unified_timeline
from app.storage.repository import JournalyRepository

app = FastAPI(
    title="Journaly Alpha Prototype API",
    description="Offline-first personal journaling & mood-tracking engine for 30-day solitary alpha dogfooding.",
    version="0.2.0",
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
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/api/affect-grid/zones")
def get_grid_zones():
    """Returns the 13 Affect Grid zones and localized descriptor scaffolding."""
    return {
        "zones": ZONE_METADATA,
        "descriptors": ZONE_DESCRIPTORS,
        "context_factors": STANDARD_CONTEXT_FACTORS,
        "context_factor_categories": CONTEXT_FACTOR_CATEGORIES,
    }


@app.get("/api/timeline", response_model=list[TimelineItem])
def get_timeline(stream_type: str | None = None):
    """Retrieves the unified decoupled multi-stream timeline with compound cards (ADR-0024)."""
    emotions = repo.get_momentary_emotions()
    moods = repo.get_daily_moods()
    anchors = repo.get_sleep_anchors()
    journals = repo.get_journal_entries()

    items = build_unified_timeline(emotions, moods, anchors, journals, stream_filter=stream_type)
    return items


@app.post("/api/emotions", response_model=dict)
def create_momentary_emotion(payload: MomentaryEmotionCreate):
    """Logs an acute Momentary Emotion on the Affect Grid with optional linked reflection.

    Accepts coordinates from 5x5, 7x5, or 7x7 grid variants; validates against the
    variant's discrete step set and stores the variant alongside the coordinate.
    """
    try:
        v, e = validate_grid_coordinate_for_variant(
            payload.valence, payload.energy, payload.grid_variant
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    created_at = payload.created_at or datetime.now(timezone.utc)

    # Prepare linked reflection if provided
    linked_reflection = None
    if payload.reflection_content and payload.reflection_content.strip():
        descriptors_str = ", ".join(payload.emotion_descriptors)
        title = payload.reflection_title or (
            f"Reflection · {descriptors_str}" if descriptors_str else "Reflection · Momentary Emotion"
        )
        linked_reflection = JournalEntry(
            created_at=created_at,
            title=title,
            content=payload.reflection_content.strip(),
            template_name="Check-in Reflection",
            context_factors=payload.context_factors,
        )

    emotion = MomentaryEmotion(
        created_at=created_at,
        valence=v,
        energy=e,
        grid_variant=payload.grid_variant,
        emotion_descriptors=payload.emotion_descriptors,
        context_factors=payload.context_factors,
        note=payload.note,
    )
    saved = repo.insert_momentary_emotion(emotion, linked_reflection=linked_reflection)

    # Passive distress safety check (ADR-0013)
    recent = repo.get_momentary_emotions(limit=5)
    safety_card = evaluate_safety_card(recent)

    return {
        "record": saved.model_dump(),
        "quadrant_info": saved.zone_info,
        "zone_info": saved.zone_info,
        "safety_card": safety_card.model_dump(),
    }


@app.post("/api/daily-moods", response_model=DailyMood)
def create_daily_mood(payload: DailyMoodCreate):
    """Logs an aggregate Daily Mood with retrospective recall bias detection and optional linked reflection.

    Accepts coordinates from 5x5, 7x5, or 7x7 grid variants; validates against the
    variant's discrete step set and stores the variant alongside the coordinate.
    """
    try:
        v, e = validate_grid_coordinate_for_variant(
            payload.valence, payload.energy, payload.grid_variant
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    created_at = payload.created_at or datetime.now(timezone.utc)
    today_str = created_at.strftime("%Y-%m-%d")
    target_date = payload.date or today_str

    # Evaluate retrospective bias flag (ADR-0014)
    is_retro = payload.is_retrospective
    if is_retro is None:
        target_dt = date.fromisoformat(target_date)
        current_dt = created_at.date()
        is_retro = target_dt < current_dt

    linked_reflection = None
    if payload.reflection_content and payload.reflection_content.strip():
        title = payload.reflection_title or f"Daily Reflection · {target_date}"
        linked_reflection = JournalEntry(
            created_at=created_at,
            title=title,
            content=payload.reflection_content.strip(),
            template_name="Daily Reflection",
            context_factors=payload.context_factors,
        )

    mood = DailyMood(
        date=target_date,
        created_at=created_at,
        valence=v,
        energy=e,
        grid_variant=payload.grid_variant,
        is_retrospective=is_retro,
        reflection_note=payload.reflection_note,
        context_factors=payload.context_factors,
    )
    return repo.insert_daily_mood(mood, linked_reflection=linked_reflection)


@app.post("/api/sleep-anchors", response_model=SleepAnchor)
def create_sleep_anchor(payload: SleepAnchorCreate):
    """Logs morning Sleep Anchor and normalizes the baseline modifier B_0 with optional linked reflection."""
    created_at = payload.created_at or datetime.now(timezone.utc)
    target_date = payload.date or created_at.strftime("%Y-%m-%d")

    # Baseline modifier: quality 1 (-0.50), 2 (-0.25), 3 (0.00), 4 (+0.25), 5 (+0.50)
    baseline_mod = round((payload.sleep_quality - 3) * 0.25, 2)

    linked_reflection = None
    if payload.reflection_content and payload.reflection_content.strip():
        title = payload.reflection_title or f"Sleep Reflection · {target_date}"
        linked_reflection = JournalEntry(
            created_at=created_at,
            title=title,
            content=payload.reflection_content.strip(),
            template_name="Sleep Reflection",
            context_factors=["Sleep", "Morning Anchor"],
        )

    anchor = SleepAnchor(
        date=target_date,
        created_at=created_at,
        sleep_quality=payload.sleep_quality,
        dream_recalled=payload.dream_recalled or (payload.dream_entry is not None),
        dream_entry=payload.dream_entry,
        baseline_modifier=baseline_mod,
        notes=payload.notes,
    )
    return repo.insert_sleep_anchor(anchor, linked_reflection=linked_reflection)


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
        context_factors=payload.context_factors,
    )
    return repo.insert_journal_entry(entry)


@app.delete("/api/timeline/{stream_type}/{item_id}")
def delete_timeline_item(stream_type: str, item_id: str):
    """Deletes an item from the specified stream while preserving linked journal orphans (ADR-0017, ADR-0024)."""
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


@app.get("/api/analytics/trigger-matrix", response_model=list[TriggerMatrixItem])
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
def index_view(request: Request, stream_filter: str | None = None):
    """Serves the interactive alpha dogfooding interface."""
    emotions = repo.get_momentary_emotions(limit=50)
    moods = repo.get_daily_moods(limit=50)
    anchors = repo.get_sleep_anchors(limit=50)
    journals = repo.get_journal_entries(limit=50)

    timeline_items = build_unified_timeline(emotions, moods, anchors, journals, stream_filter=stream_filter)
    diagnostics = build_engine_diagnostic_summary(emotions, moods, anchors, journals)
    safety_card = evaluate_safety_card(emotions[:5])

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "timeline": timeline_items,
            "diagnostics": diagnostics,
            "safety_card": safety_card,
            "db_path": get_db_path(),
            "zones": ZONE_METADATA,
            "zone_descriptors": ZONE_DESCRIPTORS,
            "context_factors": STANDARD_CONTEXT_FACTORS,
            "context_factor_categories": CONTEXT_FACTOR_CATEGORIES,
            "active_stream": stream_filter or "all",
            # Grid variant descriptor palettes for multi-variant check-in UI
            "cell_descriptors_5x5": CELL_DESCRIPTORS_5x5,
            "cell_descriptors_7x5": CELL_DESCRIPTORS_7x5,
            "cell_descriptors_7x7": CELL_DESCRIPTORS_7x7,
            "grid_steps_7": list(GRID_STEPS_7),
        },
    )


# ============================================================================
# PROTOTYPE 2 — Grid Granularity Variants (throwaway, branch only)
# ============================================================================


@app.get("/prototype/grid-variants", response_class=HTMLResponse)
def prototype_grid_variants(request: Request, variant: str = "5x5"):
    """PROTOTYPE 2: Multi-variant Affect Grid UI (5x5 vs 7x5 vs 7x7).

    Serves a floating-switcher UI for evaluating three grid resolutions with
    per-cell Emotion Descriptor palettes. Not for production.
    Branch: prototype/ui-granularity-variants
    """
    return templates.TemplateResponse(
        request=request,
        name="grid_variants.html",
        context={
            "context_factors": STANDARD_CONTEXT_FACTORS,
            "cell_descriptors_5x5": CELL_DESCRIPTORS_5x5,
            "cell_descriptors_7x5": CELL_DESCRIPTORS_7x5,
            "cell_descriptors_7x7": CELL_DESCRIPTORS_7x7,
        },
    )
