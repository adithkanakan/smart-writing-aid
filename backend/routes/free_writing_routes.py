# backend/routes/free_writing_routes.py
from fastapi import APIRouter
from pydantic import BaseModel
from backend.free_writing_mode import FreeWritingMode

router = APIRouter(prefix="/free-writing", tags=["Free Writing"])
fwm = FreeWritingMode()

class FreeWriteRequest(BaseModel):
    text: str
    return_correction: bool = True  # whether the client wants the corrected text

@router.post("/add")
def add_entry(req: FreeWriteRequest):
    entry = fwm.add_entry(req.text)
    response = {"entry": entry}
    if req.return_correction:
        corrected = fwm.get_corrected_text(req.text)
        response["corrected"] = corrected
        # gentle insights
        insights = fwm.get_writing_insights(req.text, corrected)
        response["insights"] = insights["insights"]
    return response

@router.get("/entries")
def list_entries():
    return {"entries": fwm.list_entries()}

@router.post("/feedback")
def feedback(req: FreeWriteRequest):
    """
    Return only correction + insights without saving (useful if user doesn't want to store draft)
    """
    corrected = fwm.get_corrected_text(req.text)
    corrected = apply_confusion_fixes(corrected)
    insights = fwm.get_writing_insights(req.text, corrected)
    return {"corrected": corrected, "insights": insights["insights"]}
