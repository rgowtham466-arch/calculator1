This project is a command-line calculator built using Python.
It supports basic arithmetic operations and allows users to evaluate full mathematical expressions.
The application runs in a loop until the user chooses to exit.

Features

Adition, Subtraction, Multiplication, Division
 Modulus (%)
 Power (aⁿ)
 Full expression evaluation (e.g., 3+4*2)
 Input validation (handles invalid numbers and divide-by-zero)
 History of recent calculations
 Option to clear history
 Clean and user-friendly CLI menu

🛠 Technologies Used

Python 3

Vs code

Terminal / Command Prompt

Project Structure
TASK1/
│── calculator.py   # Main program
│── README.md        # Documentation

▶ How to Run

Install Python 3 (if not installed).

Open terminal in the project directory.

Run the script:

python3 calculator.py

 Usage

You will see a menu like this:

=== Calculator CLI ===
 1) Add (+)
 2) Subtract (-)
 3) Multiply (*)
 4) Divide (/)
 5) Modulus (%)
 6) Power (**)
 7) Evaluate full expression
 8) Show history
 9) Clear history
 0) Exit


Follow the on-screen instructions to perform calculations.

Example
Enter choice: 1
Enter first number: 10
Enter second number: 5
Result: 15

Error Handling

Division by zero

Invalid numeric inputs

Invalid characters in expressions

All errors display friendly messages without crashing the program.

 History Feature

Stores recent calculations

Maximum stored entries: 20

Options: View or Clear history

 Outcome

A clean and well-structured Python program demonstrating:

Functions

Loops

User input handling

Error handling

Expression evaluation
