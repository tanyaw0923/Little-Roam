"""Family planner preview: structured preferences, not a validated itinerary."""
from datetime import date
from typing import Literal
from pydantic import BaseModel, Field, field_validator

class FamilyPreviewRequest(BaseModel):
    prompt: str = Field(default="", max_length=2000)
    adults: int = Field(ge=1, le=12)
    child_ages_months: list[int] = Field(min_length=1, max_length=8)
    visit_date: date
    max_drive_minutes: Literal[30, 60, 120] = 60
    budget_cad: float = Field(ge=0, le=10000, allow_inf_nan=False)
    postal_code: str | None = Field(default=None, max_length=8)
    interests: list[str] = Field(default_factory=list, max_length=12)

    @field_validator("child_ages_months")
    @classmethod
    def validate_ages(cls, ages):
        if any(age < 0 or age > 215 for age in ages):
            raise ValueError("Child ages must be 0–215 months")
        return ages

def to_recommendation_request(request: FamilyPreviewRequest):
    from .models import RecommendationRequest
    return RecommendationRequest(city="Calgary", search_scope="regional",
        postal_code=request.postal_code or None, visit_date=request.visit_date,
        children_ages=[age // 12 for age in request.child_ages_months],
        max_drive_minutes=request.max_drive_minutes,
        budget="free" if request.budget_cad == 0 else "any",
        interests=request.interests, max_results=10)

def preview_response(request, results):
    return {
        "status": "candidate_preview",
        "family": request.model_dump(mode="json", exclude={"prompt", "postal_code"}),
        "recommendations": results.model_dump(mode="json"),
        "warnings": [
            "This is activity discovery, not a validated itinerary.",
            "The prompt is not interpreted yet; structured filters are authoritative.",
            "Age matching currently uses completed years. Infant amenities are not verified.",
            "Total family costs, multi-stop routes, time slots and backup plans are not yet validated."
        ]
    }
