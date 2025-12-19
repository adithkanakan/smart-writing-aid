# backend/routes/feedback_routes.py

from fastapi import APIRouter
from pydantic import BaseModel

from backend.models_inference.text_corrector import correct_text
from backend.writing_feedback.feedback_engine import generate_feedback

router = APIRouter(prefix="/feedback", tags=["Feedback"])


# ✅ THIS CLASS WAS MISSING
class FeedbackRequest(BaseModel):
    original_text: str


@router.post("/analyze")
def analyze(req: FeedbackRequest):
    corrected = correct_text(req.original_text)

    feedback = generate_feedback(
        original_text=req.original_text,
        corrected_text=corrected
    )

    return {
        "original_text": req.original_text,
        "corrected_text": corrected,
        "feedback": feedback
    }
