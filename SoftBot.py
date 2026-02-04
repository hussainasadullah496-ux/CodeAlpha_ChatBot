import datetime
import random
import time
import os

# GLOBAL DATA
bot_name = "SoftBot"
user_name = ""
chat_history = []

# COLORS
GREEN = "\033[92m"
RESET = "\033[0m"

# LOGO FUNCTION
def display_softbot_logo():
    """Display animated SoftBot logo"""
    
    def clear_screen():
        """Clear the console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    # Final logo
    final_logo = """
    \033[96m
    ╔═══════════════════════════════════════════════════════╗
    ║                                                       ║
    ║     ███████╗ ██████╗ ███████╗████████╗                ║
    ║     ██╔════╝██╔═══██╗██╔════╝╚══██╔══╝                ║
    ║     ███████╗██║   ██║█████╗     ██║                   ║
    ║     ╚════██║██║   ██║██╔══╝     ██║                   ║
    ║     ███████║╚██████╔╝██║        ██║                   ║
    ║     ╚══════╝ ╚═════╝ ╚═╝        ╚═╝                   ║
    ║                                                       ║
    ║     ██████╗  ██████╗ ████████╗                        ║
    ║     ██╔══██╗██╔═══██╗╚══██╔══╝                        ║
    ║     ██████╔╝██║   ██║   ██║                           ║
    ║     ██╔══██╗██║   ██║   ██║                           ║
    ║     ██████╔╝╚██████╔╝   ██║                           ║
    ║     ╚═════╝  ╚═════╝    ╚═╝                           ║
    ║                                                       ║
    ║          🤖 Version 1.0 | Ready to Serve! 🤖         ║
    ║                                                       ║
    ╚═══════════════════════════════════════════════════════╝
    \033[0m
    """
    print(final_logo)
    print("\n" + "="*60)


# UTILITY FUNCTIONS
def add_to_history(sender, message):
    chat_history.append(f"{sender}: {message}")


def show_history():
    if len(chat_history) == 0:
        return "No chat history yet."

    history_text = "\n".join(chat_history[-15:])  # last 15 messages
    return history_text


def get_time():
    now = datetime.datetime.now()
    return now.strftime("%I:%M %p")


def get_date():
    now = datetime.datetime.now()
    return now.strftime("%d %B %Y")


# FUN FUNCTIONS 
def tell_joke():
    jokes = [
        "Why don't programmers like nature? Too many bugs! 🐛",
        "Why did the computer go to the doctor? Because it caught a virus! 🤒",
        "Why do Python programmers prefer dark mode? Because light attracts bugs! 😄",
        "Why was the math book sad? Because it had too many problems. 📘"
    ]
    return random.choice(jokes)


def motivation():
    quotes = [
        "Keep going. You're improving every day 💪",
        "Success comes from consistency, not luck 🔥",
        "Small progress is still progress 🌱",
        "Don't stop until you're proud 😤"
    ]
    return random.choice(quotes)



# CALCULATOR FUNCTION
def calculator():
    print(f"{GREEN}🤖 {bot_name}: Welcome to Calculator Mode!{RESET}")
    print("Type: add / sub / mul / div")
    print("Type 'back' to return.\n")

    while True:
        operation = input("Operation: ").lower().strip()

        if operation == "back":
            return "Leaving calculator mode."

        if operation not in ["add", "sub", "mul", "div"]:
            print("Invalid operation. Try: add, sub, mul, div")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if operation == "add":
                result = num1 + num2
            elif operation == "sub":
                result = num1 - num2
            elif operation == "mul":
                result = num1 * num2
            elif operation == "div":
                if num2 == 0:
                    print("Cannot divide by zero!")
                    continue
                result = num1 / num2

            print(f"{GREEN}Result = {result}{RESET}\n")

        except ValueError:
            print("Please enter valid numbers.\n")



# MAIN CHATBOT RESPONSE LOGIC
def chatbot_reply(user_input):
    global user_name

    text = user_input.lower().strip()

    # Greetings
    if text in ["hello", "hi", "hey", "assalam o alaikum", "salam"]:
        return f"Hello {user_name if user_name else ''}! 😊 How can I help you?"

    # Asking bot name
    elif "your name" in text or "who are you" in text:
        return f"My name is {bot_name}. I'm a rule-based chatbot 🤖"

    # Asking user name
    elif "my name is" in text:
        user_name = user_input.split("is")[-1].strip().title()
        return f"Nice to meet you, {user_name}! 😄"

    elif text in ["what is my name", "do you know my name"]:
        if user_name:
            return f"Yes! Your name is {user_name} 😊"
        else:
            return "I don't know yet. Tell me by typing: My name is ____"

    # How are you
    elif "how are you" in text:
        return "I'm fine, thanks! 😄 How are you?"

    # User feelings
    elif text in ["i am fine", "fine", "good", "i am good", "i'm good"]:
        return "Great! 😃 What would you like to do today?"

    elif "sad" in text or "depressed" in text or "upset" in text:
        return "I'm sorry you're feeling that way 😔 Want a motivational quote?"

    elif "happy" in text or "great" in text:
        return "Nice! 😄 Your mood is good today!"

    # Time & Date
    elif "time" in text:
        return f"The current time is {get_time()} ⏰"

    elif "date" in text or "day" in text:
        return f"Today's date is {get_date()} 📅"

    # Joke
    elif "joke" in text:
        return tell_joke()

    # Motivation
    elif "motivate" in text or "quote" in text or "motivation" in text:
        return motivation()

    # Calculator
    elif "calculator" in text or "calculate" in text:
        return calculator()

    # Help menu
    elif text in ["help", "menu", "options"]:
        return (
            "Here are some things you can try:\n"
            "1) hello / hi\n"
            "2) how are you\n"
            "3) tell me a joke\n"
            "4) motivate me\n"
            "5) time / date\n"
            "6) calculator\n"
            "7) history\n"
            "8) bye"
        )

    # Chat history
    elif "history" in text:
        return show_history()

    # Bye
    elif text in ["bye", "goodbye", "exit", "quit"]:
        return f"Goodbye {user_name if user_name else ''}! 👋"

    # Default
    else:
        return "I didn't understand that. Type 'help' to see options."


# RUN CHATBOT
def run_chatbot():
    # Display logo first
    display_softbot_logo()
    
    print(f"{GREEN}🤖 {bot_name}: Hello! I'm {bot_name}.{RESET}")
    print("Type 'help' to see options.")
    print("Type 'bye' to exit.\n")

    while True:
        user = input("You: ")

        add_to_history("You", user)

        reply = chatbot_reply(user)

        add_to_history(bot_name, reply)

        print(f"{GREEN}🤖 {bot_name}: {reply}{RESET}\n")

        if user.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
            break


if __name__ == "__main__":
    run_chatbot()