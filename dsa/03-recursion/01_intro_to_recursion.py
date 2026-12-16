''' Recursion:
           When a function calls itself

def country():
    print("Pakistan")    ---> this is a Function  

country() 

def country():
    print("Pakistan")    
    country()            ---> this is a Recursion  
                         ---> Infinite Recursion (stack overflow error)

country    

Python is a smart than other programming languages, here's Default recursion limit = 1000; exceeding it raises RecursionError
'''

count = 0
def country():
    global count
    count += 1 
    print(count,"Pakistan")    
    country() 
    
country() 

'''
Syntax:

def func():
    if condition:
        code
    func()

'''