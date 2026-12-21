# Check weather a sting is palindrome or not 
# Palindrome: eye, noon, pop, wow, etc 

# def is_palindrome(s, left=0, right=None):
#     if right is None:                 
#         right = len(s) - 1

#     while left < right:
#         if s[left] != s[right]:      
#             return False
#         left += 1
#         right -= 1

#     return True   

# print(is_palindrome('eyee'))

''' 
TC = O(N/2) ~~ O(N)
SC = O(N/2) ~~ O(N)
'''

def is_palin(str, left=0, right=None):
    if right is None:
        right = len(str)-1

    if left >= right:
        return True

    if str[left] != str[right]:
        return False
    
    return is_palin(str, left + 1, right - 1)

print(is_palin("eye"))       # True
print(is_palin("abca"))      # False
print(is_palin("racecar"))   # True
print(is_palin("a"))         # True
print(is_palin(""))          # True