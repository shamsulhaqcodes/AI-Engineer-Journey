# Head Recursion: recursive call first, then the job (runs while unwinding)
# Print name N times

# count = 1
# def print_name():
#     global count
#     if count == 50:
#         return

#     count += 1
#     print_name()
#     print(count, "Muhammad Shamsulhaq")

# print_name()

def print_name(count=1, n=50):
    if count > n:
        return
    print_name(count+1, n)
    print(f"{count} Muhammad Shamsulhaq")

print_name()

'''
TC = O(N+1) ~~ O(N)
SC = O(N+1) ~~ O(N)
'''