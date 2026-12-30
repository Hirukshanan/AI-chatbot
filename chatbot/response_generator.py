import random

from .intent_detector import detect_intent
from .intents import INTENTS


def get_response(message):
    return response_for_intent(detect_intent(message))


def response_for_intent(intent):
    if intent is None:
        return "Sorry, I don't understand."

    return random.choice(INTENTS[intent]["responses"])
