from app.domain.affect_grid import CONTEXT_FACTOR_CATEGORIES, STANDARD_CONTEXT_FACTORS


def test_standard_context_factors_contains_fifteen_canonical_factors():
    expected_factors = [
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
    assert STANDARD_CONTEXT_FACTORS == expected_factors
    assert "Intimacy" not in STANDARD_CONTEXT_FACTORS


def test_context_factor_categories_partition_canonical_factors():
    expected_categories = {
        "Duty": ["Work", "Chores"],
        "People": ["Social", "Family", "Partner", "Dating", "Solitude"],
        "Body": ["Sleep", "Exercise", "Health", "Nutrition"],
        "Mind": ["Growth", "Mindfulness"],
        "Life": ["Hobbies", "Commute"],
    }
    assert CONTEXT_FACTOR_CATEGORIES == expected_categories

    flattened = [f for factors in CONTEXT_FACTOR_CATEGORIES.values() for f in factors]
    assert flattened == STANDARD_CONTEXT_FACTORS
    assert len(flattened) == len(set(flattened)) == 15
