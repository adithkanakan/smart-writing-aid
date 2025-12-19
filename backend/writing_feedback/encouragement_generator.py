def generate_encouragement(metrics: dict):
    if metrics["word_count"] > 30:
        return "You shared your ideas confidently. Keep writing freely!"
    elif metrics["word_count"] > 10:
        return "Nice effort! Your thoughts are coming together well."
    else:
        return "Good start. Writing gets easier the more you practice."
