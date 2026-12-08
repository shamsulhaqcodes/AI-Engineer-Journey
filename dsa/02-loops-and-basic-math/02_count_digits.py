# n = 5894

# num = n
# count = 0
# while num > 0:
#     digit = num % 10
#     count += 1
#     num = num // 10
# print(count)

# Logrithm Based Approch

from math import *
def countDigit(num):
    return int(log10(num)+1)

print(countDigit(5894))


'''
Time Complexity = O(log10(N))
Space Complexity = O(1)
'''