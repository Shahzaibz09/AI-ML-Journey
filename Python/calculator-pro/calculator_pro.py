"""
===========================================================
Project : Calculator Pro
Author  : Shahzaib Zahid
Version : 1.0
===========================================================

Description:
A command-line calculator demonstrating:
- Functions
- Loops
- Error Handling
- Input Validation
- Modular Programming

===========================================================
"""

import math


# ----------------------------
# Display Menu
# ----------------------------
def display_menu():
    print("\n" + "=" * 50)
    print("             CALCULATOR PRO")
    print("=" * 50)
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Percentage")
    print("8. Modulus")
    print("9. Exit")
    print("=" * 50)


# ----------------------------
# Get Number Input
# ----------------------------
def get_number(message):
    while True:
        try:
            number = float(input(message))
            return number
        except ValueError:
            print("❌ Invalid input! Please enter a numeric value.")


# ----------------------------
# Mathematical Functions
# ----------------------------
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "❌ Division by zero is not allowed."
    return a / b


def power(a, b):
    return a ** b


def square_root(a):
    if a < 0:
        return "❌ Cannot calculate the square root of a negative number."
    return math.sqrt(a)


def percentage(a, b):
    if b == 0:
        return "❌ Cannot calculate percentage with denominator zero."
    return (a / b) * 100


def modulus(a, b):
    if b == 0:
        return "❌ Modulus by zero is not allowed."
    return a % b


# ----------------------------
# Main Program
# ----------------------------
def main():

    while True:

        display_menu()

        choice = input("Select an option (1-9): ")

        if choice == "1":
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            print("Result =", add(a, b))

        elif choice == "2":
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            print("Result =", subtract(a, b))

        elif choice == "3":
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            print("Result =", multiply(a, b))

        elif choice == "4":
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            print("Result =", divide(a, b))

        elif choice == "5":
            a = get_number("Enter base: ")
            b = get_number("Enter exponent: ")
            print("Result =", power(a, b))

        elif choice == "6":
            a = get_number("Enter number: ")
            print("Result =", square_root(a))

        elif choice == "7":
            a = get_number("Enter obtained value: ")
            b = get_number("Enter total value: ")
            print("Result =", percentage(a, b), "%")

        elif choice == "8":
            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")
            print("Result =", modulus(a, b))

        elif choice == "9":
            print("\nThank you for using Calculator Pro.")
            print("Goodbye!")
            break

        else:
            print("❌ Invalid choice! Please select between 1 and 9.")


# ----------------------------
# Entry Point
# ----------------------------
if __name__ == "__main__":
    main()