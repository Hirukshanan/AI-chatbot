GREETING = "Hello! How can I help you?"
RESPONSES = {
    "hi": GREETING,
    "hello": GREETING,
    "hey": GREETING,
    "how are you": "I am doing well!",
}


def clean_message(message):
    message = message.lower().strip()
    message = message.rstrip("!?.")
    message = " ".join(message.split())

    return message


def get_response(message):
    message = clean_message(message)
    return RESPONSES.get(message, "Sorry, I don't understand.")


print("Welcome to AI Chatbot!")

while True:
    user_message = input("You: ")

    if user_message.lower().strip() in ("exit", "quit"):
        print("Bot: Goodbye!")
        break

    response = get_response(user_message)
    print("Bot:", response)
