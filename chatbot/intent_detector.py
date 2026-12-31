import re

from .intents import INTENTS
from .preprocessing import clean_message


def detect_intent(message):
    """Check introductions and exact matches before choosing the longest phrase."""
    message = clean_message(message)
    words = re.findall(r"\b\w+\b", message)
    # Match whole words so "hi" doesn't match inside "this".
    text = " " + " ".join(words) + " "

    best_intent = None
    longest_pattern = ""

    for intent_name, intent_data in INTENTS.items():
        if "prefix" in intent_data:
            if intent_data["prefix"].match(message):
                return intent_name
            continue

        # A question like "how do I say goodbye?" should keep the chat open.
        if intent_data.get("exact_match"):
            if message in intent_data["patterns"]:
                return intent_name
            continue

        for pattern in intent_data["patterns"]:
            if f" {pattern} " in text and len(pattern) > len(longest_pattern):
                best_intent = intent_name
                longest_pattern = pattern

    return best_intent
