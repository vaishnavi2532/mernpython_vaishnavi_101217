#def function1(num1 = 0 , num2 = 0):
  #  print(f"num1 = {num1} , num2 = {num2}")


num1 = int(input("enter a number:"))
num2 = int(input("enter a number:"))

def sum(num1,num2):
    sum = num1 + num2
    return sum

addition = sum(num1 , num2)
print(f"addition is {addition}")

def sub(num1,num2):
    sub = num1 - num2
    return sub

subtration = sub(num1 , num2)
print(f"sub is {subtration}")

def multi(num1,num2):
    multi = num1 * num2
    return multi

multiplication = multi(num1 , num2)
print(f"multiplication is {multiplication}")

def div(num1,num2):
    div = num1 / num2
    return div

division = div(num1 , num2)
print(f"division is {division}")
