INTENTS = {
    "greeting": {
        "patterns": ["hi", "hello", "hey"],
        "responses": [
            "Hello!",
            "Hi there!",
            "Hey! How can I help you?",
        ],
    },
    "wellbeing": {
        "patterns": ["how are you", "how are things", "how is it going"],
        "responses": [
            "I'm doing well!",
            "I'm great, thanks!",
        ],
    },
    "goodbye": {
        "patterns": ["bye", "goodbye", "see you later", "exit", "quit"],
        "exact_match": True,
        "responses": ["Goodbye!"],
    },
}
