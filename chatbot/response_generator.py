import random

from .entity_extractor import extract_name
from .intent_detector import detect_intent
from .intents import INTENTS
from .memory import ConversationMemory


def get_response(message: str, memory: ConversationMemory | None = None) -> str:
    """Pass the same memory for each turn of a conversation."""
    if memory is None:
        memory = ConversationMemory()

    intent = detect_intent(message)
    if intent == "set_name":
        name = extract_name(message)
        if not name:
            return response_for_intent(intent)
        memory.name = name
    elif intent == "goodbye":
        memory.ended = True

    return response_for_intent(intent, memory.name)


def response_for_intent(intent, name=None):
    if intent is None:
        return "Sorry, I don't understand."

    data = INTENTS[intent]
    if name and "named_response" in data:
        return data["named_response"].format(name=name)
    return random.choice(data["responses"])
