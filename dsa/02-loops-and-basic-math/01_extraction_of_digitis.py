n = 5892

num = n
while num > 0:
    last_digit = num%10
    print(last_digit)  
    num = num // 10               # "//" is the floor division, give integer