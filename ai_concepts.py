# AI, ML and DL concept demonstration module

from datetime import datetime
import math


# Rule-based AI recommendation
def recommend_activity():

    hour = datetime.now().hour

    if 5 <= hour < 12:
        return "Good morning! Have breakfast and plan your day."

    elif 12 <= hour < 17:
        return "Good afternoon! Have lunch and focus on your tasks."

    elif 17 <= hour < 21:
        return "Good evening! Take a walk and relax."

    else:
        return "It's nighttime! Get some rest."


# Simplified perceptron demonstration
def perceptron_demo():

    print("\n--- PERCEPTRON DEMONSTRATION ---")

    # Fixed weights and bias
    w1 = 0.5
    w2 = 0.3
    w3 = 0.2
    bias = -1

    try:
        x1 = float(input("Enter input 1: "))
        x2 = float(input("Enter input 2: "))
        x3 = float(input("Enter input 3: "))

        if not all(math.isfinite(x) for x in [x1, x2, x3]):
            print("Please enter finite numeric values.")
            return

        # Weighted sum
        weighted_sum = (x1 * w1) + (x2 * w2) + (x3 * w3) + bias

        # Step activation function
        if weighted_sum > 0:
            output = 1
        else:
            output = 0

        print("\nInputs:", x1, x2, x3)
        print("Weights:", w1, w2, w3)
        print("Bias:", bias)
        print(f"Weighted sum: {weighted_sum:.4f}")
        print("Final output:", output)

        if output == 1:
            print("The neuron is activated.")
        else:
            print("The neuron is not activated.")

    except ValueError:
        print("Invalid input. Please enter numeric values.")