# 1. Handle ZeroDivisionError
try:
    num = int(input("Enter a number: "))
    result = num / 0
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

# 2. Raise ValueError if input is not a valid integer
try:
    value = int(input("Enter an integer: "))
except ValueError:
    print("Error: That is not a valid integer.")

# 3. Raise TypeError if inputs are not numerical
try:
    a = input("Enter first number: ")
    b = input("Enter second number: ")
    if not (a.replace('.', '', 1).isdigit() and b.replace('.', '', 1).isdigit()):
        raise TypeError("Inputs must be numerical.")
    a = float(a)
    b = float(b)
    print("Sum =", a + b)
except TypeError as e:
    print("Error:", e)

# 4. Handle IndexError
try:
    my_list = [10, 20, 30]
    index = int(input("Enter index: "))
    print("Value:", my_list[index])
except IndexError:
    print("Error: Index out of range.")

# 5. Handle KeyboardInterrupt
try:
    num = input("Enter a number (Ctrl+C to cancel): ")
    print("You entered:", num)
except KeyboardInterrupt:
    print("\nError: Input cancelled by user.")

# 6. Handle ArithmeticError
try:
    x = int(input("Enter numerator: "))
    y = int(input("Enter denominator: "))
    result = x / y
    print("Result:", result)
except ArithmeticError as e:
    print("Arithmetic Error:", e)
