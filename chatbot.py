import datetime
import random

print("========================================")
print("      Welcome to Smart Chatbot")
print("========================================")
print("Type 'bye' anytime to exit the chat.\n")

# Random responses
greetings_response = [
    "Hello! Nice to meet you.",
    "Hi there! How can I help you?",
    "Hey! Welcome."
]

how_are_you_response = [
    "I'm doing great!",
    "Awesome! Thanks for asking.",
    "I'm fine and ready to chat."
]

# Chat loop
while True:

    # User input
    user_input = input("You: ").lower().strip()

    # Greeting responses
    if user_input in ["hello", "hi", "hey"]:
        print("Bot:", random.choice(greetings_response))

    # Bot introduction
    elif user_input in ["who are you", "what is your name"]:
        print("Bot: I am an AI rule-based chatbot created using Python.")

    # How are you
    elif user_input == "how are you":
        print("Bot:", random.choice(how_are_you_response))
     # Asking about internship
    elif user_input == "what are you doing":
        print("Bot: I'm helping with the CODSOFT internship project.")

    # Asking time-related casual question
    elif user_input == "good morning":
        print("Bot: Good morning! Have a productive day ahead.")

    elif user_input == "good afternoon":
        print("Bot: Good afternoon! Hope your day is going well.")

    elif user_input == "good evening":
        print("Bot: Good evening! How was your day?")
    

    # Time feature
    elif user_input == "what is the time now":
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print("Bot: Current time is", current_time)

    # Date feature
    elif user_input == "date":
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's date is", current_date)

    # Python question
    elif user_input == "what is python":
        print("Bot: Python is a powerful programming language used for AI, web development, automation, and data science.")

    # AI question
    elif user_input == "what is ai":
        print("Bot: Artificial Intelligence is the ability of machines to simulate human intelligence.")

    # Chatbot purpose
    elif user_input == "what can you do":
        print("Bot: I can answer simple questions, tell time/date, and chat with you.")

    # Motivation
    elif user_input == "motivate me":
        print("Bot: You’ve survived every difficult day so far, and that proves you’re stronger than you think. Keep going — the effort you make today is building the future you want.")

    # Calculator feature
    elif user_input.startswith("add"):
        try:
            numbers = user_input.split()
            num1 = int(numbers[1])
            num2 = int(numbers[2])
            print("Bot: Sum =", num1 + num2)
        except:
            print("Bot: Please use format -> add 5 10")

    # Thank you response
    elif user_input in ["thanks", "thank you"]:
        print("Bot: You're welcome!")

    # Help command
    elif user_input == "help":
        print("Bot: You can try asking greetings, AI questions, or simple chatbot questions.")

    # Exit chatbot
    elif user_input == "bye":
        print("Bot: Goodbye! Have a great day.")
        break

    # Empty input
    elif user_input == "":
        print("Bot: Please type something.")

    # Default response
    else:
        print("Bot: Sorry, I don't understand that.")