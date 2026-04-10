while True:
   
    number1 = int(input("Enter First Number: "))
    number2 = int(input("Enter Second Number: "))
    
    
    print("\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Exit")
    choice = int(input("Select Operation: "))

    if choice == 1:
        print(f"The Result is {number1 + number2}")
    elif choice == 2:
        print(f"The Result is {number1 - number2}")
    elif choice == 3:
        print(f"The Result is {number1 * number2}")
    elif choice == 4:
        if number2 != 0:
            print(f"The Result is {number1 / number2}")
        else:
            print("Error! Division by zero is not allowed.")
    elif choice == 5:
        print("Thank you for using the calculator. Goodbye!")
        break
    else:
        print("Invalid choice!")

  
    ch = input("Enter Y to continue or N to exit: ")
    if ch.upper() == 'N':
        print("Thank you for using the calculator. Goodbye!")
        break