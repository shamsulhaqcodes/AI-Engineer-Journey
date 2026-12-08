'''
Factors of 12
Test whole numbers starting from 1 to find pairs that multiply to 12:
• 1 × 12 = 12 → factors 1 and 12
• 2 × 6 = 12 → factors 2 and 6
• 3 × 4 = 12 → factors 3 and 4
All positive factors of 12 are 1, 2, 3, 4, 6, and 12
'''

# Brute Force 
# n = 20
# num = n
# result = []
# for i in range(1, num+1):
#     if num % i == 0:
#         result.append(i)
# print(result)

# '''
# TC = O(N)
# SC = O(k)    k would be total number of factors
# '''

# Better Solution

# 1, 2, 3, 4, 5 , 6, 7, 8, 9, 10, 11, 12, 13, 14 ... 20

# n = 20
# num = n
# result = []
# for i in range(1, num//2):
#     if num % i == 0:
#         result.append(i)
# result.append(num)
# print(result)

# '''
# TC = O(N/2) ---> almost O(N)
# SC = O(k)
# '''  

# Optimal Solution

'''
25
1 --- 20
2 --- 10
5 --- 5

25 = √5

'''
from math import sqrt

n = 25
num = n
result = []
for i in range(1, int(sqrt(num))+1):
    if num % i == 0:
        result.append(i)
        if num // i !=i:
            result.append(num // i)
result.sort()                   # O(N log N)
print(result)

'''
TC = O(N)+O(N log N)
SC = O(k)  
'''  