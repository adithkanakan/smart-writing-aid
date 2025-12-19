from fastapi import APIRouter, UploadFile, File
import os

from backend.models_inference.speech_to_text import transcribe_audio

router = APIRouter(
    prefix="/speech-to-text",
    tags=["Speech to Text"]
)


@router.post("/process")
async def process_speech(audio: UploadFile = File(...)):
    # Read uploaded audio
    contents = await audio.read()

    # Save temporarily
    audio_path = f"temp_{audio.filename}"
    with open(audio_path, "wb") as f:
        f.write(contents)

    try:
        # Call the transcription function
        result = transcribe_audio(audio_path)
    finally:
        # Always clean up temp file
        if os.path.exists(audio_path):
            os.remove(audio_path)

    return {
        "status": "success",
        "transcription": result
    }
