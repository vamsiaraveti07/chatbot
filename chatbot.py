def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I assist you today?"
    elif "your name" in user_input:
        return "I'm your assistant chatbot. You can call me Buddy!"
    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking. How can I help you?"
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a nice day!"
    elif "thank you" in user_input or "thanks" in user_input:
        return "You're welcome! 😊"
    elif "what can you do" in user_input:
        return "I can answer basic questions, respond politely, and translate messages!"
    elif "time" in user_input:
        from datetime import datetime
        return "Current time is: " + datetime.now().strftime("%I:%M %p")
    elif "date" in user_input:
        from datetime import datetime
        return "Today's date is: " + datetime.now().strftime("%B %d, %Y")
    elif "help" in user_input:
        return "Sure! You can ask me things like 'What is your name?', 'Tell me the time', or say 'bye' to end."
    elif "joke" in user_input:
        return "Why don’t scientists trust atoms? Because they make up everything! 😄"
    elif "weather" in user_input:
        return "I can't check live weather now, but it's always sunny when you're around!"
    else:
        return "I'm not sure I understand that yet. Try rephrasing or ask something else!"


if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("Bot: Goodbye!")
            break
        response = chatbot_response(user_input)
        print("Bot:", response)
