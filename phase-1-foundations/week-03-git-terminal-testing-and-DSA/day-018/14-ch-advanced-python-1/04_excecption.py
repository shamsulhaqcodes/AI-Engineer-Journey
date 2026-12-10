try:
    a = int(input("Hey , Enter a number: "))
    print(a)

except ValueError as v:
    print("Invalid Input")

except Exception as e:
    print(e)
