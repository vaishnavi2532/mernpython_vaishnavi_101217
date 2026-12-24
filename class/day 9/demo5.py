num1 = int(input("Enter a 1st number: "))
num2 = int(input("Enter a 2nd number: "))

max = 0

if num1 > num2:
    max = num1
    print(f"num1 is max = {max}")

elif num1 == num2:
    print("Both are equal")

else:
    max = num2
    print(f"num2 is max = {max}")