# Given a range and a list of intervals, identify the missing ranges.

# Example:

# Input:  [ [2,4], [7,9] ]
# Range:  1 to 10

# Output: [ [1,1], [5,6], [10,10] ]

n = int(input("Enter No.of sets: "))
intervals = []

for i in range(n):
    left, right = map(int, input().split())
    intervals.append([left, right])

# input() reads inputs "l r"
# splits() seperates those values into like ["l", "r"]
# map() converts string to numbers by taking each value. 

start = 1
end = 10

result = []
current = start

for left, right in intervals: # Python automatically takes each inner list and distributes its values into left and right.
    if current < left:
        result.append([current, left - 1])
    current = right + 1

if current <= end:
    result.append([current, end])

print(result)

