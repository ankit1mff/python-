# Simple Python Calculator
def calculate():
    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))
        if operator == '+': print(f"Result: {num1 + num2}")
        elif operator == '-': print(f"Result: {num1 - num2}")
        elif operator == '*': print(f"Result: {num1 * num2}")
        elif operator == '/': print(f"Result: {num1 / num2}" if num2 != 0 else "Error: Div by 0")
        else: print("Invalid operator!")
    except ValueError: print("Error: Invalid number")
calculate()
