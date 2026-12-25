print("Simple Calculator (type q to quit)")

number1 = float(input("\nEnter the first number: "))

operation = input("Choose an operation (+, -, *, /): ")
number2 = float(input("Enter the second number: "))

if operation == "+":
    print("Result:", number1 + number2)
elif operation == "-":
    print("Result:", number1 - number2)
elif operation == "*":
    print("Result:", number1 * number2)
elif operation == "/":
    if number2 ==  0:
        print("You cannot divide by zero.")
    else:
        print("Result:", number1 / number2)
else:
    print("Invalid operation.")
