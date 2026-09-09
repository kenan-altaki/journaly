"""Discrete 5x5 Affect Grid logic based on Russell (1980), ADR-0018, and 13-zone partition."""

VALID_GRID_STEPS = (-1.0, -0.5, 0.0, 0.5, 1.0)
HOMEOSTASIS = (0.0, 0.0)

# 13 Zone Definitions
ZONE_HOMEOSTASIS = "homeostasis"
ZONE_EXTREME_HIGH_NEGATIVE = "extreme_high_negative"
ZONE_MODERATE_HIGH_NEGATIVE = "moderate_high_negative"
ZONE_EXTREME_HIGH_POSITIVE = "extreme_high_positive"
ZONE_MODERATE_HIGH_POSITIVE = "moderate_high_positive"
ZONE_EXTREME_LOW_NEGATIVE = "extreme_low_negative"
ZONE_MODERATE_LOW_NEGATIVE = "moderate_low_negative"
ZONE_EXTREME_LOW_POSITIVE = "extreme_low_positive"
ZONE_MODERATE_LOW_POSITIVE = "moderate_low_positive"
ZONE_NEUTRAL_HIGH_ENERGY = "neutral_high_energy"
ZONE_NEUTRAL_LOW_ENERGY = "neutral_low_energy"
ZONE_NEUTRAL_PLEASANT = "neutral_pleasant"
ZONE_NEUTRAL_UNPLEASANT = "neutral_unpleasant"

# Legacy Quadrant Keys for backward compatibility
QUADRANT_YELLOW = "high_energy_positive"
QUADRANT_RED = "high_energy_negative"
QUADRANT_GREEN = "low_energy_positive"
QUADRANT_BLUE = "low_energy_negative"
QUADRANT_HOMEOSTASIS = "homeostasis"

ZONE_METADATA: dict[str, dict[str, str]] = {
    ZONE_HOMEOSTASIS: {
        "name": "Homeostasis · Equilibrium",
        "color": "#8B5CF6",
        "bg_class": "bg-purple-500",
        "summary": "Balanced, centered, physiologically neutral",
        "quadrant_key": QUADRANT_HOMEOSTASIS,
    },
    ZONE_EXTREME_HIGH_NEGATIVE: {
        "name": "Extreme High Energy · Unpleasant",
        "color": "#B91C1C",
        "bg_class": "bg-red-700",
        "summary": "Acute distress, rage, panic, intense upheaval",
        "quadrant_key": QUADRANT_RED,
    },
    ZONE_MODERATE_HIGH_NEGATIVE: {
        "name": "High Energy · Unpleasant",
        "color": "#EF4444",
        "bg_class": "bg-red-500",
        "summary": "Anxious, stressed, frustrated, restless",
        "quadrant_key": QUADRANT_RED,
    },
    ZONE_EXTREME_HIGH_POSITIVE: {
        "name": "Extreme High Energy · Pleasant",
        "color": "#D97706",
        "bg_class": "bg-amber-600",
        "summary": "Ecstatic, exhilarated, euphoric, triumphant",
        "quadrant_key": QUADRANT_YELLOW,
    },
    ZONE_MODERATE_HIGH_POSITIVE: {
        "name": "High Energy · Pleasant",
        "color": "#F59E0B",
        "bg_class": "bg-yellow-500",
        "summary": "Joyful, motivated, energized, playful",
        "quadrant_key": QUADRANT_YELLOW,
    },
    ZONE_EXTREME_LOW_NEGATIVE: {
        "name": "Extreme Low Energy · Unpleasant",
        "color": "#1D4ED8",
        "bg_class": "bg-blue-700",
        "summary": "Despairing, depressed, burned out, hopeless",
        "quadrant_key": QUADRANT_BLUE,
    },
    ZONE_MODERATE_LOW_NEGATIVE: {
        "name": "Low Energy · Unpleasant",
        "color": "#3B82F6",
        "bg_class": "bg-blue-500",
        "summary": "Sad, drained, fatigued, melancholy",
        "quadrant_key": QUADRANT_BLUE,
    },
    ZONE_EXTREME_LOW_POSITIVE: {
        "name": "Extreme Low Energy · Pleasant",
        "color": "#047857",
        "bg_class": "bg-emerald-700",
        "summary": "Serene, blissful, deeply peaceful, transcendent",
        "quadrant_key": QUADRANT_GREEN,
    },
    ZONE_MODERATE_LOW_POSITIVE: {
        "name": "Low Energy · Pleasant",
        "color": "#10B981",
        "bg_class": "bg-emerald-500",
        "summary": "Calm, serene, content, grateful",
        "quadrant_key": QUADRANT_GREEN,
    },
    ZONE_NEUTRAL_HIGH_ENERGY: {
        "name": "High Activation · Neutral Valence",
        "color": "#EC4899",
        "bg_class": "bg-pink-500",
        "summary": "Alert, hyper, aroused, wired without affective bias",
        "quadrant_key": QUADRANT_YELLOW,
    },
    ZONE_NEUTRAL_LOW_ENERGY: {
        "name": "Low Activation · Neutral Valence",
        "color": "#64748B",
        "bg_class": "bg-slate-500",
        "summary": "Sluggish, sleepy, subdued, drowsy without affective bias",
        "quadrant_key": QUADRANT_BLUE,
    },
    ZONE_NEUTRAL_PLEASANT: {
        "name": "Baseline Activation · Pleasant",
        "color": "#14B8A6",
        "bg_class": "bg-teal-500",
        "summary": "Pleased, cheerful, at ease, comfortable",
        "quadrant_key": QUADRANT_GREEN,
    },
    ZONE_NEUTRAL_UNPLEASANT: {
        "name": "Baseline Activation · Unpleasant",
        "color": "#F97316",
        "bg_class": "bg-orange-500",
        "summary": "Discontent, bothered, uneasy, gloomy",
        "quadrant_key": QUADRANT_RED,
    },
}

