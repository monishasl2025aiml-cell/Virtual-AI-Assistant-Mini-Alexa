# Virtual AI Assistant (Mini Alexa)
# Main program

from greetings import get_user_name, build_greeting
from datetime_utils import get_current_date, get_current_time
from calculator import calculate
from content import get_random_quote, get_random_joke, get_random_fact
from game import play_guessing_game
from ai_concepts import recommend_activity, perceptron_demo
from help_menu import print_help

def main():

    print("====================================")
    print("   MINI ALEXA - VIRTUAL ASSISTANT")
    print("====================================")

    user_name = get_user_name().strip()

    if not user_name:
        user_name = "Guest"

    build_greeting(user_name)

    print("Type 'help' to see what I can do.")

    # Rule-based command processing
    while True:

        command = input("\nYou: ").strip().lower()

        if command == "date":
            print("Assistant: Today's date is",
                  get_current_date())

        elif command == "time":
            print("Assistant: Current time is",
                  get_current_time())

        elif command in ["hi", "hello", "hey"]:
            print("Assistant: Hello,", user_name + "!")

        elif command == "calculate" or command.startswith("calculate "):
            expression = command[len("calculate"):].strip()
            print("Assistant:", calculate(expression))

        elif command == "quote":
            print("Assistant:", get_random_quote())

        elif command == "joke":
            print("Assistant:", get_random_joke())

        elif command == "fact":
            print("Assistant:", get_random_fact())

        elif command == "game":
            play_guessing_game()

        elif command == "recommend":
            print("Assistant:", recommend_activity())

        elif command == "perceptron":
            perceptron_demo()

        elif command == "help":
            print_help()

        elif command in ["exit", "quit", "bye"]:
            print("Assistant: Goodbye,", user_name + "!")
            print("Have a great day.")
            break

        else:
            print("Assistant: I didn't understand that.")
            print("Type 'help' to see available commands.")

# Program entry point
if __name__ == "__main__":

    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\nAssistant: Session ended. Goodbye!")