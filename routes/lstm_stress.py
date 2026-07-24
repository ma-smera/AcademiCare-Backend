from fastapi import APIRouter
from schemas.prediction import LSTMStressPrediction
from services.lstm_service import predict_stress

router = APIRouter()

@router.get("/{student_id}", response_model=LSTMStressPrediction)
def get_stress_prediction(student_id: int):
    prob = predict_stress(student_id)
    return LSTMStressPrediction(student_id=student_id, stress_probability=prob)