ZONE_DESCRIPTORS: dict[str, list[str]] = {
    ZONE_HOMEOSTASIS: ["Centered", "Balanced", "Grounded", "Neutral"],
    ZONE_EXTREME_HIGH_NEGATIVE: ["Enraged", "Panicked", "Overwhelmed", "Furious"],
    ZONE_MODERATE_HIGH_NEGATIVE: ["Anxious", "Frustrated", "Irritated", "Stressed", "Restless"],
    ZONE_EXTREME_HIGH_POSITIVE: ["Ecstatic", "Exhilarated", "Euphoric", "Thrilled"],
    ZONE_MODERATE_HIGH_POSITIVE: ["Joyful", "Excited", "Motivated", "Inspired", "Playful"],
    ZONE_EXTREME_LOW_NEGATIVE: ["Despairing", "Depressed", "Burned Out", "Hopeless"],
    ZONE_MODERATE_LOW_NEGATIVE: ["Sad", "Fatigued", "Melancholy", "Drained", "Bored"],
    ZONE_EXTREME_LOW_POSITIVE: ["Serene", "Blissful", "Deeply Peaceful", "Transcendent"],
    ZONE_MODERATE_LOW_POSITIVE: ["Calm", "Content", "Relaxed", "Grateful", "Satisfied"],
    ZONE_NEUTRAL_HIGH_ENERGY: ["Alert", "Hyper", "Aroused", "Wired"],
    ZONE_NEUTRAL_LOW_ENERGY: ["Sluggish", "Sleepy", "Subdued", "Drowsy"],
    ZONE_NEUTRAL_PLEASANT: ["Pleased", "Cheerful", "At Ease", "Comfortable"],
    ZONE_NEUTRAL_UNPLEASANT: ["Discontent", "Bothered", "Uneasy", "Gloomy"],
}

