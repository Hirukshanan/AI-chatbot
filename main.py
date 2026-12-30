from chatbot.intent_detector import detect_intent
from chatbot.response_generator import response_for_intent


def main():
    print("Welcome to AI Chatbot!")

    while True:
        user_message = input("You: ")
        intent = detect_intent(user_message)
        print("Bot:", response_for_intent(intent))

        if intent == "goodbye":
            break


if __name__ == "__main__":
    main()
