from chatbot.memory import ConversationMemory
from chatbot.response_generator import get_response


def main():
    memory = ConversationMemory()
    print("Welcome to AI Chatbot!")

    while not memory.ended:
        user_message = input("You: ")
        print("Bot:", get_response(user_message, memory))


if __name__ == "__main__":
    main()
