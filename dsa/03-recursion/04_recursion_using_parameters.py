# Recursion Using Parameters

# Q1: Print a value 'x' n times using recursion
# For example, printing 15, four times without using a loop.

def printNum(x, n):
    if n == 0:
        return
    print(x)
    printNum(x, n-1)

printNum(15, 4)

# Q2: Print 1 to n using recursion (tail recursion) 
# Printing numbers from 1 up to n (such as 1 to 10) by printing before making the recursive call.

def print_one_to_n(i, n):
    if i > n:
        return
    print(i)
    print_one_to_n(i+1, n)

print_one_to_n(1, 10)
    
# Q3: Print n to 1 using recursion (head recursion / backtracking) 
# Printing numbers in reverse order (such as 4 down to 1) after the recursive call returns.

def print_head(i, n):
    if i > n:
        return
    print_head(i+1, n)
    print(i)

print_head(1, 4)

# Q4: Print n to 1 using recursion without an extra variable (tail recursion)
# Printing from n down to 1 using only the parameter n and decrementing it.

def print_tail(n):
    if n == 0:
        return
    print(n) 
    print_tail(n-1)

print_tail(4)

# Q5: Print 1 to n using head recursion (backtracking)
# Printing 1 to n by making the recursive call first and printing on the way back.

def printHead(n):
    if n == 0:
        return
    printHead(n-1)
    print(n)

printHead(4)