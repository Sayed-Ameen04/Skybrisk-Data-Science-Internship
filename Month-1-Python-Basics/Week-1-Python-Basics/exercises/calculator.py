# simple calculator

while True:
    a = float(input("first number: "))
    op = input("operator (+ - * /): ")
    b = float(input("second number: "))

    if op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/":
        if b == 0:
            print("cant divide by zero")
        else:
            print(a / b)
    else:
        print("invalid operator")

    again = input("another one? (y/n): ")
    if again != "y":
        break