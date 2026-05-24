from fastapi import APIRouter
from app.services.quiz_service import create_quiz
from app.services.quiz_service import list_quizzes
from app.services.quiz_service import submit_quiz

router = APIRouter()

@router.post("/createquiz")
def create(payload: dict):
    return create_quiz(payload)

@router.get("/listquizzes")
def list_all():
    return list_quizzes()

@router.post("/submitquiz")
def submit(payload: dict):
    return submit_quiz(payload)