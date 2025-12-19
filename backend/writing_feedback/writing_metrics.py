def analyze_text(original: str, corrected: str):
    word_count = len(original.split())
    sentence_count = len([s for s in original.split(".") if s.strip()])

    style = "expressive" if word_count > 25 else "concise"

    return {
        "word_count": word_count,
        "sentence_count": sentence_count,
        "writing_style": style,
        "focus": "ideas over accuracy",
        "confidence_level": "growing"
    }
