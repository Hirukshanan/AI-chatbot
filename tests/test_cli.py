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
