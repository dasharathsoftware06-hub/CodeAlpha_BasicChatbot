# Basic Chatbot
# CodeAlpha Python Programming Internship

print("=" * 45)
print("🤖 WELCOME TO BASIC CHATBOT")
print("=" * 45)

print("\nHello! I am your Python chatbot.")
print("You can type 'help' to see what I can do.")
print("Type 'bye' to end the conversation.\n")

while True:
    user_input = input("You: ").lower().strip()

    # Greetings
    if user_input in ["hello", "hi", "hii", "hey"]:
        print("Bot: Hello! Nice to meet you! 😊")

    # How are you
    elif user_input in ["how are you", "how are u"]:
        print("Bot: I'm doing great! Thanks for asking. 😄")

    # Bot name
    elif user_input in [
        "what is your name",
        "your name",
        "name"
    ]:
        print("Bot: I'm a Basic Chatbot created using Python! 🤖")

    # Help command
    elif user_input in ["help", "what can you do"]:
        print("\nBot: I can respond to these commands:")
        print("- hello / hi / hii / hey")
        print("- how are you")
        print("- name")
        print("- help")
        print("- thanks")
        print("- bye")

    # Thank you
    elif user_input in ["thank you", "thanks", "thankyou"]:
        print("Bot: You're welcome! 😄")

    # Exit chatbot
    elif user_input in ["bye", "goodbye"]:
        print("Bot: Goodbye! Have a great day! 👋")
        break

    # Unknown input
    else:
        print("Bot: Sorry, I don't understand that. Type 'help' for options.")