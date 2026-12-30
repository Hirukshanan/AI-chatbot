import pytest

from chatbot.intents import INTENTS
from chatbot.response_generator import get_response


@pytest.mark.parametrize(
    ("message", "intent"),
    [
        ("Hello!", "greeting"),
        ("Hey, how are you?", "wellbeing"),
        ("bye!", "goodbye"),
    ],
)
def test_response_matches_intent(message, intent):
    assert get_response(message) in INTENTS[intent]["responses"]


def test_unknown_message_returns_fallback():
    assert get_response("this") == "Sorry, I don't understand."
