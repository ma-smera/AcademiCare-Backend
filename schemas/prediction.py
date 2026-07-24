from pydantic import BaseModel

class LSTMStressPrediction(BaseModel):
    student_id: int
    stress_probability: float
