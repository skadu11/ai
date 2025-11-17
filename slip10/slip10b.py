import random

class SimpleChatbot:
    def __init__(self):
        self.responses = {
            "greeting": [
                "Hello! How can I assist you today?",
                "Hi there! What can I do for you?",
                "Greetings! How can I help you?"
            ],
            "goodbye": [
                "Goodbye! Have a great day!",
                "See you later!",
                "Take care!"
            ],
            "thank_you": [
                "You're welcome!",
                "No problem!",
                "Glad to help!"
            ],
            "how_are_you": [
                "I'm just a program, but thanks for asking!",
                "Doing well, how about you?",
                "I'm here to assist you!"
            ],
            "default": [
                "I'm sorry, I don't understand that.",
                "Could you please rephrase?",
                "I'm not sure how to respond to that."
            ]
        }

    def respond(self, user_input):
        user_input = user_input.lower()

        if "hello" in user_input or "hi" in user_input:
            return random.choice(self.responses["greeting"])
        elif "bye" in user_input or "goodbye" in user_input:
            return random.choice(self.responses["goodbye"])
        elif "thank" in user_input:
            return random.choice(self.responses["thank_you"])
        elif "how are you" in user_input:
            return random.choice(self.responses["how_are_you"])
        else:
            return random.choice(self.responses["default"])

def main():
    chatbot = SimpleChatbot()
    print("Welcome to the Simple Chatbot! Type 'exit' to end the conversation.")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Chatbot: Goodbye!")
            break
        
        response = chatbot.respond(user_input)
        print(f"Chatbot: {response}")

if __name__ == "__main__":
    main()

