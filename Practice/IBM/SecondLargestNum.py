# Given an array of integers, find the second largest distinct element.

# Example 1
# Input:
# N = 6
# 10 5 20 8 20 15

# Output:
# 15

N = int(input("Enter N value: "))
arr = []

for i in range(N):
    value = int(input())
    arr.append(value)

largest = float("-inf")
second_largest = float("-inf")

for i in range(len(arr)):
    if arr[i] > largest:
        largest, second_largest = arr[i], largest

    elif arr[i] > second_largest and arr[i] < largest:
        second_largest = arr[i]

if second_largest == float("-inf"):
    print(-1)
else:
    print(second_largest)


# float('inf') means positive infinity in Python.

# float('-inf') means negative infinity.

# Think of them as special values that are smaller or larger than every normal number.