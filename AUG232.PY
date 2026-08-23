#create a simple chatbot using python that can respond to basic greetings and answer 5 basic questions also use Exception handling
def simple_chatbot():
    knowledge_base = {
        "what is your name": "I am a simple Python chatbot created to assist you!",
        "how are you": "I'm just a computer program, but I'm functioning perfectly!",
        "what can you do": "I can respond to greetings and answer 5 basic questions about myself.",
        "what day is today": "I don't have a live calendar linked, but I know it's a great day to code!",
        "how do i exit": "You can type 'bye', 'exit', or 'quit' at any time to leave our chat."
    }

    print("🤖 Chatbot: Hello! I am your virtual assistant. Type 'bye' to exit.")
    print("🤖 Chatbot: You can ask me things like 'What is your name?' or 'How are you?'\n")

    while True:
        try:
            user_input = input("You: ").strip().lower()

            if user_input in ["bye", "exit", "quit"]:
                print("🤖 Chatbot: Goodbye! Have a wonderful day ahead!")
                break

            elif user_input in ["hello", "hi", "hey", "greetings"]:
                print("🤖 Chatbot: Hello there! How can I help you today?")

            elif user_input in knowledge_base:
                print(f"🤖 Chatbot: {knowledge_base[user_input]}")

            else:
                print("🤖 Chatbot: I'm sorry, I don't understand that question. Try asking one of my 5 basic questions!")

        except Exception as e:
            print(f"\n🤖 Chatbot: An unexpected error occurred: {e}. Let's keep chatting!")
            break

if __name__ == "__main__":
    simple_chatbot()