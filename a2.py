lim = int(input("Enter the number: "))
if lim < 0:
    print("Negative numbers can not be factorialised .")
else:
    factorial = 1
    for i in range(1, lim + 1):
        factorial *= i
    print("The factorial of", lim, "is", factorial)