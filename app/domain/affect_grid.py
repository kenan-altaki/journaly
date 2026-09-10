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


# Valid step sets for each grid variant
# 7-step values: -1.0, -0.67, -0.33, 0.0, +0.33, +0.67, +1.0
GRID_STEPS_7 = (-1.0, -0.67, -0.33, 0.0, 0.33, 0.67, 1.0)

_STEPS_5 = frozenset(VALID_GRID_STEPS)
_STEPS_7 = frozenset(GRID_STEPS_7)
_VALID_STEPS_BY_VARIANT: dict[str, tuple[frozenset, frozenset]] = {
    "5x5": (_STEPS_5, _STEPS_5),
    "7x5": (_STEPS_7, _STEPS_5),  # 7 valence steps, 5 energy steps
    "7x7": (_STEPS_7, _STEPS_7),
}


def validate_grid_coordinate_for_variant(
    valence: float, energy: float, grid_variant: str
) -> tuple[float, float]:
    """Validates that (valence, energy) are valid steps for the given grid variant.

    Rounds to 2 decimal places to handle float representation noise from the client,
    then checks membership in the variant's step set.
    Raises ValueError for coordinates outside the variant's discrete steps.
    """
    valid_val_steps, valid_eng_steps = _VALID_STEPS_BY_VARIANT.get(
        grid_variant, (_STEPS_5, _STEPS_5)
    )
    v = round(float(valence), 2)
    e = round(float(energy), 2)

    if v not in valid_val_steps:
        raise ValueError(
            f"Valence {v} is not a valid step for grid variant '{grid_variant}'. "
            f"Valid steps: {sorted(valid_val_steps)}"
        )
    if e not in valid_eng_steps:
        raise ValueError(
            f"Energy {e} is not a valid step for grid variant '{grid_variant}'. "
            f"Valid steps: {sorted(valid_eng_steps)}"
        )
    return v, e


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


# =============================================================================
# PROTOTYPE 2 — Per-Cell Descriptor Palettes (throwaway, not production)
# =============================================================================
# Three grid configurations for UI granularity evaluation (ADR-0018 challenge).
# Keys: "v={valence},e={energy}" rounded to 2 dp.

GRID_STEPS_7 = (-1.0, -0.67, -0.33, 0.0, 0.33, 0.67, 1.0)


def _k(v: float, e: float) -> str:
    return f"v={v:.2f},e={e:.2f}"


# ---- Variant A: 5×5 (25 cells) ----
CELL_DESCRIPTORS_5x5: dict[str, list[str]] = {
    # energy=1.0 (top row, high energy)
    _k(-1.0, 1.0): ["Enraged", "Panicked", "Frenzied"],
    _k(-0.5, 1.0): ["Anxious", "Agitated", "Tense"],
    _k(0.0,  1.0): ["Wired", "Hyper", "Alert"],
    _k(0.5,  1.0): ["Excited", "Exhilarated", "Fired-Up"],
    _k(1.0,  1.0): ["Ecstatic", "Euphoric", "Triumphant"],
    # energy=0.5
    _k(-1.0, 0.5): ["Stressed", "Frustrated", "Aggravated"],
    _k(-0.5, 0.5): ["Irritated", "Restless", "Worried"],
    _k(0.0,  0.5): ["Stirred", "On Edge", "Unsettled"],
    _k(0.5,  0.5): ["Motivated", "Enthusiastic", "Upbeat"],
    _k(1.0,  0.5): ["Joyful", "Elated", "Inspired"],
    # energy=0.0 (neutral energy row)
    _k(-1.0, 0.0): ["Bitter", "Resentful", "Disheartened"],
    _k(-0.5, 0.0): ["Uneasy", "Discontent", "Bothered"],
    _k(0.0,  0.0): ["Neutral", "Centered", "Balanced"],
    _k(0.5,  0.0): ["Pleased", "Comfortable", "At Ease"],
    _k(1.0,  0.0): ["Cheerful", "Satisfied", "Content"],
    # energy=-0.5
    _k(-1.0, -0.5): ["Depressed", "Despondent", "Hopeless"],
    _k(-0.5, -0.5): ["Weary", "Melancholy", "Gloomy"],
    _k(0.0,  -0.5): ["Sluggish", "Listless", "Drowsy"],
    _k(0.5,  -0.5): ["Calm", "Relaxed", "Tranquil"],
    _k(1.0,  -0.5): ["Content", "Grateful", "Mellow"],
    # energy=-1.0 (bottom row, low energy)
    _k(-1.0, -1.0): ["Despairing", "Burned Out", "Depleted"],
    _k(-0.5, -1.0): ["Sad", "Drained", "Fatigued"],
    _k(0.0,  -1.0): ["Exhausted", "Flat", "Inert"],
    _k(0.5,  -1.0): ["Serene", "Peaceful", "Restful"],
    _k(1.0,  -1.0): ["Blissful", "Transcendent", "Dreamy"],
}

