# You are given a list of intervals. Some intervals overlap with each other.

# Your task is to merge all overlapping intervals and return the final list.

# Example 1:
# Input:
# [[1,3], [2,6], [8,10], [15,18]]

# # Output:
# [[1,6], [8,10], [15,18]]

n = int(input("Enter no.of intervals:"))
intervals = []

for i in range(n):
    left, right = map(int, input().split())
    intervals.append([left, right])

intervals.sort() # which is used to sort in ascending order for each intervels. It orders based on the first value(left)


result = []

for left, right in intervals:
    if not result or left > result[-1][1]: # -1 represents last interval and 1 represents index 1 which is second value and this checks whether its overlap or not.
        result.append([left, right])
    else:
        result[-1][1] = max(result[-1][1], right)

print(result)