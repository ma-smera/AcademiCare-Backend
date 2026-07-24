from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import checkin, burnout, academic, recommendation, counselor, peer_group, lstm_stress, pearson

app = FastAPI(
    title="AcademiCare API",
    description="Backend for Student Burnout Detection and Prevention Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(checkin.router, prefix="/api/v1/checkin", tags=["Check-In"])
app.include_router(burnout.router, prefix="/api/v1/burnout", tags=["Burnout Scoring"])
app.include_router(academic.router, prefix="/api/v1/academic", tags=["Academic Data"])
app.include_router(recommendation.router, prefix="/api/v1/recommendation", tags=["Recommendations"])
app.include_router(counselor.router, prefix="/api/v1/counselor", tags=["Counselor Alerts"])
app.include_router(peer_group.router, prefix="/api/v1/peer-group", tags=["Peer Groups"])
app.include_router(lstm_stress.router, prefix="/api/v1/lstm-stress", tags=["LSTM Stress Prediction"])
app.include_router(pearson.router, prefix="/api/v1/pearson", tags=["Pearson Correlation"])

@app.get("/")
def read_root():
    return {"message": "Welcome to AcademiCare Backend API"}
