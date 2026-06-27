import math

# Store calculation history
history = []

def show_menu():
    print("\n" + "=" * 50)
    print("        ADVANCED CALCULATOR SYSTEM")
    print("=" * 50)
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Square Root")
    print("8. Percentage")
    print("9. View History")
    print("10. Exit")
    print("=" * 50)

def addition():
    a = float(input("Enter First Number: "))
    b = float(input("Enter Second Number: "))
    result = a + b
    operation = f"{a} + {b} = {result}"
    history.append(operation)
    print("Result:", result)

def subtraction():
    a = float(input("Enter First Number: "))
    b = float(input("Enter Second Number: "))
    result = a - b
    operation = f"{a} - {b} = {result}"
    history.append(operation)
    print("Result:", result)

def multiplication():
    a = float(input("Enter First Number: "))
    b = float(input("Enter Second Number: "))
    result = a * b
    operation = f"{a} * {b} = {result}"
    history.append(operation)
    print("Result:", result)

def division():
    a = float(input("Enter First Number: "))
    b = float(input("Enter Second Number: "))

    if b == 0:
        print("Error! Division by zero is not allowed.")
    else:
        result = a / b
        operation = f"{a} / {b} = {result}"
        history.append(operation)
        print("Result:", result)

def modulus():
    a = float(input("Enter First Number: "))
    b = float(input("Enter Second Number: "))
    result = a % b
    operation = f"{a} % {b} = {result}"
    history.append(operation)
    print("Result:", result)

def power():
    base = float(input("Enter Base Number: "))
    exponent = float(input("Enter Exponent: "))
    result = base ** exponent
    operation = f"{base}^{exponent} = {result}"
    history.append(operation)
    print("Result:", result)

def square_root():
    num = float(input("Enter Number: "))

    if num < 0:
        print("Cannot find square root of negative number.")
    else:
        result = math.sqrt(num)
        operation = f"√{num} = {result}"
        history.append(operation)
        print("Result:", result)

def percentage():
    total = float(input("Enter Total Value: "))
    obtained = float(input("Enter Obtained Value: "))

    result = (obtained / total) * 100
    operation = f"Percentage = {result}%"
    history.append(operation)
    print("Percentage:", round(result, 2), "%")

def view_history():
    print("\n===== CALCULATION HISTORY =====")

    if len(history) == 0:
        print("No calculations performed yet.")
    else:
        for i, record in enumerate(history, start=1):
            print(f"{i}. {record}")

while True:
    show_menu()

    choice = input("Enter Your Choice (1-10): ")

    if choice == "1":
        addition()

    elif choice == "2":
        subtraction()

    elif choice == "3":
        multiplication()

    elif choice == "4":
        division()

    elif choice == "5":
        modulus()

    elif choice == "6":
        power()

    elif choice == "7":
        square_root()

    elif choice == "8":
        percentage()

    elif choice == "9":
        view_history()

    elif choice == "10":
        print("\nThank You For Using Advanced Calculator!")
        break

    else:
        print("Invalid Choice! Please Try Again.")