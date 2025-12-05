from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
from spellchecker import SpellChecker

# Model that does both grammar and spelling correction
MODEL_NAME = "vennify/t5-base-grammar-correction"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

# Initialize spell checker
spell = SpellChecker()

def correct_text(input_text: str) -> str:
    # Step 1: Spell check BEFORE grammar correction
    words = input_text.split()
    corrected_words = []
    for w in words:
        # If the word is misspelled, correction() returns the most likely word
        correct = spell.correction(w)
        corrected_words.append(correct if correct else w)

    # Join corrected words back into a sentence
    spell_fixed_sentence = " ".join(corrected_words)

    # Step 2: Grammar correction using the model
    encoded = tokenizer(
        [spell_fixed_sentence],
        padding=True,
        truncation=True,
        return_tensors="pt"
    )

    outputs = model.generate(
        input_ids=encoded["input_ids"],
        attention_mask=encoded["attention_mask"],
        max_new_tokens=64,
        num_beams=4,
        early_stopping=True,
    )

    corrected_sentence = tokenizer.batch_decode(outputs, skip_special_tokens=True)[0]

    return corrected_sentence.strip()
