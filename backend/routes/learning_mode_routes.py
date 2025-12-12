from fastapi import APIRouter
from backend.learning_mode import LearningMode, init_default_learning_mode

router = APIRouter(prefix="/learning-mode", tags=["Learning Mode"])

lm = init_default_learning_mode()

@router.post("/start")
def start_learning_mode(level: int = 1):
    return {"message": f"Learning mode started at level {level}"}

@router.post("/recommend")
def recommend():
    exercise = lm.recommend_next()
    return exercise.to_dict() if exercise else {"message": "No exercises found"}

@router.post("/complete")
def complete(exercise_title: str):
    for ex in lm.exercises:
        if ex.title == exercise_title:
            msg = lm.complete_exercise(ex)
            return {"message": msg}

    return {"error": "Exercise not found"}
