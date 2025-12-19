# backend/writing_feedback/schemas.py
from pydantic import BaseModel

class FeedbackRequest(BaseModel):
    original_text: str
