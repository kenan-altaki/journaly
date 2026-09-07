"""Decoupled Multi-Stream Timeline Aggregator per ADR-0011 and ADR-0024."""

from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel

from app.domain.affect_grid import get_zone_info
from app.domain.models import DailyMood, JournalEntry, MomentaryEmotion, SleepAnchor


class TimelineItem(BaseModel):
    id: str
    stream_type: (
        str  # "momentary_emotion" | "daily_mood" | "sleep_anchor" | "journal_entry"
    )
    timestamp: str  # ISO 8601
    date_group: str  # "Today", "Yesterday", "Wednesday, Sep 2, 2026"
    date_key: str  # "2026-09-07"
    display_title: str
    display_subtitle: str
    quadrant_color: str | None = None
    quadrant_name: str | None = None
    tags: list[str] = []
    can_reflect: bool = False
    linked_journal: dict[str, Any] | None = None  # Compound card reflection
    raw_data: dict[str, Any]


def format_date_group(dt: datetime, now_dt: datetime | None = None) -> tuple[str, str]:
    """Returns (human_label, sortable_date_key) for timeline date spine."""
    if now_dt is None:
        now_dt = datetime.now(timezone.utc)
    entry_date = dt.date()
    today_date = now_dt.date()
    delta_days = (today_date - entry_date).days
    date_key = entry_date.isoformat()

    if delta_days == 0:
        return "Today", date_key
    if delta_days == 1:
        return "Yesterday", date_key
    return entry_date.strftime("%A, %b %-d, %Y"), date_key


