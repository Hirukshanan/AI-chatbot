import random
import re


INTENTS = {
    "greeting": {
        "patterns": ["hi", "hello", "hey"],
        "responses": [
            "Hello!",
            "Hi there!",
            "Hey! How can I help you?"
        ]
    },
    "wellbeing": {
        "patterns": ["how are you", "how are things", "how is it going"],
        "responses": [
            "I'm doing well!",
            "I'm great, thanks!"
        ]
    }
}


def clean_message(message):
    message = message.lower().strip()
    message = message.rstrip("!?.")
    message = " ".join(message.split())

    return message


def detect_intent(message):
    message = clean_message(message)
    words = re.findall(r"\b\w+\b", message)
    text = " " + " ".join(words) + " "

    best_intent = None
    longest_pattern = ""

    for intent_name, intent_data in INTENTS.items():
        for pattern in intent_data["patterns"]:
            if f" {pattern} " in text and len(pattern) > len(longest_pattern):
                best_intent = intent_name
                longest_pattern = pattern

    return best_intent


def get_response(message):
    intent = detect_intent(message)
    if intent is None:
        return "Sorry, I don't understand."

    return random.choice(INTENTS[intent]["responses"])


if __name__ == "__main__":
    print("Welcome to AI Chatbot!")

    while True:
        user_message = input("You: ")

        if user_message.lower().strip() in ("exit", "quit"):
            print("Bot: Goodbye!")
            break

        response = get_response(user_message)
        print("Bot:", response)
