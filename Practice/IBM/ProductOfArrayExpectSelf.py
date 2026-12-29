# Given an integer array, create a new array where each element is the product of all the other elements except itself.
# Example 1
# Input:
# N = 4
# 1 2 3 4

# Output:
# 24 12 8 6

N = int(input("Enter N value: "))
arr = [] 

for i in range(N):
    value = int(input())
    arr.append(value)

result = [1] * N

prefix = 1

for i in range(N):
    result[i] = prefix
    prefix *= arr[i]
    
suffix = 1

for i in range(N-1, -1, -1): # start, stop(excluded), step
    result[i] *= suffix
    suffix *= arr[i]

print(result)
