# Simple CLI Calculator

A command-line calculator application built with Python that supports basic arithmetic operations.

## Features

- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)
- Input validation and error handling
- User-friendly menu interface
- Loop-based operation until user chooses to exit

## Requirements

- Python 3.12

## Installation

1. Clone or download the repository to your local machine.
2. Navigate to the project directory:
   ```
   cd c:\Users\RUTHVIK REDDY\Downloads\CLI_calculator
   ```

## Usage

Run the script from the terminal:

```
python calculator.py
```

### How to Use

1. The calculator displays a menu with operation options.
2. Enter your choice by selecting a number (1-5) or using the operation symbol (+, -, *, /).
3. Enter the first number when prompted.
4. Enter the second number when prompted.
5. The result is displayed.
6. Repeat steps 2-5 or select option 5 to exit.

### Quick Exit

At any prompt, you can type 'q', 'quit', or 'exit' to terminate the application.

## Error Handling

- Division by zero is prevented with an error message.
- Invalid numeric input prompts the user to enter a valid number.
- Invalid menu choices are caught and the user is prompted again.

## Example

```
Simple CLI Calculator
Choose an operation:
 1) Add (+)
 2) Subtract (-)
 3) Multiply (*)
 4) Divide (/)
 5) Exit

Enter choice (number or symbol): 1
Enter first number: 10
Enter second number: 5
Result: 10 + 5 = 15
```

## File Structure

```
CLI_calculator/
  calculator.py
  README.md
```
