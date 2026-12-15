# Simple rule-based chatbot using pattern matching

print("Chatbot: Hello! Welcome to AI Chatbot.")
print("Type 'bye' to exit.")

while True:
    user = input("\nYou: ").lower().strip()

    if user == "":
        print("Bot: Please type something.")
    elif user == "bye" or user == "exit":
        print("Bot: Goodbye! Have a nice day.")
        break
    elif "hello" in user or "hi" in user.split():
        print("Bot: Hello! How can I help you?")
    elif "how are you" in user:
        print("Bot: I am fine. How can I help you?")
    elif "your name" in user or "who are you" in user:
        print("Bot: I am a simple AI chatbot.")
    elif "help" in user:
        print("Bot: You can say hello, ask my name, or ask how I am.")
    elif "thank" in user:
        print("Bot: You're welcome!")
    elif "weather" in user:
        print("Bot: I can't check the weather, but I hope it's nice!")
    else:
        print("Bot: Sorry, I do not understand.")