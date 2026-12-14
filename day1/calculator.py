for i in range(5):
    choice = input("Enter choice(+,-,*,/,%):")

    if choice == "+":
        a = int(input("Enter the number:"))
        b = int(input("Enter the number:"))
        sum = a + b
        print("Sum of numbers:",sum)
    elif choice == "-":
        a = int(input("Enter the number:"))
        b = int(input("Enter the number:"))
        sub = a - b
        print("Subtraction of numbers:",sub)
    elif choice == "*":
        a = int(input("Enter the number:"))
        b = int(input("Enter the number:"))
        mul = a * b
        print("Multiplication of numbers:",mul)
    elif choice == "/":
        a = int(input("Enter the number:"))
        b = int(input("Enter the number:"))
        div = a / b
        print("Division of numbers:",div)
    elif choice == "%":
        a = int(input("Enter the number:"))
        b = int(input("Enter the number:"))
        mod = a % b
        print("Division of numbers:",mod)    



    