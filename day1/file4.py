number1 = int(input("Enter the number:"))
number2 = int(input("Enter the number:"))
number3 = int(input("Enter the number:"))
if number1 > number2 and number3 < number1:
    print("number1 is bigger")
elif number2 > number1 and number3 < number2:
    print("number2 is bigger")
    
elif number3 > number2 and number1 < number3:
    print("number3 is bigger")
else:
    print("All are same")    

        
