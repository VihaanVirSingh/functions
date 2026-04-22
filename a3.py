X = int(input("Enter the 1st number: "))
Y = int(input("Enter the 2nd number: "))

adding = X + Y
subtracting = X - Y
multiplying = X * Y
dividing = X / Y

oper = input("Enter the operation you want to perform: ")

if oper == "+":
    print("The sum of", X, "and", Y, "is", adding)
elif oper == "-":
    print("The difference of", X, "and", Y, "is", subtracting)
elif oper == "*":
    print("The product of", X, "and", Y, "is", multiplying)
elif oper == "/":
    print("The quotient of", X, "and", Y, "is", dividing)
else:
    print("Invalid operation!")

