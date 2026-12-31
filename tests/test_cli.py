import pytest

from main import main


@pytest.mark.parametrize("farewell", ["bye!", "Goodbye", "see you later", "exit", " QUIT "])
def test_farewell_ends_chat(farewell, monkeypatch, capsys):
    messages = iter(["how do I say goodbye?", farewell])
    monkeypatch.setattr("builtins.input", lambda prompt: next(messages))

    main()

    assert capsys.readouterr().out.splitlines() == [
        "Welcome to AI Chatbot!",
        "Bot: Sorry, I don't understand.",
        "Bot: Goodbye!",
    ]


def test_name_is_remembered_only_for_one_chat(monkeypatch, capsys):
    messages = iter(
        [
            "My name is Hirukshanan",
            "What is my name?",
            "Hello",
            "Goodbye",
            "What is my name?",
            "quit",
        ]
    )
    monkeypatch.setattr("builtins.input", lambda prompt: next(messages))

    main()
    main()

    assert capsys.readouterr().out.splitlines() == [
        "Welcome to AI Chatbot!",
        "Bot: Nice to meet you, Hirukshanan!",
        "Bot: Your name is Hirukshanan.",
        "Bot: Hello, Hirukshanan!",
        "Bot: Goodbye, Hirukshanan!",
        "Welcome to AI Chatbot!",
        "Bot: I don't know your name yet. Try 'My name is Alex'.",
        "Bot: Goodbye!",
    ]
