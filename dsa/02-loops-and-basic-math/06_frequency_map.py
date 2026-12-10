# Store frequency in Dictionary

# Method 1

# nums = [3, 2, 8, 1, 3, 1, 1, 5, 7, 10]
# frequency_map = {}
# for i in range(0, len(nums)):
#     if nums[i] in frequency_map:
#         frequency_map[nums[i]] += 1
#     else:
#         frequency_map[nums[i]] = 1

# print(frequency_map)
# print(frequency_map[1])

# '''
# TC = O(N)
# SC = O(N)
# '''


# Method 2

nums = [3, 2, 8, 1, 3, 1, 1, 5, 7, 10]
n = len(nums)
hash_map = {}
for i in range(0, n):
    hash_map[nums[i]] = hash_map.get(nums[i],0) + 1

print(hash_map)
print(hash_map[1])

'''
TC = O(N)
SC = O(N)
'''