def calculator ():
    num1 = float(input("Enter first number:"))
    num2 = float(input("Enter second number:"))
    op = input("Choose operations(+,-,*,/):")

    if op =="+":
        print("Result:", num1 + num2)
    elif op =="-":
        print("Result:", num1 - num2)
    elif op =="*":
        print("Result:", num1 * num2)
    elif op =="+":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot devide by zero")
    else:
        print("Invalid operation")

def string_tool():
    text = input("Enter a string:")

    print("Uppercase:",text.upper())
    print("Lowercase:",text.lower())
    print("Length:", len(text))
    print("Reversed:", text[::-1])

while True:
    print("\n--- Python Utility Toolkit ---")
    print("1. Calculator")
    print("2. String Tool")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        calculator()
    elif choice == "2":
        string_tool()
    elif choice == "3":
        print("Exiting...")
        break
    else:
        print("Invalid choice")