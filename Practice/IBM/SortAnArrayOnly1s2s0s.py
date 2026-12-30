# You are given an array containing only 0, 1, and 2.

# Sort the array in ascending order without using sort() or sorted().
# Examples
# Example 1
# Input:
# N = 6
# arr = [2, 0, 2, 1, 1, 0]

# Output:
# [0, 0, 1, 1, 2, 2]

N = 6
arr = [2,0,2,1,1,0]

low = 0
mid = 0
high = N - 1

while mid <= high:

    if arr[mid] == 0:
        arr[mid], arr[low] = arr[low], arr[mid]
        low += 1
        mid += 1

    elif arr[mid] == 1:
        mid += 1

    elif arr[mid] == 2:
        arr[mid], arr[high] = arr[high], arr[mid]
        high -= 1 # Why don't we increment mid when arr[mid] == 2? 
                  # Because the element swapped from the right side has not been checked yet. We must examine it before moving forward.

print(arr)


# or use two forloops and perform sort but above example will give clarity on three pointers with array

for i in range(len(arr)):
    for j in range(i, len(arr)):
        if arr[i] > arr[j]:
            arr[i], arr[j] = arr[j], arr[i]

print(arr)