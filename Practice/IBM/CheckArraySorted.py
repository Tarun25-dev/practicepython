# Given an array of integers, check whether it is sorted in non-decreasing (ascending) order.

# If sorted, print True. Otherwise, print False.
# Examples
# Example 1
# Input:  [1, 2, 3, 4, 5]
# Output: True

N = int(input("Enter N value: "))
arr = []
isSorted = True

for i in range(N):
    value = int(input())
    arr.append(value)

for i in range(N-1):
    if arr[i] > arr[i+1]:
        isSorted = False
        
print(isSorted)
