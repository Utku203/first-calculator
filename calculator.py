


while True:
    operation = input("""the mathematical operation you want to perform.
    (Addition: +, Subtraction: -, Multiplication: *,Division: /, Modulo: %, Exponentiation: **, exit: e)
    """)

    if operation == "e":
        print("goodbye")
        break

    Firstnumber = float(input("Enter the first number:"))
    Secondnumber = float(input("Enter the second number:"))

    if (operation == "/" or operation == "%") and Secondnumber == 0:
        print("error: cannot divide by zero")
        continue



    if operation == "+":
        print(Firstnumber+Secondnumber)
    elif operation == "-":
        print(Firstnumber-Secondnumber)
    elif operation == "*":
        print(Firstnumber*Secondnumber)
    elif operation == "/":
        print(Firstnumber/Secondnumber)
    elif operation == "**":
        print(Firstnumber**Secondnumber)
    elif operation == "%":
        print(Firstnumber%Secondnumber)
    else:
        print("invaild operation")


