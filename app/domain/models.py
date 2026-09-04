"""Domain models strictly aligned with Journaly CONTEXT.md and ADRs."""

from datetime import datetime, date, timezone
from typing import List, Optional
import uuid
from pydantic import BaseModel, Field, field_validator

from app.domain.affect_grid import validate_grid_coordinate, get_quadrant_info


class AffectGridCoordinate(BaseModel):
    valence: float = Field(..., ge=-1.0, le=1.0, description="Pleasantness: -1.0 (Unpleasant) to +1.0 (Pleasant)")
    energy: float = Field(..., ge=-1.0, le=1.0, description="Activation: -1.0 (Lethargic) to +1.0 (Energized)")

    @field_validator("valence", "energy")
    @classmethod
    def snap_coordinate(cls, v: float) -> float:
        from app.domain.affect_grid import snap_to_grid
        return snap_to_grid(v)


class MomentaryEmotionCreate(BaseModel):
    valence: float = Field(..., ge=-1.0, le=1.0)
    energy: float = Field(..., ge=-1.0, le=1.0)
    emotion_descriptors: List[str] = Field(default_factory=list)
    context_factors: List[str] = Field(default_factory=list)
    note: Optional[str] = None
    created_at: Optional[datetime] = None


class MomentaryEmotion(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    valence: float
    energy: float
    emotion_descriptors: List[str] = Field(default_factory=list)
    context_factors: List[str] = Field(default_factory=list)
    note: Optional[str] = None

    @property
    def quadrant_info(self):
        return get_quadrant_info(self.valence, self.energy)


class DailyMoodCreate(BaseModel):
    valence: float = Field(..., ge=-1.0, le=1.0)
    energy: float = Field(..., ge=-1.0, le=1.0)
    date: Optional[str] = None  # YYYY-MM-DD target date
    reflection_note: Optional[str] = None
    context_factors: List[str] = Field(default_factory=list)
    is_retrospective: Optional[bool] = None
    created_at: Optional[datetime] = None


class DailyMood(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    date: str  # YYYY-MM-DD
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    valence: float
    energy: float
    is_retrospective: bool = False  # ADR-0014
    reflection_note: Optional[str] = None
    context_factors: List[str] = Field(default_factory=list)

    @property
    def quadrant_info(self):
        return get_quadrant_info(self.valence, self.energy)


class DreamEntry(BaseModel):
    narrative: str
    affective_tone: str = Field(default="neutral")  # pleasant, neutral, distressing, vivid, nightmare


class SleepAnchorCreate(BaseModel):
    date: Optional[str] = None  # YYYY-MM-DD
    sleep_quality: int = Field(..., ge=1, le=5, description="1 (Very Poor) to 5 (Excellent)")
    dream_recalled: bool = False
    dream_entry: Optional[DreamEntry] = None
    notes: Optional[str] = None
    created_at: Optional[datetime] = None


class SleepAnchor(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    date: str  # YYYY-MM-DD
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    sleep_quality: int = Field(..., ge=1, le=5)
    dream_recalled: bool = False
    dream_entry: Optional[DreamEntry] = None
    baseline_modifier: float = 0.0  # B_0 offset based on sleep quality: (sleep_quality - 3) * 0.25
    notes: Optional[str] = None


class JournalEntryCreate(BaseModel):
    title: str = "Journal Entry"
    content: str
    template_name: Optional[str] = None
    linked_affect_id: Optional[str] = None
    linked_affect_type: Optional[str] = None  # momentary_emotion | sleep_anchor
    context_factors: List[str] = Field(default_factory=list)
    created_at: Optional[datetime] = None


class JournalEntry(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    title: str
    content: str
    template_name: Optional[str] = None
    linked_affect_id: Optional[str] = None
    linked_affect_type: Optional[str] = None
    context_factors: List[str] = Field(default_factory=list)
