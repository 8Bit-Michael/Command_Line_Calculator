while True:
    print("Welcome to my calculator application - Choose a function:")
    operation = input("""
            1. Addition
            2. Subtraction
            3. Multiplication
            4. Division
            5. Exit
    """)
    if operation == "1": #addition
        try:
            a, b = map(float, input("Please enter the two values being added: ").split())
            add_val = (a + b)
            print("Value of " + str(a) + " + " + str(b) + " = " + str(add_val))
        except ValueError:
            print("Invalid value, enter two valid floats/ints.")
        input("Press Enter to return to the menu.")

    elif operation == "2": # subtraction
        try:
            a, b = map(float, input("Please enter the two values being subtracted: ").split())
            sub_val = (a - b)
            print("Value of " + str(a) + " - " + str(b) + " = " + str(sub_val))
        except ValueError:
            print("Invalid value, enter two valid floats/ints.")
        input("Press Enter to return to the menu: ")
        
    elif operation == "3": # multiplication
        try:
            a, b = map(float, input("Please enter the two values being multiplied: ").split())
            mul_val = (a * b)
            print("Value of " + str(a) + " * " + str(b) + " = " + str(mul_val))
        except ValueError:
            print("Invalid value, enter two valid floats/ints.")
        input("Press Enter to return to the menu: ")
        
    elif operation == "4": # division
        try:
            a, b = map(float, input("Please enter the two values being divided: ").split())
            div_val = (a / b)
            print("Value of " + str(a) + " / " + str(b) + " = " + str(div_val))
        except ValueError:
            print("Invalid value, enter two valid floats/ints.")
        input("Press Enter to return to the menu: ")
    elif operation == "5":
        print("Exiting program.")
        break
    else:
        print("Invalid operation, please choose a valid option.")
        input("Press Enter to return to the menu: ")
