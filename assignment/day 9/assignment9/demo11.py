from package.maths import square as s
from package.maths import factorial as f

def function1():
    num1 = int(input("Enter a number: "))

    result = s(num1)

    print("Square =", result)



def function2():
    num2 = int(input("Enter a number: "))

    result = f(num2)

    print("Factorial =", result)


function1()
function2()