# You are given a binary array containing only 0 and 1.

# Find the length of the longest contiguous subarray satisfying these two conditions:
# 1. Number of zeros must equal the number of ones.
# 2. In every prefix of that subarray, the number of zeros must never exceed the number of ones.

# Example 1
# Input:
# arr = [1, 0, 1, 0]


# Output:
# 4


# Explanation:

# The complete subarray is [1, 0, 1, 0].

# Prefix	Ones	Zeros	Valid?

# [1]	1	0	Yes
# [1,0]	1	1	Yes
# [1,0,1]	2	1	Yes
# [1,0,1,0]	2	2	Yes

# Both conditions are satisfied.

N = int(input("Enter N value: "))
arr = list(map(int, input().split()))

max_length = 0

for i in range(N):
    balance = 0

    for j in range(i, N):

        if arr[j] == 1:
            balance += 1
        else:
            balance -= 1

        # Prefix should never have more zeros than ones
        if balance < 0:
            break # which means we skip that j value beacuse of zeros high

        # Equal number of zeros and ones
        if balance == 0:
            length = j - i + 1 # length of the subarray i is the starting value and j is the end value of subarray

            if length > max_length:
                max_length = length

print(max_length)

