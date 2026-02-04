# SoftBot 🤖

SoftBot is a lightweight, rule-based chatbot written in Python. It runs directly in your terminal and offers a variety of features including basic conversation, utilities, and entertainment options.

## Features ✨

- **Conversation**: Handles greetings, asks/remembers your name, and responds to mood inquiries.
- **Utilities**:
  - **Time & Date**: Instantly check the current time and date.
  - **Calculator**: A built-in mode for basic arithmetic operations (Add, Subtract, Multiply, Divide).
- **Entertainment**:
  - **Jokes**: Tells random programming-related jokes.
  - **Motivation**: Provides motivational quotes to keep you going.
- **History**: Keeps track of your recent chat history (last 15 messages).
- **Visuals**: Displays a cool ASCII art logo on startup.

## Prerequisites 📋

- Python 3.x installed on your system.
- No external libraries required! (Uses standard `datetime`, `random`, `time`, and `os` modules).

## How to Run 🚀

1.  **Clone or Download** this repository.
2.  Open your terminal or command prompt.
3.  Navigate to the folder containing `SoftBot.py`.
4.  Run the bot using Python:

    ```bash
    python SoftBot.py
    ```

## Usage 💡

Once the bot is running, you can interact with it by typing messages. Here are some commands to try:

- **Help**: Type `help`, `menu`, or `options` to see a list of available commands.
- **Greetings**: `hello`, `hi`, `hey`.
- **Identity**: `what is your name`, `my name is [Your Name]`.
- **Time/Date**: `what time is it`, `show me the date`.
- **Fun**: `tell me a joke`, `motivate me`.
- **Calculator**: Type `calculator` to enter math mode.
- **History**: Type `history` to view past conversation.
- **Exit**: Type `bye`, `goodbye`, `exit`, or `quit` to stop the bot.

## Example Interaction 💬

```text
You: hello
🤖 SoftBot: Hello! 😊 How can I help you?

You: tell me a joke
🤖 SoftBot: Why do Python programmers prefer dark mode? Because light attracts bugs! 😄

You: calculator
🤖 SoftBot: Welcome to Calculator Mode!
...
```

## Contributing 🤝

Feel free to modify the code! You can add new responses in the `chatbot_reply` function or create new features.

## License 📄

This project is open-source and free to use.
