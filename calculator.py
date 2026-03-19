def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    if n2 == 0:
        return "Cannot divide by zero"
    else:
        return n1 / n2
    
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def calculator():
    num1 = float(input("Enter your first number: "))
    should_accumulate = True
    while should_accumulate:
        for symbol in operations:
            print(symbol)
        operation_symbol = input("Enter the operation you wish to perform: ")
        num2 = float(input("Enter your second number: "))
        answer = operations[operation_symbol](num1, num2)
        print(f"{num1} {operation_symbol} {num2} = {answer}")
        choice = input(f"Type 'y' to continue with {answer}, 'n' to start a new calculation: ").lower()
        if choice == "y":
            num1 = answer
        else:
            print("\n" * 20)
            calculator()
calculator()