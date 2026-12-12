'''
Hashing:
         Prestoring values in the same data-structure like list/dictory/set and fetching it.

Q.1:
    How many times each element from list m appears inside list n.
    n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
    m = [10, 111, 1, 9, 5, 67, 2]

Constraints:
            1) 1 <= n[i] <= 10
            2) n can have 10^8 elements 
            3) m can have 10^8 elements

'''

# Brute Force

# n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
# m = [10, 111, 1, 9, 5, 67, 2]

# for num in m:
#     count = 0
#     for number in n:
#         if num == number:
#             count += 1
#     print(count)

# TC = O(N x m)
# SC = O(1)

# TLE
# O(M x N)
# 10^8 x 10^8 = 10^16

# Optimal Solution

# n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
# m = [10, 111, 1, 9, 5, 67, 2]

# hash_list = [0] * 11                     
# for num in n:
#     hash_list[num] += 1

# for number in m:
#     if number < 1 or number > 10:
#         print(0)
#     else:
#         print(hash_list[number])

# TC = O(N + m) ---> 10^8 + 10^8 ---> 2 x 10^8 ---> ~~ 10^8
# SC = O(11) ---> O(1)

n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
m = [10, 111, 1, 9, 5, 67, 2]

# hash_dict = {}
# for num in n:
#     if num in hash_dict:
#         hash_dict[num] += 1
#     else:
#         hash_dict[num] = 1
# for number in m:
#     if number in hash_dict:
#         print(hash_dict[number])
#     else:
#         print(0)

freq_map = {}      
for num in n:
    freq_map[num] = freq_map.get(num, 0)+ 1
for number in m:
    print(freq_map.get(number, 0))


''''
Q.2:
    s = 'azyxyyzaaaa'
    q = ['d', 'a', 'y', 'x']
             
Constraints:
            'a' <= s[i] <= 'z'        (assci value = 97 --- 122)
'''

# Brute Force
print("\nCharacter Hashing")
s = 'azyxyyzaaaa'
q = ['d', 'a', 'y', 'x']

hash_list = [0] * 26
for ch in s:
    assci_value = ord(ch)
    index = assci_value - 97
    hash_list[index] += 1

for ch in q:
    assci_value = ord(ch)
    index = assci_value - 97
    print(hash_list[index])
