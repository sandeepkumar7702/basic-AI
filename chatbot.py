def chatbot():
    print("================================")
    print("       WELCOME TO CHATBOT")
    print("================================")
    print("Type 'bye' to exit the chatbot.")

    while True:
        user_input = input("\nYou: ").lower().strip()

        if user_input in ["hello", "hi", "hey"]:
            print("Bot: Hi! How can I help you?")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user_input == "what is your name":
            print("Bot: I am a Python chatbot.")

        elif user_input == "who created you":
            print("Bot: I was created by a Python developer.")

        elif user_input == "help":
            print("Bot: You can say hello, ask how I am, or ask my name.")

        elif user_input in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! Have a nice day!")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

# Start the chatbot
chatbot()