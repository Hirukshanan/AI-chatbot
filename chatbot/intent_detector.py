import re

from .intents import INTENTS
from .preprocessing import clean_message


def detect_intent(message):
    """Return the intent with the longest matching phrase, or None."""
    message = clean_message(message)
    words = re.findall(r"\b\w+\b", message)
    # Match whole words so "hi" doesn't match inside "this".
    text = " " + " ".join(words) + " "

    best_intent = None
    longest_pattern = ""

    for intent_name, intent_data in INTENTS.items():
        for pattern in intent_data["patterns"]:
            if f" {pattern} " in text and len(pattern) > len(longest_pattern):
                best_intent = intent_name
                longest_pattern = pattern

    return best_intent
