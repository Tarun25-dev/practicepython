# Given an array of integers and a target value K, find the length of the longest contiguous subarray whose sum equals K.

# Input:
# N = 6
# K = 9
# 10 5 2 7 1 9

# Output:
# 3


# Explanation: [2, 7] has sum 9, so length is 2. [9] has length 1. The correct output is 2.

# Input:
# N = 5
# K = 0
# -1 1 -1 1 0

# Output:
# 5

# Explanation: The entire array sums to zero.

N = int(input("Enter N: "))
arr = []

for i in range(N):
    value = int(input())
    arr.append(value)

k = int(input("Enter K value: "))

prefix = 0
max_length = 0 

pref_dict = {0: -1}

for i in range(N):
    prefix += arr[i]
    if prefix - k in pref_dict:
        length = i - pref_dict[prefix - k]

        if length > max_length:
            max_length = length

    if prefix not in pref_dict:
        pref_dict[prefix] = 1

print(max_length)


# using for nested loop (recommended approach for easy to understand)

array = [10, 5, 2, 7, 1, 9]
K = 9

max_len = 0

for i in range(len(array)):
    current_sum = 0

    for j in range(i, len(array)):
        current_sum += array[j]

        if current_sum == K:
            length = j - i + 1

            if length > max_len:
                max_len = length

print(max_len)