# Backward compatibility map
QUADRANT_DESCRIPTIONS = ZONE_METADATA
SUGGESTED_DESCRIPTORS = ZONE_DESCRIPTORS

STANDARD_CONTEXT_FACTORS: list[str] = [
    "Work",
    "Chores",
    "Social",
    "Family",
    "Partner",
    "Dating",
    "Solitude",
    "Sleep",
    "Exercise",
    "Health",
    "Nutrition",
    "Growth",
    "Mindfulness",
    "Hobbies",
    "Commute",
]

CONTEXT_FACTOR_CATEGORIES: dict[str, list[str]] = {
    "Duty": ["Work", "Chores"],
    "People": ["Social", "Family", "Partner", "Dating", "Solitude"],
    "Body": ["Sleep", "Exercise", "Health", "Nutrition"],
    "Mind": ["Growth", "Mindfulness"],
    "Life": ["Hobbies", "Commute"],
}


def snap_to_grid(value: float) -> float:
    """Snaps a continuous float in [-1.0, 1.0] to the closest discrete 5x5 step."""
    return min(VALID_GRID_STEPS, key=lambda step: abs(step - value))


def validate_grid_coordinate(valence: float, energy: float) -> tuple[float, float]:
    """Validates and snaps coordinates to the discrete 5x5 Affect Grid."""
    snapped_v = snap_to_grid(float(valence))
    snapped_e = snap_to_grid(float(energy))
    return snapped_v, snapped_e


def classify_zone(valence: float, energy: float) -> str:
    """Classifies an Affect Grid coordinate into one of the 13 discrete zones."""
    v, e = validate_grid_coordinate(valence, energy)

    # 1. Homeostasis center
    if v == 0.0 and e == 0.0:
        return ZONE_HOMEOSTASIS

    # 2. Neutral axes
    if v == 0.0:
        return ZONE_NEUTRAL_HIGH_ENERGY if e > 0.0 else ZONE_NEUTRAL_LOW_ENERGY
    if e == 0.0:
        return ZONE_NEUTRAL_PLEASANT if v > 0.0 else ZONE_NEUTRAL_UNPLEASANT

    # 3. Quadrants with Extreme Corners vs Moderate Inners
    if v < 0.0 and e > 0.0:
        # High Energy Negative
        return ZONE_EXTREME_HIGH_NEGATIVE if (v == -1.0 and e == 1.0) else ZONE_MODERATE_HIGH_NEGATIVE

    if v > 0.0 and e > 0.0:
        # High Energy Positive
        return ZONE_EXTREME_HIGH_POSITIVE if (v == 1.0 and e == 1.0) else ZONE_MODERATE_HIGH_POSITIVE

    if v < 0.0 and e < 0.0:
        # Low Energy Negative
        return ZONE_EXTREME_LOW_NEGATIVE if (v == -1.0 and e == -1.0) else ZONE_MODERATE_LOW_NEGATIVE

    # Low Energy Positive (v > 0.0 and e < 0.0)
    return ZONE_EXTREME_LOW_POSITIVE if (v == 1.0 and e == -1.0) else ZONE_MODERATE_LOW_POSITIVE


def classify_quadrant(valence: float, energy: float) -> str:
    """Classifies coordinate into legacy quadrant key for backward compatibility."""
    zone = classify_zone(valence, energy)
    return ZONE_METADATA[zone]["quadrant_key"]


def get_zone_info(valence: float, energy: float) -> dict[str, str]:
    """Returns display metadata and descriptors for a given coordinate's zone."""
    zone = classify_zone(valence, energy)
    info = ZONE_METADATA.get(zone, ZONE_METADATA[ZONE_HOMEOSTASIS]).copy()
    info["zone_key"] = zone
    info["descriptors"] = ZONE_DESCRIPTORS.get(zone, [])
    return info


def get_quadrant_info(valence: float, energy: float) -> dict[str, str]:
    """Backward compatibility wrapper around get_zone_info."""
    return get_zone_info(valence, energy)
