# You are given two integers N and M, followed by two integer lists A and B, each containing N and M elements respectively.

# Generate a password using the following conditions:
# 1. Find the maximum element from list A.
# 2. Find the minimum element from list B.
# 3. Calculate the sum of these two elements.
# 4. If the sum is even, append "EVEN" to the password.
# 5. If the sum is odd, append "ODD" to the password.
# The password should contain the two selected numbers followed by the parity label.


# Example 1
# Input:
# 5
# 12 45 23 67 34
# 4
# 15 22 9 31


# Output:
# 67 9 EVEN


# Explanation:
# - Maximum of A = 67
# - Minimum of B = 9
# - Sum = 67 + 9 = 76
# - 76 is even.


# Example 2
# Input:
# 4
# 10 20 30 40
# 5
# 11 15 7 19 25


# Output:
# 40 7 ODD

N1 = int(input("Enter N1: "))
N2 = int(input("Enter N2: "))

A = list(map(int, input().split()))
B = list(map(int, input().split()))

max_element = float("-inf")
min_element = float("inf")
result = ""

for i in range(N1):
    if A[i] > max_element:
        max_element = A[i]

for j in range(N2):
    if B[j] < min_element:
        min_element = B[j]

if (max_element + min_element) % 2 == 0:
    result = "EVEN"
else:
    result = "ODD"

print(max_element, min_element, result)

 