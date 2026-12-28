# Given an array of integers, count how many times each element appears and print its frequency.

# Example 1
# Input:
# N = 7
# 1 2 2 3 1 4 2

# Output:
# 1 -> 2
# 2 -> 3
# 3 -> 1
# 4 -> 1

n = int(input("Enter no.of elements: "))
arr = []

for i in range(n):
    value = int(input())
    arr.append(value)

freq = {}

for i in range(len(arr)):
    
    if arr[i] not in freq:
        freq[arr[i]] = 1
    else:
        freq[arr[i]] += 1

for key, value in freq.items():
    print(key, "➡️" , value)