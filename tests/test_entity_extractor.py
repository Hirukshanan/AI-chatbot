import pytest

from chatbot.entity_extractor import extract_name


@pytest.mark.parametrize(
    ("message", "name"),
    [
        ("  MY   NAME is   Anne-Marie   O'Neil! ", "Anne-Marie O'Neil"),
        ("My name is குமார்.", "குமார்"),
        ("My name is Zoë", "Zoë"),
        ("My name is", None),
        ("My name is 123", None),
        ("My name is Alex?", None),
        ("What is my name?", None),
        ("I think my name is Alex", None),
    ],
)
def test_extract_name(message, name):
    assert extract_name(message) == name