# ---- Variant B: 7×5 (35 cells, 7 valence steps × 5 energy steps) ----
CELL_DESCRIPTORS_7x5: dict[str, list[str]] = {
    # energy=1.0
    _k(-1.0,  1.0): ["Enraged", "Frenzied"],
    _k(-0.67, 1.0): ["Furious", "Panicked"],
    _k(-0.33, 1.0): ["Anxious", "Agitated"],
    _k(0.0,   1.0): ["Wired", "Hyper"],
    _k(0.33,  1.0): ["Excited", "Fired-Up"],
    _k(0.67,  1.0): ["Exhilarated", "Joyous"],
    _k(1.0,   1.0): ["Ecstatic", "Euphoric"],
    # energy=0.5
    _k(-1.0,  0.5): ["Outraged", "Incensed"],
    _k(-0.67, 0.5): ["Frustrated", "Stressed"],
    _k(-0.33, 0.5): ["Irritated", "Worried"],
    _k(0.0,   0.5): ["On Edge", "Stirred"],
    _k(0.33,  0.5): ["Upbeat", "Motivated"],
    _k(0.67,  0.5): ["Enthusiastic", "Inspired"],
    _k(1.0,   0.5): ["Joyful", "Elated"],
    # energy=0.0
    _k(-1.0,  0.0): ["Bitter", "Resentful"],
    _k(-0.67, 0.0): ["Disheartened", "Hostile"],
    _k(-0.33, 0.0): ["Uneasy", "Bothered"],
    _k(0.0,   0.0): ["Neutral", "Balanced"],
    _k(0.33,  0.0): ["Pleased", "At Ease"],
    _k(0.67,  0.0): ["Cheerful", "Comfortable"],
    _k(1.0,   0.0): ["Satisfied", "Content"],
    # energy=-0.5
    _k(-1.0,  -0.5): ["Depressed", "Hopeless"],
    _k(-0.67, -0.5): ["Despondent", "Gloomy"],
    _k(-0.33, -0.5): ["Melancholy", "Weary"],
    _k(0.0,   -0.5): ["Sluggish", "Drowsy"],
    _k(0.33,  -0.5): ["Calm", "Relaxed"],
    _k(0.67,  -0.5): ["Tranquil", "Mellow"],
    _k(1.0,   -0.5): ["Grateful", "Serene"],
    # energy=-1.0
    _k(-1.0,  -1.0): ["Despairing", "Depleted"],
    _k(-0.67, -1.0): ["Burned Out", "Numb"],
    _k(-0.33, -1.0): ["Sad", "Drained"],
    _k(0.0,   -1.0): ["Exhausted", "Flat"],
    _k(0.33,  -1.0): ["Peaceful", "Restful"],
    _k(0.67,  -1.0): ["Blissful", "Dreamy"],
    _k(1.0,   -1.0): ["Transcendent", "Radiant"],
}

