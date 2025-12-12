from typing import Dict, List
import difflib


def _tokenize(text: str) -> List[str]:
    # Simple word-level tokenization
    return text.strip().split()


def _char_diff(a: str, b: str) -> Dict[str, int]:
    """
    Compare two words character-by-character and estimate:
    - omissions (missing chars)
    - repetitions (extra repeated chars)
    - substitutions (wrong chars)
    """
    sm = difflib.SequenceMatcher(a=a, b=b)
    omissions = 0
    repetitions = 0
    substitutions = 0

    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "delete":
            # something in 'a' not in 'b' → likely extra or redundant
            # we treat as repetition/extra char
            repetitions += (i2 - i1)
        elif tag == "insert":
            # something in 'b' not in 'a' → likely missing/omitted in original
            omissions += (j2 - j1)
        elif tag == "replace":
            # mismatch in characters
            substitutions += max(i2 - i1, j2 - j1)

    return {
        "omissions": omissions,
        "repetitions": repetitions,
        "substitutions": substitutions,
    }


def profile_dysgraphia_errors(original: str, corrected: str) -> Dict[str, float]:
    """
    Given original and corrected text, estimate dysgraphia-relevant patterns:
    - spelling/phonetic errors (word changes)
    - letter omissions
    - letter repetitions
    - spacing issues
    - other (likely grammar/style)
    Returns a dict with counts and normalized ratios.
    """

    orig_tokens = _tokenize(original)
    corr_tokens = _tokenize(corrected)

    # Align words using SequenceMatcher at word level
    sm = difflib.SequenceMatcher(a=orig_tokens, b=corr_tokens)
    spelling_changes = 0
    spacing_issues = 0
    total_words = max(len(orig_tokens), 1)

    total_omissions = 0
    total_repetitions = 0
    total_substitutions = 0

    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        elif tag in ("replace",):
            # words changed → likely spelling/grammar/word choice
            for k in range(max(i2 - i1, j2 - j1)):
                if i1 + k < len(orig_tokens) and j1 + k < len(corr_tokens):
                    o_word = orig_tokens[i1 + k]
                    c_word = corr_tokens[j1 + k]
                    char_stats = _char_diff(o_word, c_word)
                    total_omissions += char_stats["omissions"]
                    total_repetitions += char_stats["repetitions"]
                    total_substitutions += char_stats["substitutions"]
                    spelling_changes += 1
        elif tag == "delete" or tag == "insert":
            # Likely spacing issues (merged/split words, missing spaces)
            spacing_issues += (i2 - i1) + (j2 - j1)

    # "Other" bucket = substitutions not explained as omissions/repetitions, rough grammar bucket
    other_issues = max(total_substitutions - (total_omissions + total_repetitions), 0)

    # Normalized ratios (per word) for easier interpretation
    return {
        "total_words": total_words,
        "spelling_changes": spelling_changes,
        "letter_omissions": total_omissions,
        "letter_repetitions": total_repetitions,
        "spacing_issues": spacing_issues,
        "other_issues": other_issues,
        "spelling_per_word": round(spelling_changes / total_words, 3),
        "omissions_per_word": round(total_omissions / total_words, 3),
        "repetitions_per_word": round(total_repetitions / total_words, 3),
        "spacing_per_word": round(spacing_issues / total_words, 3),
    }
