# Palindrome like 1991
# 1991 --- in reverse is same as orignal
# level --- in reverse is same as orignal

n = 123

num = n
result = 0
while num > 0:
    last_digit = num % 10
    result = (result * 10) + last_digit
    num = num // 10

if(result == n):
    print(f"{n} is a Palindrome")
else:
    print(f"{n} is Not a Palindrome")

'''
TC = O(log10(N))
SC = O(1)
'''