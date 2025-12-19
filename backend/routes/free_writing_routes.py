# backend/routes/free_writing_routes.py

from fastapi import APIRouter
from pydantic import BaseModel

from backend.free_writing_mode import FreeWritingMode
from backend.writing_feedback.feedback_engine import generate_feedback
from backend.models_inference.text_corrector import correct_text  

router = APIRouter(prefix="/free-writing", tags=["Free Writing"])
fwm = FreeWritingMode()


class FreeWriteRequest(BaseModel):
    text: str
    return_correction: bool = True


@router.post("/add")
def add_entry(req: FreeWriteRequest):
    entry = fwm.add_entry(req.text)
    response = {"entry": entry}

    if req.return_correction:
        corrected = fwm.get_corrected_text(req.text)
        response["corrected"] = corrected

        insights = fwm.get_writing_insights(req.text, corrected)
        response["insights"] = insights

    return response


@router.get("/entries")
def list_entries():
    return {"entries": fwm.list_entries()}


@router.post("/feedback")
def feedback_only(req: FreeWriteRequest):
    """
    Return correction + feedback without saving the entry
    """
    corrected = fwm.get_corrected_text(req.text)
   

    feedback = generate_feedback(
        original_text=req.text,
        corrected_text=corrected
    )

    return {
        "corrected": corrected,
        "insights": feedback["metrics"],
        "encouragement": feedback["encouragement"]
    }
