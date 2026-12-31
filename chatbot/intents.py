from .entity_extractor import NAME_INTRO


INTENTS = {
    "set_name": {
        "prefix": NAME_INTRO,
        "responses": ["Please use a name like 'My name is Alex'."],
        "named_response": "Nice to meet you, {name}!",
    },
    "greeting": {
        "patterns": ["hi", "hello", "hey"],
        "named_response": "Hello, {name}!",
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
        "named_response": "Goodbye, {name}!",
    },
    "ask_name": {
        "patterns": ["what is my name", "what's my name", "do you remember my name"],
        "exact_match": True,
        "responses": ["I don't know your name yet. Try 'My name is Alex'."],
        "named_response": "Your name is {name}.",
    },
}
