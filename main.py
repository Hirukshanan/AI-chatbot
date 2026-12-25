import random
import re


GREETINGS = [
    "Hello! How can I help you?",
    "Hi there! What's on your mind?",
    "Hey! What would you like to talk about?",
]

RESPONSES = {
    "hi": GREETINGS,
    "hello": GREETINGS,
    "hey": GREETINGS,
    "how are you": [
        "I am doing well!",
        "I'm great, thanks for asking!",
        "Doing well! How about you?",
    ],
}


def clean_message(message):
    message = message.lower().strip()
    message = message.rstrip("!?.")
    message = " ".join(message.split())

    return message


def get_response(message):
    message = clean_message(message)
    words = re.findall(r"\b\w+\b", message)
    text = " " + " ".join(words) + " "

    for key in sorted(RESPONSES, key=len, reverse=True):
        if f" {key} " in text:
            return random.choice(RESPONSES[key])

    return "Sorry, I don't understand."

print("Welcome to AI Chatbot!")

while True:
    user_message = input("You: ")

    if user_message.lower().strip() in ("exit", "quit"):
        print("Bot: Goodbye!")
        break

    response = get_response(user_message)
    print("Bot:", response)
