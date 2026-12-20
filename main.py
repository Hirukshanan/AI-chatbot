print("Welcome to AI Chatbot!")

while True:
    user_message = input("You: ")

    if user_message.lower() == "exit":
        print("Bot: Goodbye!")
        break

    print("Bot:", user_message)