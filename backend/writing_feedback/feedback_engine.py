from .writing_metrics import analyze_text
from .encouragement_generator import generate_encouragement

def generate_feedback(original_text: str, corrected_text: str):
    metrics = analyze_text(original_text, corrected_text)
    encouragement = generate_encouragement(metrics)

    return {
        "metrics": metrics,
        "encouragement": encouragement
    }
