# Tail Recursion: do the job (print) first, then the recursive call as the LAST statement
# Print your name 50 time
count = 1
def name():
    global count
    if count == 51:
        return 
    print(f"{count}: Muhammad Shamsulhaq")
    count += 1
    name()

name()

'''
TC = O(N+1) ~~ O(N)
SC = O(N+1) ~~ O(N)
'''