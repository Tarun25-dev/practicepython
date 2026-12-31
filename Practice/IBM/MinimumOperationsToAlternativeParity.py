# # # Parity = Even or Odd

# Even Index = Even number should be and for odd index should be for odd numbers

# # You are given an array of non-negative integers.

# # You can perform the following operation any number of times:

# # arr[i] = arr[i] // 2

# # Your task is to find the minimum number of operations required to make the parity of adjacent elements alternate.

# # That means:
# # - Even, Odd, Even, Odd...
# # - Or Odd, Even, Odd, Even...


# Example 1
# Input:
# N = 4
# arr = [2, 4, 6, 8]

# Output:
# 2

N = int(input("Enter N value: "))
arr = []

for i in range(N):
    value = int(input())
    arr.append(value)

count1 = 0
count2 = 0

for i in range(N):
    # Pattern 1: Even, Odd, Even, Odd
    if i % 2 == 0:
        if arr[i] % 2 != 0:
            count1 +=1
    else:
        if arr[i] % 2 == 0:
            count1 += 1

    # Pattern 2: Odd, Even, Odd, Even
    if i % 2 == 0:
        if arr[i] % 2 == 0:
            count2 += 1
    else: 
        if arr[i] % 2 != 0:
            count2 += 1

print(min(count1, count2))

