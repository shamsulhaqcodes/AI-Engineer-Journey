# Sum of 1 to N natural numbers

# def sum_of_n(sum, i, n):
#     if i > n:
#         print(sum)
#         return
#     sum_of_n(sum+i, i+1, n)

# sum_of_n(0, 1, 5)

def sum(n):
    if n<=0:
        return 0
    if n == 1:
        return 1
    return n + sum(n-1)

print(sum(3))

'''
TC = O(N)
SC = O(N)
'''