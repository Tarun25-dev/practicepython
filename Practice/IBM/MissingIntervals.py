# Given a range and a list of intervals, identify the missing ranges.

# Example:

# Input:  [ [2,4], [7,9] ]
# Range:  1 to 10

# Output: [ [1,1], [5,6], [10,10] ]

n = int(input("Enter no.of intervals"))
intervals = []

for i in range(n):
    left, right = map(int, input().split())
    intervals.append([left, right])

start = 1
end = 10

result = []
current = start

for left, right in intervals:
    if current < left:
        result.append([current, right - 1])
        
    current = right + 1

if current <= end:
    result.append([current, end])

print(result)
