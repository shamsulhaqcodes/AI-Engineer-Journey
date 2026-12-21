# Reverse an Array or a part of array

num = [2, 9, 4, 10, 15, 8]

def func(arr, left, right):
    if left >= right:
        return
    arr[left], arr[right] = arr[right], arr[left]
    return func(arr, left+1, right-1)

def reverse_array(arr, l, r):
    func(arr, l, r)
    return arr

print(reverse_array(num, 0, 5))

'''
TC = O(N/2) ~~ O(N)
SC = O(N/2) ~~ O(N)
'''
# using while loop:

# num = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# def func(arr, left, right):
#     while left < right:
#         arr[left], arr[right] = arr[right], arr[left]
#         left += 1
#         right -= 1
#     return arr

# def reverse(arr, l, r):
#       func(arr, l, r)
#       return arr

# print(reverse(num, 0, 9))