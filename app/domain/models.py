"""Domain models strictly aligned with Journaly CONTEXT.md and ADRs."""

import uuid
from datetime import datetime, timezone

from pydantic import BaseModel, Field, field_validator

from app.domain.affect_grid import get_zone_info


class AffectGridCoordinate(BaseModel):
    valence: float = Field(
        ...,
        ge=-1.0,
        le=1.0,
        description="Pleasantness: -1.0 (Unpleasant) to +1.0 (Pleasant)",
    )
    energy: float = Field(
        ...,
        ge=-1.0,
        le=1.0,
        description="Activation: -1.0 (Lethargic) to +1.0 (Energized)",
    )
    # Note: coordinate snapping removed — validation is now variant-aware in the API layer.


class JournalEntry(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    title: str
    content: str
    template_name: str | None = None
    linked_affect_id: str | None = None
    linked_affect_type: str | None = None  # momentary_emotion | sleep_anchor | daily_mood
    context_factors: list[str] = Field(default_factory=list)


class JournalEntryCreate(BaseModel):
    title: str = "Journal Entry"
    content: str
    template_name: str | None = None
    linked_affect_id: str | None = None
    linked_affect_type: str | None = None  # momentary_emotion | sleep_anchor | daily_mood
    context_factors: list[str] = Field(default_factory=list)
    created_at: datetime | None = None


class MomentaryEmotionCreate(BaseModel):
    valence: float = Field(..., ge=-1.0, le=1.0)
    energy: float = Field(..., ge=-1.0, le=1.0)
    grid_variant: str = "5x5"  # which grid the coordinate came from
    emotion_descriptors: list[str] = Field(default_factory=list)
    context_factors: list[str] = Field(default_factory=list)
    note: str | None = None  # Deprecated in favor of reflection_content
    reflection_content: str | None = None  # ADR-0024
    reflection_title: str | None = None
    created_at: datetime | None = None


class MomentaryEmotion(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    valence: float
    energy: float
    grid_variant: str = "5x5"  # which grid the coordinate came from
    emotion_descriptors: list[str] = Field(default_factory=list)
    context_factors: list[str] = Field(default_factory=list)
    note: str | None = None
    linked_journal_entry: JournalEntry | None = None  # ADR-0024 Compound card

    @property
    def zone_info(self):
        return get_zone_info(self.valence, self.energy)

    @property
    def quadrant_info(self):
        return self.zone_info


class DailyMoodCreate(BaseModel):
    valence: float = Field(..., ge=-1.0, le=1.0)
    energy: float = Field(..., ge=-1.0, le=1.0)
    grid_variant: str = "5x5"  # which grid the coordinate came from
    date: str | None = None  # YYYY-MM-DD target date
    reflection_note: str | None = None  # Deprecated in favor of reflection_content
    reflection_content: str | None = None  # ADR-0024
    reflection_title: str | None = None
    context_factors: list[str] = Field(default_factory=list)
    is_retrospective: bool | None = None
    created_at: datetime | None = None


class DailyMood(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    date: str  # YYYY-MM-DD
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    valence: float
    energy: float
    grid_variant: str = "5x5"  # which grid the coordinate came from
    is_retrospective: bool = False  # ADR-0014
    reflection_note: str | None = None
    context_factors: list[str] = Field(default_factory=list)
    linked_journal_entry: JournalEntry | None = None  # ADR-0024 Compound card

    @property
    def zone_info(self):
        return get_zone_info(self.valence, self.energy)

    @property
    def quadrant_info(self):
        return self.zone_info


class DreamEntry(BaseModel):
    narrative: str
    affective_tone: str = Field(
        default="neutral"
    )  # pleasant, neutral, distressing, vivid, nightmare


class SleepAnchorCreate(BaseModel):
    date: str | None = None  # YYYY-MM-DD
    sleep_quality: int = Field(
        ..., ge=1, le=5, description="1 (Very Poor) to 5 (Excellent)"
    )
    dream_recalled: bool = False
    dream_entry: DreamEntry | None = None
    notes: str | None = None  # Deprecated in favor of reflection_content
    reflection_content: str | None = None  # ADR-0024
    reflection_title: str | None = None
    created_at: datetime | None = None


class SleepAnchor(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    date: str  # YYYY-MM-DD
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    sleep_quality: int = Field(..., ge=1, le=5)
    dream_recalled: bool = False
    dream_entry: DreamEntry | None = None
    baseline_modifier: float = 0.0  # B_0 offset based on sleep quality
    notes: str | None = None
    linked_journal_entry: JournalEntry | None = None  # ADR-0024 Compound card
