'''
Armstrong Number:
• 153 (3 digits): 
                = 1^3 + 5^3 + 3^3
                = 1 + 125 + 27 
                = 153
• 1634 (4 digits):
                = 1^4 + 6^4 + 3^4 + 4^4
                = 1 + 1296 + 81 + 256
                = 1634
'''

n = 1634

num = n
nod = len(str(num))
total = 0
while(num > 0):
    ld = num % 10
    total += ld ** nod # total = total + (ld ** nod)
    num = num // 10

if(total == n):
    print(f"{n} is an Armstrong.")
else:
    print(f"{n} is not an Armstrong.")

'''
TC = O(log10(N))
SC = O(logN)
'''