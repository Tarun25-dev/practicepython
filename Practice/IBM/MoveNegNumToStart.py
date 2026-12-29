# input = [1, -2, 3, -4, 5, -6]
# output = [-2, -4, -6, 1, 5, 3]

N = int(input("Enter N value: "))
arr =[]

for i in range(N):
    value = int(input())
    arr.append(value)

j = 0

for i in range(N):
    if arr[i] < 0:
        arr[i], arr[j] = arr[j], arr[i]
        j += 1

print(arr)