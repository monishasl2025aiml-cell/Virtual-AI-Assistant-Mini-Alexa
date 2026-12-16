# Basic calculator module

def calculate(expression):
    try:
        parts = expression.split()

        if len(parts) != 3:
            return "Invalid format. Example: calculate 10 + 5"

        num1 = float(parts[0])
        operator = parts[1]
        num2 = float(parts[2])

        if operator == "+":
            result = num1 + num2

        elif operator == "-":
            result = num1 - num2

        elif operator == "*":
            result = num1 * num2

        elif operator == "/":
            if num2 == 0:
                return "Cannot divide by zero."
            result = num1 / num2

        else:
            return "Invalid operator. Use +, -, * or /."

        return f"The result is {result:g}"

    except ValueError:
        return "Invalid input. Please enter valid numbers."