# Given an array of integers, move all zeros to the end while maintaining the original order of non-zero elements.

# Important: You must modify the array without creating another array.
# Example 1
# Input:
# [0, 1, 0, 3, 12]

# Output:
# [1, 3, 12, 0, 0]

n = int(input("Enter No.of elements: "))
arr = []

for i in range(n):
    value = int(input())
    arr.append(value)

j = 0

for i in range(len(arr)):
    if arr[i] != 0:
        arr[j] = arr[i]
        j += 1

for i in range(j, len(arr)):
    arr[i] = 0

print(arr)