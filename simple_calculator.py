import math
def addition(a, b):
    """Add two numbers 'a' and 'b'."""
    return a + b

def subtraction(a, b):
    """Subtract number 'b' from 'a'."""
    return a - b

def multiplication(a, b):
    """Multiply two numbers 'a' and 'b'."""
    return a * b

def division(a, b):
    """Divide number 'a' by 'b'."""
    if b == 0:
        raise ValueError("Denominator cannot be zero.")
    else:
        return a / b

def power(a, b):
    """Raise 'a' to the power of 'b'."""
    return math.pow(a, b)

def square_root(a):
    """Calculate the square root of a number."""
    if a < 0:
        raise ValueError("Input must be a non-negative number.")
    else:
        return math.hypot(a, 0)
    
def logarithm(a, b=math.e):
    """Calculate the logarithm of a number to a specified base."""
    if a <= 0:
        raise ValueError("Input must be a positive number.")
    if b <= 1:
        raise ValueError("Base must be greater than 1.")
    return math.log(a, b)

def factorial(n):
    """Calculate the factorial of a non-negative integer 'n'."""
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")
    return math.factorial(n)

a = int(input("Enter the first number: "))

operation = input("Enter the operation (+, -, *, /, ^, sqrt, log, !): ")

b = int(input("Enter the second number: "))

#while operation not in ["+", "-", "*", "/", "^", "sqrt", "log", "!"]:
#    print("Invalid operation. Please try again.")
#    operation = input("Enter the operation (+, -, *, /, ^, sqrt, log, !): ")

while operation:
    if operation in ["+", "-", "*", "/", "^", "sqrt", "log", "!"]:
        break
    else:
        print("Invalid operation. Please try again.")
        operation = input("Enter the operation (+, -, *, /, ^, sqrt, log, !): ")
        
if operation == "+":
    print(f"The result of {a} + {b} is: {addition(a, b)}")
elif operation == "-":
    print(f"The result of {a} - {b} is: {subtraction(a, b)}")
elif operation == "*":
    print(f"The result of {a} * {b} is: {multiplication(a, b)}")
elif operation == "/":
    try:
        print(f"The result of {a} / {b} is: {division(a, b)}")
    except ValueError as e:
        print(e)
elif operation == "^":
    print(f"The result of {a} ^ {b} is: {power(a, b)}")
elif operation == "sqrt":
    try:
        print(f"The square root of {a} is: {square_root(a)}")
    except ValueError as e:
        print(e)
elif operation == "log":
    try:
        print(f"The logarithm of {a} to the base {b} is: {logarithm(a, b)}")
    except ValueError as e:
        print(e)
elif operation == "!":
    try:
        print(f"The factorial of {a} is: {factorial(a)}")
    except ValueError as e:
        print(e)
