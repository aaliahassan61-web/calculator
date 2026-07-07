def calculator():
    print("Calculator")
    print("Choose operation:")
    print("Addition")
    print("Subtraction")
    print("Multiplication")
    print("Division")
 
    num1 = float(input("Enter fisrt number:"))
    operator = input("Enter operator:")
    num2 = float(input("Enter second number:"))

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/": 
        result = num1 / num2
    else:
        result = "Invalid operator"
    
    print(f"Result:{num1} {operator} {num2} = {result}")

calculator()   