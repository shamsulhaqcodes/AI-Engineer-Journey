# 4. Write a program to filter a list of numbers which are divisible by 5.

def divisible5(n):
    if(n%5 ==0):
        return True
    else:
        return False

l = [5 , 232 , 2323 , 5994, 555]
final = list(filter(divisible5 , l))
print(final)