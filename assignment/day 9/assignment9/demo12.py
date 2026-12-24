from operations import add as a
from operations import sub as s

def function1():

    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter a number: "))

    total = a(num1, num2)

    print(f"Addition = {total}")

    result = s(num1, num2)

    print(f"Subtraction = {result}")


function1()