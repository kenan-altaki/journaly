"""Decoupled Multi-Stream Timeline Aggregator per ADR-0011."""

from typing import Any

from pydantic import BaseModel

from app.domain.affect_grid import get_quadrant_info
from app.domain.models import DailyMood, JournalEntry, MomentaryEmotion, SleepAnchor


class TimelineItem(BaseModel):
    id: str
    stream_type: (
        str  # "momentary_emotion" | "daily_mood" | "sleep_anchor" | "journal_entry"
    )
    timestamp: str  # ISO 8601
    display_title: str
    display_subtitle: str
    quadrant_color: str | None = None
    quadrant_name: str | None = None
    tags: list[str] = []
    can_reflect: bool = False
    raw_data: dict[str, Any]


def build_unified_timeline(
    emotions: list[MomentaryEmotion],
    daily_moods: list[DailyMood],
    sleep_anchors: list[SleepAnchor],
    journal_entries: list[JournalEntry],
) -> list[TimelineItem]:
    """Combines all four decoupled streams into a unified reverse-chronological timeline."""
    items: list[TimelineItem] = []

    # 1. Momentary Emotions
    for e in emotions:
        q_info = get_quadrant_info(e.valence, e.energy)
        descriptors_str = (
            ", ".join(e.emotion_descriptors) if e.emotion_descriptors else "Check-in"
        )
        subtitle = f"Valence: {e.valence:+.1f} · Energy: {e.energy:+.1f}"
        if e.note:
            subtitle += f' — "{e.note}"'

        items.append(
            TimelineItem(
                id=e.id,
                stream_type="momentary_emotion",
                timestamp=e.created_at.isoformat(),
                display_title=f"Momentary Emotion: {descriptors_str}",
                display_subtitle=subtitle,
                quadrant_color=q_info["color"],
                quadrant_name=q_info["name"],
                tags=e.context_factors,
                can_reflect=True,
                raw_data=e.model_dump(),
            )
        )

    # 2. Daily Moods
    for m in daily_moods:
        q_info = get_quadrant_info(m.valence, m.energy)
        retro_tag = " [Retrospective Log]" if m.is_retrospective else ""
        subtitle = f"Day Rating: {m.valence:+.1f} Valence / {m.energy:+.1f} Energy"
        if m.reflection_note:
            subtitle += f' — "{m.reflection_note}"'

        items.append(
            TimelineItem(
                id=m.id,
                stream_type="daily_mood",
                timestamp=m.created_at.isoformat(),
                display_title=f"Daily Mood · {m.date}{retro_tag}",
                display_subtitle=subtitle,
                quadrant_color=q_info["color"],
                quadrant_name=q_info["name"],
                tags=m.context_factors
                + (["Retrospective (Recall Bias Flag)"] if m.is_retrospective else []),
                can_reflect=False,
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
        if s.notes:
            subtitle += f' — "{s.notes}"'
        if s.dream_entry and s.dream_entry.narrative:
            subtitle += f' | Dream: "{s.dream_entry.narrative}"'

        items.append(
            TimelineItem(
                id=s.id,
                stream_type="sleep_anchor",
                timestamp=s.created_at.isoformat(),
                display_title=f"Sleep Anchor · {s.date}",
                display_subtitle=subtitle,
                quadrant_color="#6366F1",  # Indigo for sleep
                quadrant_name="Morning Baseline Anchor",
                tags=["Sleep", "Morning Anchor"]
                + ([f"Dream: {s.dream_entry.affective_tone}"] if s.dream_entry else []),
                can_reflect=True,
                raw_data=s.model_dump(),
            )
        )

    # 4. Journal Entries
    for j in journal_entries:
        linked_str = ""
        if j.linked_affect_id:
            linked_str = (
                f" [Linked to {j.linked_affect_type.replace('_', ' ').title()}]"
            )

        preview = j.content[:160] + "..." if len(j.content) > 160 else j.content
        template_str = f" · Template: {j.template_name}" if j.template_name else ""

        items.append(
            TimelineItem(
                id=j.id,
                stream_type="journal_entry",
                timestamp=j.created_at.isoformat(),
                display_title=f"Journal: {j.title}{linked_str}",
                display_subtitle=f"{preview}{template_str}",
                quadrant_color="#0EA5E9",  # Sky blue
                quadrant_name="Reflective Journaling",
                tags=j.context_factors
                + (
                    [f"Reflect Action: {j.linked_affect_type}"]
                    if j.linked_affect_type
                    else []
                ),
                can_reflect=False,
                raw_data=j.model_dump(),
            )
        )

    # Sort descending by timestamp
    items.sort(key=lambda item: item.timestamp, reverse=True)
    return items
