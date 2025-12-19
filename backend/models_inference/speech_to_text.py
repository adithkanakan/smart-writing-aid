

import whisper
import tempfile
from io import BytesIO
import os
os.environ["PATH"] += os.pathsep + r"C:\Users\bijin\Downloads\ffmpeg-8.0.1-essentials_build\ffmpeg-8.0.1-essentials_build\bin"
# Load Whisper model only once (tiny = fastest)
model = whisper.load_model("tiny")

def transcribe_audio(audio_bytes: bytes):
    try:
        # Save uploaded bytes to a temporary WAV/MP3 file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_file:
            temp_file.write(audio_bytes)
            temp_path = temp_file.name

        # Run Whisper transcription
        result = model.transcribe(temp_path)

        return {
            "transcription": result.get("text", "").strip()
        }

    except Exception as e:
        return {"error": str(e)}
