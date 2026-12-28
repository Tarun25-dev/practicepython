# Given an array, rotate it to the right by K positions.

# Example 1:
# Input:
# N = 5
# 1 2 3 4 5
# K = 2

# Output:
# 4 5 1 2 3

N = int(input("Enter N value: "))
arr = []
k = int(input("Enter K value: "))

for i in range(N):
    value = int(input())
    arr.append(value)

for i in range(len(arr) // 2):
    j = len(arr) - 1 - i
    arr[i], arr[j] = arr[j], arr[i]

for i in range(k // 2):
    j = k - 1 -i
    arr[i], arr[j] = arr[j], arr[i]

for i in range(k, k + (N - k) // 2):
    j = N - 1 - (i - k)
    arr[i], arr[j] = arr[j], arr[i]

print(arr)


# Using While loop:
left = 0 
right = N - 1

while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -=1

l = 0
r = k - 1

while left < right:
    arr[l],arr[r] = arr[r],arr[l]
    l += 1
    r -= 1

ll = k
rr = N - 1

while left < right:
    arr[ll], arr[rr] = arr[rr], arr[ll]
    ll += 1
    rr -= 1

print(arr)