import pytest

from chatbot.intent_detector import detect_intent


@pytest.mark.parametrize(
    ("message", "expected"),
    [
        ("hello", "greeting"),
        ("HELLO", "greeting"),
        ("hey!", "greeting"),
        ("how are you?", "wellbeing"),
        ("hello how are you", "wellbeing"),
        ("bye", "goodbye"),
        ("  GOODBYE!  ", "goodbye"),
        ("see   you later.", "goodbye"),
        ("how do I say goodbye?", None),
        ("hey, don't quit", "greeting"),
        ("My name is Hi", "set_name"),
        ("What is my name?", "ask_name"),
        ("What's my name?", "ask_name"),
        ("Do you remember my name?", "ask_name"),
        ("My name isn't Alex", None),
        ("this", None),
        ("random message", None),
        ("", None),
    ],
)
def test_detect_intent(message, expected):
    assert detect_intent(message) == expected
