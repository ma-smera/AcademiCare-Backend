from pydantic import BaseModel

class RecommendationResponse(BaseModel):
    student_id: int
    recommendation_text: str
