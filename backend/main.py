from fastapi import FastAPI
from pydantic import BaseModel
from backend.models_inference.text_corrector import correct_text
from fastapi import UploadFile, File
from backend.models_inference.htr import ocr_image
from backend.models_inference.handwriting_quality import compute_handwriting_score
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from backend.models_inference.text_corrector import correct_text
from backend.models_inference.htr import ocr_image
from backend.models_inference.handwriting_quality import compute_handwriting_score
from backend.models_inference.speech_to_text import transcribe_audio
from backend.models_inference.error_profiler import profile_dysgraphia_errors
from backend.routes.speech_to_text_routes import router as speech_to_text_router
from backend.routes.feedback_routes import router as feedback_router
from backend.routes.free_writing_routes import router as free_writing_router
from backend.routes.learning_mode_routes import router as learning_mode_router


app = FastAPI(title="Smart Writing Aid API")
app.include_router(feedback_router)
app.include_router(speech_to_text_router)
app.include_router(free_writing_router)
app.include_router(learning_mode_router)
@app.get("/")
def root():
    return {"message": "Smart Writing Aid API is running"}


class TextRequest(BaseModel):
    text: str

class ErrorProfileRequest(BaseModel):
    original: str


@app.post("/correct_text")
def correct_text_endpoint(req: TextRequest):
    corrected = correct_text(req.text)
    return {
        "original": req.text,
        "corrected": corrected
    }
@app.post("/handwriting_ocr")
async def handwriting_ocr(file: UploadFile = File(...)):
    image_bytes = await file.read()
    extracted_text = ocr_image(image_bytes)
    return {"extracted_text": extracted_text}
@app.post("/handwriting_score")
async def handwriting_score(file: UploadFile = File(...)):
    image_bytes = await file.read()
    result = compute_handwriting_score(image_bytes)
    return result
@app.post("/speech_to_text")
async def speech_to_text(file: UploadFile = File(...)):
    audio_bytes = await file.read()
    result = transcribe_audio(audio_bytes)
    return result

@app.post("/error_profile")
def error_profile_endpoint(req: ErrorProfileRequest):
    # 1) Generate corrected text using the existing correct_text function
    corrected_text = correct_text(req.original)

    # 2) Run the dysgraphia profiler on original vs corrected
    profile = profile_dysgraphia_errors(req.original, corrected_text)

    # 3) Return both corrected text and the profile
    return {
        "original": req.original,
        "corrected": corrected_text,
        "profile": profile
    }

