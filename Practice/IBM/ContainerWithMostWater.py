# You are given an array representing the heights of vertical lines.

# Find two lines that, together with the x-axis, can hold the maximum amount of water.
# Example 1
# Input:
# N = 9
# 1 8 6 2 5 4 8 3 7

# Output:
# 49

N = int(input())
arr = []

for i in range(N):
    value = int(input())
    arr.append(value)

left = 0
right = N-1
max_area = 0

while left < right:
    width = right - left
    height = min(arr[left], arr[right])
    area = width * height

    if area > max_area:
        max_area = area

    if arr[left] < arr[right]:
        left += 1
    else:
        right -= 1
print(max_area)