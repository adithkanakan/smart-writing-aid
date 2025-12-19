def correct_text(input_text: str) -> str:
    words = input_text.split()
    corrected_words = []

    for w in words:
        suggestion = spell.correction(w)
        # ✅ Apply correction ONLY if it changes the word
        if suggestion and suggestion != w:
            corrected_words.append(suggestion)
        else:
            corrected_words.append(w)

    spell_fixed = " ".join(corrected_words)

    # 🔒 RULE: Skip grammar model for ≤ 3 words
    if len(words) <= 3:
        return spell_fixed.capitalize()

    # Grammar model for longer text
    encoded = tokenizer(
        [spell_fixed],
        padding=True,
        truncation=True,
        return_tensors="pt"
    )

    outputs = model.generate(
        input_ids=encoded["input_ids"],
        attention_mask=encoded["attention_mask"],
        max_new_tokens=32,
        num_beams=4,
        repetition_penalty=1.8,
        no_repeat_ngram_size=3,
        early_stopping=True,
    )

    return tokenizer.batch_decode(outputs, skip_special_tokens=True)[0].strip()
def correct_text(input_text: str) -> str:
    words = input_text.split()
    corrected_words = []

    for w in words:
        suggestion = spell.correction(w)
        # ✅ Apply correction ONLY if it changes the word
        if suggestion and suggestion != w:
            corrected_words.append(suggestion)
        else:
            corrected_words.append(w)

    spell_fixed = " ".join(corrected_words)

    # 🔒 RULE: Skip grammar model for ≤ 3 words
    if len(words) <= 3:
        return spell_fixed.capitalize()

    # Grammar model for longer text
    encoded = tokenizer(
        [spell_fixed],
        padding=True,
        truncation=True,
        return_tensors="pt"
    )

    outputs = model.generate(
        input_ids=encoded["input_ids"],
        attention_mask=encoded["attention_mask"],
        max_new_tokens=32,
        num_beams=4,
        repetition_penalty=1.8,
        no_repeat_ngram_size=3,
        early_stopping=True,
    )

    return tokenizer.batch_decode(outputs, skip_special_tokens=True)[0].strip()
