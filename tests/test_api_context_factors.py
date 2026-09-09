import json
import urllib.error
import urllib.request
import pytest
from app.domain.affect_grid import CONTEXT_FACTOR_CATEGORIES, STANDARD_CONTEXT_FACTORS

BASE_URL = "http://localhost:8200"


def is_server_running() -> bool:
    try:
        with urllib.request.urlopen(f"{BASE_URL}/api/health", timeout=2) as resp:
            return resp.status == 200
    except Exception:
        return False


@pytest.mark.skipif(not is_server_running(), reason="Docker container not running on port 8200")
def test_api_affect_grid_zones_returns_categories():
    req = urllib.request.Request(f"{BASE_URL}/api/affect-grid/zones")
    with urllib.request.urlopen(req) as resp:
        assert resp.status == 200
        data = json.loads(resp.read().decode("utf-8"))

    assert data["context_factors"] == STANDARD_CONTEXT_FACTORS
    assert len(data["context_factors"]) == 15
    assert data["context_factor_categories"] == CONTEXT_FACTOR_CATEGORIES
    assert "Intimacy" not in data["context_factors"]
    assert "Partner" in data["context_factors"]
    assert "Mindfulness" in data["context_factors"]
    assert "Chores" in data["context_factors"]


@pytest.mark.skipif(not is_server_running(), reason="Docker container not running on port 8200")
def test_index_page_renders_categorized_context_factors():
    req = urllib.request.Request(f"{BASE_URL}/")
    with urllib.request.urlopen(req) as resp:
        assert resp.status == 200
        html = resp.read().decode("utf-8")

    # Verify category labels are present
    for cat_name in ["Duty", "People", "Body", "Mind", "Life"]:
        assert cat_name in html

    # Verify new canonical factors are rendered
    for factor in ["Partner", "Dating", "Mindfulness", "Chores"]:
        assert factor in html


@pytest.mark.skipif(not is_server_running(), reason="Docker container not running on port 8200")
def test_post_momentary_emotion_with_canonical_factors():
    payload = json.dumps(
        {
            "valence": 0.5,
            "energy": -0.5,
            "emotion_descriptors": ["Serene"],
            "context_factors": ["Partner", "Mindfulness"],
            "reflection_content": "Peaceful morning with partner.",
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        f"{BASE_URL}/api/emotions",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        assert resp.status == 200
        data = json.loads(resp.read().decode("utf-8"))

    assert data["record"]["context_factors"] == ["Partner", "Mindfulness"]
