import random

from .intent_detector import detect_intent
from .intents import INTENTS


def get_response(message):
    intent = detect_intent(message)
    if intent is None:
        return "Sorry, I don't understand."

    return random.choice(INTENTS[intent]["responses"])
