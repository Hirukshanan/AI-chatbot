from chatbot.response_generator import get_response


def main():
    print("Welcome to AI Chatbot!")

    while True:
        user_message = input("You: ")

        if user_message.lower().strip() in ("exit", "quit"):
            print("Bot: Goodbye!")
            break

        response = get_response(user_message)
        print("Bot:", response)


if __name__ == "__main__":
    main()
