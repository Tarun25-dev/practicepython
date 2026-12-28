# You are given an array of integers and a target value.

# Find the indices of two different elements whose sum equals the target.

# Return their indices.
# Example 1
# Input:
# nums = [2, 7, 11, 15]
# target = 9

# Output:
# [0, 1]





n = int(input("Enter Lenght of array: "))
nums = []
found = False


for i in range(n):
    value = int(input())
    nums.append(value)

target = int(input("Enter Target value: "))

for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[i] + nums[j] == target:
            print(i , j)
            found = True

if not found:
    print("No pair found")