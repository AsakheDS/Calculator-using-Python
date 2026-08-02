try:
    print("===== Simple Python Calculator =====")
    print("Available operations: + - * /")

    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    operator = input("Enter the operation (+, -, *, /): ")

    if operator == "+":
        print(f"The answer is: {num1 + num2}")

    elif operator == "-":
        print(f"The answer is: {num1 - num2}")

    elif operator == "*":
        print(f"The answer is: {num1 * num2}")

    elif operator == "/":
        print(f"The answer is: {num1 / num2}")

    else:
        print("Invalid operation. Please use +, -, * or /.")

except ValueError:
    print("Error: Please enter numbers only.")

except ZeroDivisionError:
    print("Error: You cannot divide by zero.")

else:
    print("Operation completed successfully!")

finally:
    print("Thank you for using the Simple Python Calculator.")


    