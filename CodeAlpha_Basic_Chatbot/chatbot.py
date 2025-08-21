"""
Basic Chatbot (Task 4 — CodeAlpha)
- Rule-based chatbot with predefined replies
- Demonstrates if-elif, functions, loops, input/output
"""

def chatbot():
    print("🤖 Chatbot is online! (type 'bye' to quit)\n")

    while True:
        user_input = input("You: ").strip().lower()

        # Simple rule-based responses
        if user_input in ["hello", "hi", "hey"]:
            print("Bot: Hi! How can I help you?")
        elif user_input in ["how are you", "how are you?"]:
            print("Bot: I'm fine, thanks! How about you?")
        elif user_input in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! Have a great day!")
            break
        elif user_input == "":
            print("Bot: Please say something!")
        else:
            print("Bot: Sorry, I don’t understand that.")

if __name__ == "__main__":
    chatbot()
