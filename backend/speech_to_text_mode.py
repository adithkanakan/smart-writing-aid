"""
speech_to_text_mode.py
Speech‑to‑Text Writing Mode for dysgraphic users.

Features:
- Convert speech to text
- Automatically correct grammar/spelling
- Provide gentle insights and encouragement
"""

from typing import Dict
from backend.models_inference.speech_to_text import transcribe_audio
from backend.models_inference.text_corrector import correct_text

class SpeechToTextMode:

    def __init__(self):
        pass

    def process_audio(self, audio_path: str) -> Dict:
        """
        Takes in an audio file path and returns:
        - raw_transcription
        - corrected_text
        - encouragement message
        """
        # 1. Convert speech → raw text
        raw_text = speech_to_text_model(audio_path)

        # 2. Correct grammar + spelling
        corrected = correct_text(raw_text)

        # 3. Encouragement
        encouragement = self._generate_encouragement(raw_text, corrected)

        return {
            "raw_transcription": raw_text,
            "corrected_text": corrected,
            "encouragement": encouragement
        }

    def _generate_encouragement(self, raw: str, corrected: str) -> str:
        """
        Gentle, positive insights based on user writing style
        """

        if len(raw.split()) < 3:
            return "Nice start! Say anything that comes to your mind — no pressure."
        if len(raw.split()) < 10:
            return "Great clarity! You are expressing your thoughts well."
        if raw == corrected:
            return "Amazing! Your speech is super clear today."
        return "Great job! I cleaned up the text a bit, but your ideas are strong."