# ---- Variant C: 7×7 (49 cells, symmetric) ----
_7v = GRID_STEPS_7
_7e = GRID_STEPS_7

CELL_DESCRIPTORS_7x7: dict[str, list[str]] = {
    # e=1.0
    _k(-1.0,  1.0): ["Enraged", "Frenzied"],
    _k(-0.67, 1.0): ["Furious", "Panicked"],
    _k(-0.33, 1.0): ["Tense", "Alarmed"],
    _k(0.0,   1.0): ["Wired", "Hyper"],
    _k(0.33,  1.0): ["Fired-Up", "Energized"],
    _k(0.67,  1.0): ["Exhilarated", "Thrilled"],
    _k(1.0,   1.0): ["Ecstatic", "Euphoric"],
    # e=0.67
    _k(-1.0,  0.67): ["Outraged", "Incensed"],
    _k(-0.67, 0.67): ["Stressed", "Frustrated"],
    _k(-0.33, 0.67): ["Anxious", "Agitated"],
    _k(0.0,   0.67): ["Restless", "Stirred"],
    _k(0.33,  0.67): ["Motivated", "Eager"],
    _k(0.67,  0.67): ["Enthusiastic", "Inspired"],
    _k(1.0,   0.67): ["Elated", "Joyful"],
    # e=0.33
    _k(-1.0,  0.33): ["Hostile", "Bitter"],
    _k(-0.67, 0.33): ["Irritated", "Disgruntled"],
    _k(-0.33, 0.33): ["Worried", "On Edge"],
    _k(0.0,   0.33): ["Unsettled", "Vigilant"],
    _k(0.33,  0.33): ["Upbeat", "Perky"],
    _k(0.67,  0.33): ["Cheerful", "Lively"],
    _k(1.0,   0.33): ["Gleeful", "Radiant"],
    # e=0.0
    _k(-1.0,  0.0): ["Resentful", "Contemptuous"],
    _k(-0.67, 0.0): ["Disheartened", "Morose"],
    _k(-0.33, 0.0): ["Bothered", "Discontent"],
    _k(0.0,   0.0): ["Neutral", "Centered"],
    _k(0.33,  0.0): ["Pleased", "Comfortable"],
    _k(0.67,  0.0): ["Content", "Satisfied"],
    _k(1.0,   0.0): ["Fulfilled", "Grateful"],
    # e=-0.33
    _k(-1.0,  -0.33): ["Despondent", "Dejected"],
    _k(-0.67, -0.33): ["Gloomy", "Heavy"],
    _k(-0.33, -0.33): ["Melancholy", "Withdrawn"],
    _k(0.0,   -0.33): ["Subdued", "Listless"],
    _k(0.33,  -0.33): ["Mellow", "Easygoing"],
    _k(0.67,  -0.33): ["Relaxed", "Calm"],
    _k(1.0,   -0.33): ["Blissful", "Placid"],
    # e=-0.67
    _k(-1.0,  -0.67): ["Depressed", "Hopeless"],
    _k(-0.67, -0.67): ["Weary", "Drained"],
    _k(-0.33, -0.67): ["Sad", "Fatigued"],
    _k(0.0,   -0.67): ["Sluggish", "Drowsy"],
    _k(0.33,  -0.67): ["Tranquil", "At Rest"],
    _k(0.67,  -0.67): ["Serene", "Peaceful"],
    _k(1.0,   -0.67): ["Dreamy", "Soft"],
    # e=-1.0
    _k(-1.0,  -1.0): ["Despairing", "Depleted"],
    _k(-0.67, -1.0): ["Burned Out", "Numb"],
    _k(-0.33, -1.0): ["Exhausted", "Hollow"],
    _k(0.0,   -1.0): ["Flat", "Inert"],
    _k(0.33,  -1.0): ["Restful", "Still"],
    _k(0.67,  -1.0): ["Transcendent", "Float"],
    _k(1.0,   -1.0): ["Ethereal", "Pure Joy"],
}

