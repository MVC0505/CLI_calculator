import sys

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def get_number(prompt):
    while True:
        s = input(prompt).strip()
        if s.lower() in ("q", "quit", "exit"):
            print("Exiting.")
            sys.exit(0)
        try:
            return float(s)
        except ValueError:
            print("Invalid number. Enter a numeric value or 'q' to quit.")

def main():
    menu = (
        "\nSimple CLI Calculator\n"
        "Choose an operation:\n"
        " 1) Add (+)\n"
        " 2) Subtract (-)\n"
        " 3) Multiply (*)\n"
        " 4) Divide (/)\n"
        " 5) Exit\n"
    )
    ops = {
        "1": ("+", add),
        "2": ("-", subtract),
        "3": ("*", multiply),
        "4": ("/", divide),
        "+": ("+", add),
        "-": ("-", subtract),
        "*": ("*", multiply),
        "/": ("/", divide),
        "5": ("exit", None),
        "q": ("exit", None),
        "quit": ("exit", None),
        "exit": ("exit", None),
    }

    while True:
        print(menu)
        choice = input("Enter choice (number or symbol): ").strip().lower()
        if choice in ops:
            symbol, func = ops[choice]
            if symbol == "exit":
                print("Goodbye.")
                break
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            try:
                result = func(a, b)
            except ZeroDivisionError as e:
                print("Error:", e)
            else:
                # Print integer values without trailing .0 when possible
                def fmt(x):
                    return int(x) if x == int(x) else x
                print(f"Result: {fmt(a)} {symbol} {fmt(b)} = {fmt(result)}")
        else:
            print("Invalid choice. Please select 1-5 or + - * / (or 'q' to quit).")

if __name__ == "__main__":
    main()
