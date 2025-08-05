
def simple_calculator():
    print("Simple Calculator")
    print("Operations available: +, -, *, /")
    
    try:
        # Get user input with validation
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        operation = input("Enter the operation (+, -, *, /): ").strip()
        
        # Perform the calculation
        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                print("Error: Division by zero is not allowed!")
                return
            result = num1 / num2
        else:
            print("Error: Invalid operation! Please use +, -, *, or /")
            return
        
        # Display the result - use integer if no decimal places
        if result.is_integer():
            result = int(result)
        print(f"\nResult: {num1} {operation} {num2} = {result}")
    
    except ValueError:
        print("Error: Please enter valid numbers!")

# Run the calculator
simple_calculator()
