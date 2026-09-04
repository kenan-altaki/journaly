"""On-device passive distress Safety Card rules per ADR-0013."""

from typing import List, Optional
from pydantic import BaseModel
from app.domain.models import MomentaryEmotion


class GroundingExercise(BaseModel):
    title: str
    instructions: str
    duration_minutes: int


class CrisisResource(BaseModel):
    name: str
    contact: str
    availability: str
    description: str


class SafetyCardPayload(BaseModel):
    triggered: bool
    trigger_reason: Optional[str] = None
    disclaimer: str = (
        "Journaly is a personal reflective tool, not a medical or diagnostic service. "
        "If you are experiencing overwhelming distress, support is available."
    )
    grounding_exercises: List[GroundingExercise] = [
        GroundingExercise(
            title="5-4-3-2-1 Sensory Grounding",
            instructions=(
                "Acknowledge 5 things you see around you, "
                "4 things you can physically touch or feel, "
                "3 things you hear, "
                "2 things you can smell, and "
                "1 positive thing about yourself or your present breath."
            ),
            duration_minutes=3
        ),
        GroundingExercise(
            title="Box Breathing (Square Respiration)",
            instructions=(
                "Inhale slowly for 4 seconds. "
                "Hold your lungs full gently for 4 seconds. "
                "Exhale completely for 4 seconds. "
                "Hold empty for 4 seconds. "
                "Repeat for 4 to 6 cycles."
            ),
            duration_minutes=2
        )
    ]
    crisis_resources: List[CrisisResource] = [
        CrisisResource(
            name="Suicide & Crisis Lifeline",
            contact="Call or text 988 (US/Canada)",
            availability="24/7, Free, Confidential",
            description="Trained counselors available for anyone experiencing mental health-related distress."
        ),
        CrisisResource(
            name="Crisis Text Line",
            contact="Text HOME to 741741 (US/UK/Canada)",
            availability="24/7, Free, Confidential",
            description="SMS-based crisis counseling and de-escalation support."
        ),
        CrisisResource(
            name="Befrienders Worldwide & International Helplines",
            contact="https://www.befrienders.org / https://findahelpline.com",
            availability="Global Directory",
            description="Directory of free, confidential emotional support hotlines worldwide."
        )
    ]


def evaluate_safety_card(recent_emotions: List[MomentaryEmotion]) -> SafetyCardPayload:
    """
    Evaluates whether the user's recent momentary affect crosses acute distress thresholds:
    1. Acute extreme negative valence (valence <= -0.8)
    2. Agitated distress (valence <= -0.5 and energy >= 0.5) across 2 consecutive check-ins
    3. Severe distress keywords in descriptors ('Overwhelmed', 'Frightened', 'Hopeless')
    """
    if not recent_emotions:
        return SafetyCardPayload(triggered=False)

    latest = recent_emotions[0]

    # Rule 1: Acute extreme negative valence
    if latest.valence <= -0.8:
        return SafetyCardPayload(
            triggered=True,
            trigger_reason=f"Acute negative valence detected ({latest.valence:.1f})."
        )

    # Rule 2: High agitation negative state (Red quadrant peak)
    if latest.valence <= -0.5 and latest.energy >= 0.5:
        # Check if the preceding check-in was also in distress
        if len(recent_emotions) > 1:
            prev = recent_emotions[1]
            if prev.valence <= -0.5:
                return SafetyCardPayload(
                    triggered=True,
                    trigger_reason="Consecutive high-activation negative states recorded."
                )

    # Rule 3: Explicit distress descriptors
    distress_keywords = {"Overwhelmed", "Frightened", "Hopeless", "Panicked", "Despair"}
    found_keywords = set(latest.emotion_descriptors).intersection(distress_keywords)
    if found_keywords:
        return SafetyCardPayload(
            triggered=True,
            trigger_reason=f"Distress descriptors logged: {', '.join(found_keywords)}."
        )

    return SafetyCardPayload(triggered=False)
