from fastapi import APIRouter
from schemas.recommendation import RecommendationResponse
from services.recommendation_service import generate_recommendations

router = APIRouter()

@router.get("/{student_id}", response_model=RecommendationResponse)
def get_recommendation(student_id: int):
    text = generate_recommendations(student_id)
    return RecommendationResponse(student_id=student_id, recommendation_text=text)
