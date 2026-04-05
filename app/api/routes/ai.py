from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.ai_service import analyze_task

router = APIRouter()

class TaskAIRequest(BaseModel):
    title: str
    description: Optional[str] = None

@router.post("/analyze-task")
def analyze(data: TaskAIRequest):
    result = analyze_task(data.title, data.description)
    return {"result": result}