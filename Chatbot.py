

"""
Simple Chatbot - Basic Version
"""

print("\n SIMPLE CHATBOT ")
print("Type 'bye' to exit\n")

while True:
    # Get user input
    user_input = input("You: ").lower()
    
    # Check for goodbye
    if user_input in ["bye", "goodbye", "exit"]:
        print("Bot: Goodbye! 👋")
        break
    
    # Predefined responses
    elif user_input in ["hello", "hi", "hey"]:
        print("Bot: Hello! How are you?")
    
    elif user_input in ["how are you", "how r u"]:
        print("Bot: I'm fine, thanks for asking!")
    
    elif user_input in ["what is your name", "who are you"]:
        print("Bot: I'm a Python chatbot!")
    
    elif user_input in ["i love you", "you are nice"]:
        print("Bot: Thank you! You're nice too!")
    
    elif user_input in ["joke", "tell me a joke"]:
        print("Bot: Why did the Python programmer break up? Because he wanted more space! 😄")
    
    else:
        print("Bot: I don't understand. Can you say something else?")