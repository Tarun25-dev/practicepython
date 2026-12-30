# You are given an array containing N distinct numbers from 0 to N.

# One number is missing. Find that missing number.
# Examples
# Example 1
# Input:
# N = 5
# arr = [3, 0, 1, 4, 5]

# Output:
# 2

# Sum of Numbers from 0 to N fromula is N(N+1) / 2

n = int(input("Enter n value: "))
arr = []

for i in range(n):
    value = int(input())
    arr.append(value)

expected_sum = n * (n + 1) // 2
actual_sum = 0

for i in range(n):
    actual_sum += arr[i]

missing_number = expected_sum - actual_sum
print(missing_number)
