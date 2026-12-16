# Entertainment module

import random

# Motivational quotes
QUOTES = [
    "Believe in yourself.",
    "Small steps lead to big achievements.",
    "Every mistake is an opportunity to learn.",
    "Dream big and work hard.",
    "Progress is more important than perfection."
]

# Funny jokes
JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why was the computer cold? It left its Windows open!",
    "Why did the computer visit the doctor? It had a virus!",
    "Why was the math book sad? It had too many problems!",
    "Why do Java developers wear glasses? Because they don't C#!"
]

# Interesting facts
FACTS = [
    "An octopus has three hearts.",
    "Python was created by Guido van Rossum.",
    "The Sun is a star.",
    "Light travels faster than sound.",
    "Venus takes longer to rotate once than to orbit the Sun."
]


def get_random_quote():
    return random.choice(QUOTES)


def get_random_joke():
    return random.choice(JOKES)


def get_random_fact():
    return random.choice(FACTS)