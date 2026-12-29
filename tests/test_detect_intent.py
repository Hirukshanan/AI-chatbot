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
        ("this", None),
        ("random message", None),
        ("", None),
    ],
)
def test_detect_intent(message, expected):
    assert detect_intent(message) == expected