def build_unified_timeline(
    emotions: list[MomentaryEmotion],
    daily_moods: list[DailyMood],
    sleep_anchors: list[SleepAnchor],
    journal_entries: list[JournalEntry],
    stream_filter: str | None = None,
) -> list[TimelineItem]:
    """Combines all four streams into a unified reverse-chronological timeline with compound cards."""
    items: list[TimelineItem] = []
    now_dt = datetime.now(timezone.utc)

    # Index journal entries by (linked_affect_type, linked_affect_id) for quick resolution
    linked_journal_map: dict[tuple[str, str], JournalEntry] = {}
    for j in journal_entries:
        if j.linked_affect_type and j.linked_affect_id:
            linked_journal_map[(j.linked_affect_type, j.linked_affect_id)] = j

    # 1. Momentary Emotions
    for e in emotions:
        z_info = get_zone_info(e.valence, e.energy)
        descriptors_str = (
            ", ".join(e.emotion_descriptors) if e.emotion_descriptors else "Check-in"
        )
        subtitle = f"Valence: {e.valence:+.1f} · Energy: {e.energy:+.1f}"

        # Resolve linked reflection (either embedded in e or found in map)
        linked_j = e.linked_journal_entry or linked_journal_map.get(
            ("momentary_emotion", e.id)
        )
        linked_journal_dict = linked_j.model_dump() if linked_j else None

        date_group, date_key = format_date_group(e.created_at, now_dt)

        items.append(
            TimelineItem(
                id=e.id,
                stream_type="momentary_emotion",
                timestamp=e.created_at.isoformat(),
                date_group=date_group,
                date_key=date_key,
                display_title=f"Momentary Emotion · {descriptors_str}",
                display_subtitle=subtitle,
                quadrant_color=z_info["color"],
                quadrant_name=z_info["name"],
                tags=e.context_factors,
                can_reflect=(linked_j is None),
                linked_journal=linked_journal_dict,
                raw_data=e.model_dump(),
            )
        )

    # 2. Daily Moods
    for m in daily_moods:
        z_info = get_zone_info(m.valence, m.energy)
        retro_tag = " [Retrospective Log]" if m.is_retrospective else ""
        subtitle = f"Day Rating: {m.valence:+.1f} Valence / {m.energy:+.1f} Energy"

        linked_j = m.linked_journal_entry or linked_journal_map.get(
            ("daily_mood", m.id)
        )
        linked_journal_dict = linked_j.model_dump() if linked_j else None

        date_group, date_key = format_date_group(m.created_at, now_dt)

        items.append(
            TimelineItem(
                id=m.id,
                stream_type="daily_mood",
                timestamp=m.created_at.isoformat(),
                date_group=date_group,
                date_key=date_key,
                display_title=f"Daily Mood · {m.date}{retro_tag}",
                display_subtitle=subtitle,
                quadrant_color=z_info["color"],
                quadrant_name=z_info["name"],
                tags=m.context_factors
                + (["Retrospective (Recall Bias Flag)"] if m.is_retrospective else []),
                can_reflect=(linked_j is None),
                linked_journal=linked_journal_dict,
                raw_data=m.model_dump(),
            )
        )

    # 3. Sleep Anchors
    for s in sleep_anchors:
        stars = "★" * s.sleep_quality + "☆" * (5 - s.sleep_quality)
        dream_desc = " · Dream recalled" if s.dream_recalled else ""
        if s.dream_entry:
            dream_desc += f" ({s.dream_entry.affective_tone})"
        subtitle = (
            f"Quality: {stars} (Baseline Mod: {s.baseline_modifier:+.2f}){dream_desc}"
        )
        if s.dream_entry and s.dream_entry.narrative:
            subtitle += f' | Dream: "{s.dream_entry.narrative}"'

        linked_j = s.linked_journal_entry or linked_journal_map.get(
            ("sleep_anchor", s.id)
        )
        linked_journal_dict = linked_j.model_dump() if linked_j else None

        date_group, date_key = format_date_group(s.created_at, now_dt)

        items.append(
            TimelineItem(
                id=s.id,
                stream_type="sleep_anchor",
                timestamp=s.created_at.isoformat(),
                date_group=date_group,
                date_key=date_key,
                display_title=f"Sleep Anchor · {s.date}",
                display_subtitle=subtitle,
                quadrant_color="#6366F1",  # Indigo for sleep
                quadrant_name="Morning Baseline Anchor",
                tags=["Sleep", "Morning Anchor"]
                + ([f"Dream: {s.dream_entry.affective_tone}"] if s.dream_entry else []),
                can_reflect=(linked_j is None),
                linked_journal=linked_journal_dict,
                raw_data=s.model_dump(),
            )
        )

    # 4. Standalone Journal Entries (unlinked only, because linked are folded into compound cards above)
    for j in journal_entries:
        if j.linked_affect_id and j.linked_affect_type:
            continue  # Already represented in compound card

        preview = j.content[:160] + "..." if len(j.content) > 160 else j.content
        template_str = f" · Template: {j.template_name}" if j.template_name else ""
        date_group, date_key = format_date_group(j.created_at, now_dt)

        items.append(
            TimelineItem(
                id=j.id,
                stream_type="journal_entry",
                timestamp=j.created_at.isoformat(),
                date_group=date_group,
                date_key=date_key,
                display_title=f"Journal: {j.title}",
                display_subtitle=f"{preview}{template_str}",
                quadrant_color="#0EA5E9",  # Sky blue
                quadrant_name="Reflective Journaling",
                tags=j.context_factors,
                can_reflect=False,
                linked_journal={"title": j.title, "content": j.content, "id": j.id},
                raw_data=j.model_dump(),
            )
        )

    # Sort descending by timestamp
    items.sort(key=lambda item: item.timestamp, reverse=True)

    # Filter if requested
    if stream_filter and stream_filter != "all":
        if stream_filter == "journal":
            # Surfaces all journal reflections: standalone journal entries OR check-ins that contain linked reflections
            items = [
                i
                for i in items
                if i.stream_type == "journal_entry" or i.linked_journal is not None
            ]
        else:
            items = [i for i in items if i.stream_type == stream_filter]

    return items
