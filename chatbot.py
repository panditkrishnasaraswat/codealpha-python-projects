# Task 4: Basic Chatbot

print("Hello! I am your basic chatbot. Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "bye":
        print("Chatbot: Goodbye! Have a great day!")
        break
    elif "hello" in user_input or "hi" in user_input:
        print("Chatbot: Hello! How can I help you today?")
    elif "how are you" in user_input:
        print("Chatbot: I'm just a program, but I'm doing great! How about you?")
    elif "your name" in user_input:
        print("Chatbot: My name is ChatBot 1.0, nice to meet you!")
    elif "time" in user_input:
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"Chatbot: Current time is {current_time}")
    elif "date" in user_input:
        from datetime import datetime
        current_date = datetime.now().strftime("%Y-%m-%d")
        print(f"Chatbot: Today's date is {current_date}")
    else:
        print("Chatbot: I'm not sure how to respond to that.")
