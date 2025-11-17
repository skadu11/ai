Q.2  Write a Python program to implement Simple Chatbot.

import random
def get_response(user_input):
    responses = {
        "hello": "Hi there! How can I help you?",
        "how are you": "I'm just a computer program, but I'm doing well. Thanks for asking!",
        "bye": "Goodbye! Have a great day!",
        "default": "I'm not sure how to respond. Can you ask me something else?"
    }

    user_input_lower = user_input.lower()

    if user_input_lower in responses:
        return responses[user_input_lower]
    else:
        return responses["default"]

def main():
    print("Simple Chatbot: Hello! Type 'bye' to exit.")

    while True:
        user_input = input("You: ")
        if user_input.lower() == 'bye':
            print("Simple Chatbot: Goodbye!")
            break

        response = get_response(user_input)
        print("Simple Chatbot:", response)

if __name__ == "__main__":
    main()
