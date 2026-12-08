from datetime import datetime
from zoneinfo import ZoneInfo
import pytest
from pydantic import ValidationError
from fastapi.testclient import TestClient
from app.family_preview import FamilyPreviewRequest, to_recommendation_request
from app.main import app

def payload(**updates):
    return dict({"adults": 2, "child_ages_months": [8, 24],
                 "visit_date": datetime.now(ZoneInfo("America/Edmonton")).date(),
                 "budget_cad": 100, "max_drive_minutes": 60}, **updates)

def test_family_preview_mapping():
    r = FamilyPreviewRequest(**payload())
    legacy = to_recommendation_request(r)
    assert legacy.city == "Calgary"
    assert legacy.children_ages == [0, 2]
    assert legacy.search_scope == "regional"
    assert legacy.max_drive_minutes == 60
    assert legacy.budget == "any"
    assert r.child_ages_months == [8, 24]

def test_zero_budget():
    assert to_recommendation_request(FamilyPreviewRequest(**payload(budget_cad=0))).budget == "free"

@pytest.mark.parametrize("updates", [{"adults": 0}, {"child_ages_months": [-1]}, {"budget_cad": -1}, {"max_drive_minutes": 45}])
def test_invalid_request(updates):
    with pytest.raises(ValidationError):
        FamilyPreviewRequest(**payload(**updates))

def test_homepage():
    with TestClient(app) as client:
        r = client.get("/")
        assert r.status_code == 200
        assert "Little adventurers." in r.text
        assert "/api/v1/family-preview" in r.text
        assert client.get("/assets/homepage-reference.webp").status_code == 200

def test_preview_validation():
    with TestClient(app) as client:
        assert client.post("/api/v1/family-preview", json={}).status_code == 422


def test_hero_landscape_route():
    from pathlib import Path
    asset = Path(__file__).resolve().parents[1] / "design" / "hero-landscape.webp"
    with TestClient(app) as client:
        response = client.get("/assets/hero-landscape.webp")
        assert response.status_code == (200 if asset.is_file() else 404)
        if asset.is_file():
            assert response.headers["content-type"].startswith("image/webp")
