# backend/free_writing_mode.py
"""
Free Writing Mode for WriteMate
- store free-writing entries
- optionally return corrected text (uses existing text_corrector)
- provide gentle writing insights for encouragement
"""

from typing import Dict, List
import datetime
from backend.models_inference.text_corrector import correct_text
from backend.models_inference.error_profiler import profile_dysgraphia_errors
CONFUSION_FIXES = {
    "rite": "write",
    "riteing": "writing",
    "riteing": "writing",
    "riteed": "wrote",
}
class WritingEntry:
    def __init__(self, text: str):
        self.text = text
        self.created_at = datetime.datetime.now()

    def to_dict(self) -> Dict:
        return {"text": self.text, "created_at": str(self.created_at)}

class FreeWritingMode:
    def __init__(self):
        # in-memory store (replace with DB later if desired)
        self.entries: List[WritingEntry] = []

    def add_entry(self, text: str) -> Dict:
        entry = WritingEntry(text)
        self.entries.append(entry)
        return entry.to_dict()

    def list_entries(self) -> List[Dict]:
        return [e.to_dict() for e in self.entries]

    def get_corrected_text(self, text: str) -> str:
        # Uses your existing transformer-based correct_text function
        try:
            corrected = correct_text(text)
        except Exception:
            # fail-safe: return original if model fails
            corrected = text
        return corrected
    def apply_confusion_fixes(text: str) -> str:
        words = text.split()
        fixed = []
        for w in words:
            lw = w.lower()
            if lw in CONFUSION_FIXES:
                corrected = CONFUSION_FIXES[lw]
                # Preserve capitalization
                if w[0].isupper():
                    corrected = corrected.capitalize()
                fixed.append(corrected)
            else:
                fixed.append(w)
        return " ".join(fixed)

    def get_writing_insights(self, original: str, corrected: str) -> Dict:
        """
        Build gentle insights:
         - show a short positive summary
         - show 2-3 concrete encouraging tips based on profiler output
        """
        profile = profile_dysgraphia_errors(original, corrected)
        errors = profile.get("errors", []) if isinstance(profile, dict) else []
        insights = {"summary": "", "tips": []}

        # Positive summary (always encouraging)
        insights["summary"] = "Nice effort — you got ideas down! Here are a few friendly tips to help you grow."

        # Count substitutions / insertions / deletions if present
        subs = sum(1 for e in errors if e.get("type") == "substitution")
        ins = sum(1 for e in errors if e.get("type") == "insertion")
        dels = sum(1 for e in errors if e.get("type") == "deletion")

        # gentle tips (order from most to least frequent)
        if subs > 0:
            insights["tips"].append(f"I noticed {subs} word corrections — try reading aloud slowly to match sounds to spelling.")
        if dels > 0:
            insights["tips"].append(f"There were {dels} missing words — try short, clear sentences (one idea per sentence).")
        if ins > 0:
            insights["tips"].append(f"There were {ins} places where words were added — check spacing and take your time between words.")

        if not insights["tips"]:
            insights["tips"].append("Great! Try writing for 3–5 minutes and see how you feel — there's always room to explore.")

        # Add a gentle encouragement based on length/fluency
        word_count = max(1, len(original.split()))
        if word_count > 20:
            insights["tips"].append("Nice flow — you're able to write longer pieces. Break into short paragraphs to keep clarity.")
        else:
            insights["tips"].append("Short and sweet is great — keep practicing a little each day!")

        return {"profile": profile, "insights": insights}
