from fastapi import FastAPI
from pydantic import BaseModel
from backend.models_inference.text_corrector import correct_text
from fastapi import UploadFile, File
from backend.models_inference.htr import ocr_image
from backend.models_inference.handwriting_quality import compute_handwriting_score


app = FastAPI(title="Smart Writing Aid API")


@app.get("/")
def root():
    return {"message": "Smart Writing Aid API is running"}


class TextRequest(BaseModel):
    text: str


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


