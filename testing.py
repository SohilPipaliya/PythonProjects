def calculator():
    # Get first number
    num1 = float(input("Enter first number: "))

    # Get operation
    op = input("Enter operation (+, -, *, /): ")

    # Get second number
    num2 = float(input("Enter second number: "))

    # Perform calculation
    if op == '+':
        result = num1 + num2
    elif op == '-':
        result = num1 - num2
    elif op == '*':
        result = num1 * num2
    elif op == '/':
        if num2 != 0:
            result = num1 / num2
        else:
            print("Error: Cannot divide by zero")
            return
    else:
        print("Error: Invalid operation")
        return

    # Output result
    print(f"Result: {result}")

# Run the calculator
calculator()
