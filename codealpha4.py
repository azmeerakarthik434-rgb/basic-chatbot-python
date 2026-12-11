

def chatbot():
    print("================================")
    print("       WELCOME TO CHATBOT       ")
    print("================================")
    print("Chatbot: Hi! I am a simple chatbot.")
    print("Chatbot: You can talk to me.")
    print("Chatbot: Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input == "hello" or user_input == "hi":
            print("Chatbot: Hi!")

        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")

        elif user_input == "bye":
            print("Chatbot: Goodbye!")
            break

        else:
            print("Chatbot: Sorry, I don't understand that.")

    print("\nChatbot session ended. Thank you!")


chatbot()
