import pytest

from chatbot.preprocessing import clean_message


@pytest.mark.parametrize(
    ("message", "expected"),
    [
        ("HeLLo", "hello"),
        ("  hello  ", "hello"),
        ("how   are\tyou", "how are you"),
        ("hello?!.", "hello"),
        ("hello! how are you?", "hello! how are you"),
        ("  HOW   are you?!  ", "how are you"),
        ("", ""),
        ("   ", ""),
        ("!!!", ""),
    ],
)
def test_clean_message(message, expected):
    assert clean_message(message) == expected
