"""Discrete 5x5 Affect Grid logic based on Russell (1980) and ADR-0018."""

VALID_GRID_STEPS = (-1.0, -0.5, 0.0, 0.5, 1.0)
HOMEOSTASIS = (0.0, 0.0)

# Quadrant Definitions based on Circumplex of Affect & Yale Mood Meter
QUADRANT_YELLOW = "high_energy_positive"  # Energized / Pleasant (Joyful, Excited)
QUADRANT_RED = "high_energy_negative"  # Energized / Unpleasant (Anxious, Stressed)
QUADRANT_GREEN = "low_energy_positive"  # Deactivated / Pleasant (Calm, Peaceful)
QUADRANT_BLUE = "low_energy_negative"  # Deactivated / Unpleasant (Sad, Exhausted)
QUADRANT_HOMEOSTASIS = "homeostasis"  # Equilibrium baseline (0.0, 0.0)

QUADRANT_DESCRIPTIONS: dict[str, dict[str, str]] = {
    QUADRANT_YELLOW: {
        "name": "High Energy · Pleasant",
        "color": "#F59E0B",
        "bg_class": "bg-yellow-500",
        "summary": "Energized, joyful, motivated, inspired",
    },
    QUADRANT_RED: {
        "name": "High Energy · Unpleasant",
        "color": "#EF4444",
        "bg_class": "bg-red-500",
        "summary": "Anxious, stressed, frustrated, overwhelmed",
    },
    QUADRANT_GREEN: {
        "name": "Low Energy · Pleasant",
        "color": "#10B981",
        "bg_class": "bg-emerald-500",
        "summary": "Calm, serene, content, grateful",
    },
    QUADRANT_BLUE: {
        "name": "Low Energy · Unpleasant",
        "color": "#3B82F6",
        "bg_class": "bg-blue-500",
        "summary": "Sad, drained, fatigued, melancholy",
    },
    QUADRANT_HOMEOSTASIS: {
        "name": "Homeostasis · Equilibrium",
        "color": "#8B5CF6",
        "bg_class": "bg-purple-500",
        "summary": "Balanced, centered, physiologically neutral",
    },
}

SUGGESTED_DESCRIPTORS: dict[str, list[str]] = {
    QUADRANT_YELLOW: [
        "Joyful",
        "Excited",
        "Motivated",
        "Inspired",
        "Energized",
        "Proud",
        "Optimistic",
        "Playful",
    ],
    QUADRANT_RED: [
        "Anxious",
        "Frustrated",
        "Angry",
        "Stressed",
        "Overwhelmed",
        "Restless",
        "Irritated",
        "Frightened",
    ],
    QUADRANT_GREEN: [
        "Calm",
        "Grateful",
        "Content",
        "Peaceful",
        "Relaxed",
        "Serene",
        "Satisfied",
        "Reflective",
    ],
    QUADRANT_BLUE: [
        "Sad",
        "Drained",
        "Lonely",
        "Depressed",
        "Exhausted",
        "Disappointed",
        "Bored",
        "Gloomy",
    ],
    QUADRANT_HOMEOSTASIS: ["Centered", "Balanced", "Neutral", "Even-keeled"],
}

STANDARD_CONTEXT_FACTORS: list[str] = [
    "Work",
    "Personal",
    "Sleep",
    "Social",
    "Family",
    "Health",
    "Exercise",
    "Hobbies",
    "Commute",
    "Nutrition",
    "Solitude",
]


def snap_to_grid(value: float) -> float:
    """Snaps a continuous float in [-1.0, 1.0] to the closest discrete 5x5 step."""
    return min(VALID_GRID_STEPS, key=lambda step: abs(step - value))


def validate_grid_coordinate(valence: float, energy: float) -> tuple[float, float]:
    """Validates and snaps coordinates to the discrete 5x5 Affect Grid."""
    snapped_v = snap_to_grid(float(valence))
    snapped_e = snap_to_grid(float(energy))
    return snapped_v, snapped_e


def classify_quadrant(valence: float, energy: float) -> str:
    """Classifies an Affect Grid coordinate into its circumplex quadrant."""
    v, e = validate_grid_coordinate(valence, energy)
    if v == 0.0 and e == 0.0:
        return QUADRANT_HOMEOSTASIS
    if e >= 0.0 and v > 0.0:
        return QUADRANT_YELLOW
    if e > 0.0 and v <= 0.0:
        return QUADRANT_RED
    if e <= 0.0 and v >= 0.0:
        return QUADRANT_GREEN
    return QUADRANT_BLUE


def get_quadrant_info(valence: float, energy: float) -> dict[str, str]:
    """Returns display metadata for a given coordinate."""
    quadrant = classify_quadrant(valence, energy)
    info = QUADRANT_DESCRIPTIONS.get(
        quadrant, QUADRANT_DESCRIPTIONS[QUADRANT_HOMEOSTASIS]
    ).copy()
    info["quadrant_key"] = quadrant
    return info
