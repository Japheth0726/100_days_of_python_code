def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1 / n2
    
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}
def calculator():
    while True:
        num1 = float(input("Enter the first number: "))
        
        while True:
            for symbol in operations:
                print(symbol)
            operations_symbol = input("Enter the operator: ")
            if operations_symbol not in operations:
                print("Invalid operator. Try Again.")
                continue
            while True:
                num2 = float(input("Enter the second number: "))
                if operations_symbol == "/" and num2 == 0:
                    print("Error: cannot divide by zero.")
                    print("Enter a valid number.")
                else:
                    break
            answer = operations[operations_symbol](num1, num2)
            print(f"{num1} {operations_symbol} {num2} = {answer}")
            while True:
                choice = input(
                    f"Type 'y' to continue with {answer}, "
                    f"Type 'n' to restart, "
                    f"Type 'q' to quit: "
                ).lower()
                if choice == 'y':
                    num1 = answer
                    break
                elif choice == 'n':
                    
                    break
                elif choice == 'q':
                    print("Goodbye. 👋")
                    return
                else:
                    print("Invalid choice. Try Again")
            if choice == 'n':
                break
calculator()