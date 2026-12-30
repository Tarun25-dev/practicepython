# use binary search method
# Given a sorted array containing duplicate elements, find the first and last occurrence of a target.

# Example:
# Input:
# arr = [1, 2, 2, 2, 3, 4, 5]
# target = 2

# Output:
# [1, 3]

# If target is not exists then [-1, -1]

arr = [1,2,2,2,3,4,5]
target = 2

first = -1
last = -1

left = 0 
right = len(arr) - 1

# find first occurence

while left <= right:
    mid = ( left + right ) // 2

    if arr[mid] == target:
        first = mid
        right = mid - 1

    elif arr[mid] < target:
        left = mid + 1

    else: 
        right = mid - 1

# find second occurence

# reset to default to find last occurence

left = 0 
right = len(arr) - 1

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == target:
        last = mid
        left = mid + 1

    elif arr[mid] < target:
        left = mid + 1

    else:
        right = mid - 1

print([first, last])
