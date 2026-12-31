from chatbot.memory import ConversationMemory
from chatbot.response_generator import get_response


def test_new_introduction_updates_name():
    memory = ConversationMemory()
    get_response("My name is Alex", memory)
    get_response("My name is Sam", memory)
    assert get_response("What's my name?", memory) == "Your name is Sam."


def test_invalid_introduction_preserves_previous_name():
    memory = ConversationMemory()
    get_response("My name is Alex", memory)
    reply = get_response("My name is ...", memory)
    assert reply == "Please use a name like 'My name is Alex'."
    assert get_response("Hello!", memory) == "Hello, Alex!"


def test_sessions_are_independent():
    first = ConversationMemory()
    second = ConversationMemory()
    get_response("My name is Alex", first)
    get_response("My name is Sam", second)
    assert get_response("bye", first) == "Goodbye, Alex!"
    assert first.ended
    assert not second.ended
    assert get_response("hello", second) == "Hello, Sam!"


def test_calls_without_memory_are_independent():
    get_response("My name is Alex")
    assert get_response("What is my name?").startswith("I don't know your name yet.")
