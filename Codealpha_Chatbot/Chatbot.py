def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input == "hello" or user_input=="hi":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "what is your name":
        return "I am Py chatbot, How can I help you!!"    
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."

def main():
    print("Chatbot: Hello! Type something to chat or 'bye' to exit.")
    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print("Chatbot:", response)
        if user_input.lower() == "bye":
            break

if __name__ == "__main__":
    main()


