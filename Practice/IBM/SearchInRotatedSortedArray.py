# You are given a sorted array that has been rotated at some unknown position.

# Find the index of the target element.

# If the target doesn't exist, print -1.
# Examples
# Example 1
# Input:
# arr = [4, 5, 6, 7, 0, 1, 2]
# target = 0

# Output:
# 4

N = int(input("Enter N value: "))
arr = []

for i in range(N):
    value = int(input())
    arr.append(value)

target = int(input("Enter Target value: "))

# Not use binray search approach

left = 0
right = N - 1

found = False

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == target:
        print(mid)
        found = True
        break

    # check whether left half is sorted

    elif arr[left] <= arr[mid]:

        if arr[left] <= target < arr[mid]:
            right = mid - 1

        else:
            left = mid + 1
    # otherwise right half is sorted
    else:
        if arr[mid] < target <= arr[right]:
            left = mid + 1
        else:
            right = mid - 1


if not found:
    print(-1)
