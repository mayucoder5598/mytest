"""Simple calculator application for testing."""

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def percentage(a, b):
    """Calculate a percent of b."""
    return (a * b) / 100


def get_number(prompt):
    while True:
        value = input(prompt)
        try:
            return float(value)
        except ValueError:
            print("Invalid number. Please enter a valid numeric value.")


def main():
    print("Simple Calculator")
    print("Available operations: +, -, *, /, %")
    print("Percentage operation: a % b = a percent of b")

    a = get_number("Enter first number: ")
    b = get_number("Enter second number: ")
    op = input("Enter operation (+, -, *, /, %): ").strip()

    try:
        if op == "+":
            result = add(a, b)
        elif op == "-":
            result = subtract(a, b)
        elif op == "*":
            result = multiply(a, b)
        elif op == "/":
            result = divide(a, b)
        elif op == "%":
            result = percentage(a, b)
        else:
            print("Unsupported operation.")
            return

        print(f"Result: {result}")
    except ValueError as err:
        print(f"Error: {err}")


if __name__ == "__main__":
    main()
