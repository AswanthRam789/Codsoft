def chatbot():
    print("Bot: Hello Dude! ")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input in ["bye", "exit", "quit"]:
            print("Bot: Goodbye!")
            break
        elif "hello" in user_input or "hi" in user_input:
            print("Bot: Hi, how can I help you?")
        elif "who are you" in user_input:
            print("Bot: I am a simple chatbot program.")
        elif "time" in user_input:
            from datetime import datetime
            print("Bot: Current time is", datetime.now().strftime("%H:%M:%S"))
        elif "how are you" in user_input:
            print("Bot: I am fine. What about you?")
        else:
            print("Bot: I don't understand that.")
            
if __name__ == "__main__":
    chatbot()
