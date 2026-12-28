# Given an array of integers, find the maximum sum of a contiguous subarray.

# Example 1
# Input:
# N = 9
# -2 1 -3 4 -1 2 1 -5 4

# Output:
# 6

N = int(input("Enter N value: "))
arr = [] 

for i in range(N):
    value = int(input())
    arr.append(value)

current_sum = 0
max_sum = float("-inf")

for i in range(len(arr)):
    current_sum += arr[i]

    if current_sum > max_sum:
        max_sum = current_sum

    if current_sum < 0:
        current_sum = 0

print(max_sum)