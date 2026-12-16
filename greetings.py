# Greeting and name capture module

def get_user_name():
    print("Hello! I am Mini Alexa.")
    name = input("What is your name? ")
    return name


def build_greeting(name):
    print("Nice to meet you,", name + "!")
    print("Welcome to Mini Alexa.")