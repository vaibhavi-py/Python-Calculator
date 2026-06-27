# Project to create calculator 

# We will use while loop to ask user input and perform calculations.

while True :
    print("\n-------CALCULATOR--------")
    print("1) Addition (+)")
    print("2) Suctraction (-)")
    print("3) Multiplication (*)")
    print("4) Division (/)")
    print("5) Exponential (**)")
    print("6) Modulus (%)")
    print("7) Exit ")

    choice = input("Enter your choice (1-7) : ")

    if choice == "7":
        print("Calculator Closed !")
        break 

    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Invalid Choice !")
        continue

    num1 = int(input("Enter First Number : "))
    num2 = int(input("Enter Second Number : "))

    if choice == "1":
        print("Result =", num1 + num2)

    elif choice == "2":
        print("Result =", num1 - num2)

    elif choice == "3":
        print("Result =", num1 * num2)

    elif choice == "4":
        if num2 != 0 :
            print("Result =", num1 / num2)
        else : 
            print("Division by zero is not allowed")

    elif choice == "5":
        print("Result =", num1 ** num2)
    
    elif choice == "6":
        print("Result =", num1 % num2)
    else:
        print("Invalid Choice.")



