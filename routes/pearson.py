from fastapi import APIRouter
from services.pearson_service import analyze_faculty_workload

router = APIRouter()

@router.get("/workload")
def get_faculty_workload_analysis():
    return analyze_faculty_workload()
