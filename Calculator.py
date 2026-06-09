# Simple Calculator
# DevOps Bootcamp - Day 2 Practice

import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b


# New Feature: Power
def power(a, b):
    return a ** b


# New Feature: Square Root
def square_root(a):
    if a < 0:
        return "Error: Cannot calculate square root of a negative number"
    return math.sqrt(a)


# New Feature: Factorial
def factorial(a):
    if a < 0:
        return "Error: Factorial is not defined for negative numbers"

    if a != int(a):
        return "Error: Factorial is only defined for integers"

    return math.factorial(int(a))


def main():
    print("=== Simple Calculator ===")
    print("Supported Operators:")
    print("+  Addition")
    print("-  Subtraction")
    print("*  Multiplication")
    print("/  Division")
    print("^  Power")
    print("sqrt  Square Root")
    print("!  Factorial")

    operator = input("Enter operator (+, -, *, /, ^, sqrt, !): ")

    if operator == "sqrt":
        num = float(input("Enter number: "))
        result = square_root(num)

    elif operator == "!":
        num = float(input("Enter number: "))
        result = factorial(num)

    else:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if operator == "+":
            result = add(num1, num2)
        elif operator == "-":
            result = subtract(num1, num2)
        elif operator == "*":
            result = multiply(num1, num2)
        elif operator == "/":
            result = divide(num1, num2)
        elif operator == "^":
            result = power(num1, num2)
        else:
            result = "Invalid Operator"

    print(f"Result: {result}")


if __name__ == "__main__":
    main()