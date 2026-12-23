# Asscending Order

# nums = [2, 5, 1, 9, 3, 7, 6]

# def selection_sort(arr):
#     n = len(arr)
#     for i in range(0, n):
#         min_index = i
#         for j in range(i+1, n):
#             if arr[j] < arr[min_index]:
#                 min_index = j
#         arr[i], arr[min_index] = arr[min_index], arr[i]
#     return arr

# print(selection_sort(nums)) 


# Decending Order
nums = [2, 5, 1, 9, 3, 7, 6]

def selection_sort_decen(arr):
    n = len(arr)
    for i in range(0, n):
        max_ind = i
        for j in range(i+1, n):
            if arr[j] > arr[max_ind]:
                max_ind = j
        arr[i], arr[max_ind] = arr[max_ind], arr[i]
    return arr

print(selection_sort_decen(nums))