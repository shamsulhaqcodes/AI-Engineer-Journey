a = 89          # This is the global variable

def fun(): 
    # global a
    a = 3
    print(a)


fun()
print(a)