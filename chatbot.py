import random
import datetime

# Dictionary of predefined replies
responses = {
    "hello": ["Hi there!", "Hello!", "Hey! How's it going?"],
    "hi": ["Hello!", "Hi", "Hey!"],
    "how are you": ["I'm doing great, thanks!", "I'm fine, how about you?", "All good here!"],
    "fine": ["That's awesome!", "Glad to hear that!", "Nice!"],
    "good": ["Great! Keep smiling ", "That's good to hear!"],
    "i am fine": ["That's awesome!", "Glad to hear that!"],
    "what is your name": ["I'm PyBot, your friendly chatbot.", "People call me PyBot "],
    "who are you": ["I'm just a chatbot made with Python.", "I'm your Python assistant "],
    "time": [f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}"],
    "date": [f"Today's date is {datetime.datetime.now().strftime('%Y-%m-%d')}"],
    "joke": [
        "Why don’t scientists trust atoms? Because they make up everything!",
        "Why was the math book sad? It had too many problems.",
        "What do you call fake spaghetti? An impasta!"],
    "bye": ["Goodbye! Have a great day", "See you later!", "Bye! Take care"],
}

def chatbot():
    print("Chatbot: Hi, I'm PyBot! Type 'bye' to exit.\n")
    
    while True:
        user_input = input("You: ").lower().strip()
        
        if user_input in responses:
            # Pick a random response from the list
            print("Chatbot:", random.choice(responses[user_input]))
            
            if user_input == "bye":
                break
        else:
            print("Chatbot: Sorry, I don't understand that. Try saying 'joke', 'time', or 'date'.")

# Run chatbot
chatbot()
