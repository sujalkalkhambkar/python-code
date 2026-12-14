for i in range(5):  
    year = int(input("Enter the year:"))
    if year % 4 == 0 and year % 400 == 0:
        print("This a leap year")
    elif year % 100 == 0:
        print("This is not a leap year")
    else:
        print("This is not a leap year")       