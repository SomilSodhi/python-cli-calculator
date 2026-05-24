# CALCULATOR
## input 1st number, with it being a float
while True:
    num1 = input("Please enter the first number : ")
    try:
        num1 = float(num1)
        break
    except ValueError:
        print(f"\'{num1}\' is not a valid number. Try again....")
## input operator, with it being a valid operator
while True:
    operator = input("Please enter the operator : ")
    if operator in ('+', '-', '*', 'X', 'x', '/', '÷'):
        break
    else:
        print(f"{operator} is an invalid operator. Try again...")
## input 2nd number, with it being a float
while True:
    num2 = input("Please enter the second number : ")
    try:
        num2 = float(num2)
        break
    except ValueError:
        print(f"\'{num2}\' is not a valid number. Try again....")
## Operating the input 
if operator == '+':
    print(f"{num1} + {num2} = {num1 + num2}")
elif operator == '-':
    print(f"{num1} - {num2} = {num1 - num2}")
elif operator in ('*', 'X', 'x'):
    print(f"{num1} {operator} {num2} = {num1 * num2}")
elif operator in ('/', '÷'):
    if num2 == 0:
        print(f"You cannot divide numbers with zero.")
    else:
        print(f"{num1} {operator} {num2} = {num1 / num2}")
