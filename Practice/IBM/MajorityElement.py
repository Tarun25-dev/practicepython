# Given an array of integers, find the element that appears more than N/2 times.

# If no such element exists, print -1.

# Example 1
# Input:
# N = 7
# arr = [2, 2, 1, 1, 2, 2, 2]

# Output:
# 2


# Explanation: 2 appears 5 times, which is more than 7/2.

N = 7
arr = [2,2,1,1,2,2,2]

freq = {}

for i in range(N):
    if arr[i] not in freq:
        freq[arr[i]] = 1

    else:
        freq[arr[i]] += 1

for key, value in freq.items():
    if value > N // 2:
        print(key,"➡️ ", value)
        break

else:
    print(-1) 


# Without dictionary

found = False
for i in range(N):
    count = 0

    for j in range(N):
        if arr[i] == arr[j]:
            count += 1

    if count > N // 2:
        print(arr[i], ":", count)
        found = True
        break

if not found:
    print(-1)