
import maths

def function1():
    num1 = int(input("Enter num1: "))
    num2 = int(input("Enter num2: "))

    result = maths.add(num1, num2)
    print(f"Addition = {result}")


def function2():
    num1 = int(input("Enter num1: "))
    num2 = int(input("Enter num2: "))

    result = maths.sub(num1, num2)
    print(f"Subtraction = {result}")


def function3():
    num1 = int(input("Enter num1: "))
    num2 = int(input("Enter num2: "))

    result = maths.multi(num1, num2)
    print(f"Multiplication = {result}")


def function4():
    num1 = int(input("Enter num1: "))
    num2 = int(input("Enter num2: "))

    result = maths.div(num1, num2)
    print(f"Division = {result}")


function1()
function2()
function3()
function4()
