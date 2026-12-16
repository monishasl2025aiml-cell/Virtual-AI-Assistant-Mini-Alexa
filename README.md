# Virtual AI Assistant (Mini Alexa)

## Project Overview

Virtual AI Assistant (Mini Alexa) is an offline, console-based
Python application developed as part of my Artificial Intelligence
internship at InternMo.

The assistant uses rule-based logic to recognize user commands,
perform everyday tasks and demonstrate foundational Artificial
Intelligence, Machine Learning and Deep Learning concepts.

## Developer Details

- Name: Monisha SL
- Institution: Rajalakshmi Engineering College
- Department: Artificial Intelligence and Machine Learning
- Internship: InternMo
- Project: 01
- Project Code: AI-INT-P1-VAA
- Difficulty Level: Beginner

## Project Objectives

- Develop an interactive text-based virtual assistant.
- Apply Python fundamentals to a practical application.
- Understand rule-based artificial intelligence.
- Demonstrate foundational ML and DL concepts.
- Implement modular programming and exception handling.

## Features

- Personalized greetings and session memory
- Current date and time retrieval
- Basic arithmetic calculator
- Motivational quote generator
- Random joke generator
- Random fact generator
- Number guessing game
- Rule-based activity recommendation
- Simplified perceptron demonstration
- Interactive help menu
- Invalid input handling
- Graceful program termination

## Technologies Used

- Python 3
- Visual Studio Code
- Git
- GitHub

### Python Standard Library Modules

- datetime
- random
- math

## Project Structure

    Virtual-AI-Assistant-Mini-Alexa/
    |-- main.py
    |-- greetings.py
    |-- datetime_utils.py
    |-- calculator.py
    |-- content.py
    |-- game.py
    |-- ai_concepts.py
    |-- help_menu.py
    |-- README.md
    |-- test_cases.md
    |-- .gitignore

## System Workflow

    User Input
        |
        v
    Command Normalization
        |
        v
    Rule-Based Command Recognition
        |
        v
    Execute Relevant Function
        |
        v
    Display Assistant Response

## Available Commands

| Command | Description |
|---------|-------------|
| hello | Greet the assistant |
| date | Display current date |
| time | Display current time |
| calculate 10 + 5 | Perform arithmetic |
| quote | Generate a motivational quote |
| joke | Generate a random joke |
| fact | Display an interesting fact |
| game | Play number guessing game |
| recommend | Get activity recommendation |
| perceptron | Demonstrate an artificial neuron |
| help | Display available commands |
| exit | Close the assistant |

## AI, ML and DL Concepts

### Artificial Intelligence

The assistant uses predefined rules, keyword matching and
conditional statements to identify commands and generate
appropriate responses.

### Machine Learning

The activity recommendation feature demonstrates a simplified
classification analogy by categorizing the current hour into
morning, afternoon, evening or night.

### Deep Learning

The perceptron demonstration illustrates inputs, fixed weights,
bias, weighted sum and a step activation function.

No actual machine learning or deep learning model is trained.

## How to Run

1. Download or clone this repository.
2. Open the project folder in Visual Studio Code.
3. Ensure Python 3 is installed.
4. Open the terminal.
5. Execute the following command:

```bash
python main.py
```

6. Enter your name and start interacting with Mini Alexa.
7. Type help to view supported commands.

No external Python packages or internet connection are required
to run the application.

## Sample Output

    Hello! I am Mini Alexa.
    What is your name? Monisha
    Nice to meet you, Monisha!

    You: calculate 10 + 5
    Assistant: The result is 15

    You: exit
    Assistant: Goodbye, Monisha!

## Testing

The application is designed to be tested using valid and invalid
commands, arithmetic operations, exception handling, game logic
and AI concept demonstrations.

## Limitations

- Text-based interaction only.
- Uses predefined rules instead of trained AI models.
- Does not support voice recognition.
- Session information is not stored permanently.
- Calculator expressions require spaces around the operator.

## Learning Outcomes

- Python programming fundamentals
- Modular software development
- Rule-based artificial intelligence
- Command recognition
- Exception handling
- Artificial neuron fundamentals
- Software testing and documentation

## Conclusion

This project demonstrates how foundational Python and Artificial
Intelligence concepts can be applied to develop an interactive,
offline virtual assistant using a modular software architecture.