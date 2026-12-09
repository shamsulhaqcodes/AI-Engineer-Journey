a = int(input("Enter a number: "))
b = int(input("Enter second number: "))
if(b == 0):
    raise ZeroDivisionError ("Not divided by Zero")
else:
    print(f"The divison of a and b is {a/b}")