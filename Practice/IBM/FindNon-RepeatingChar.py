# Given a string, find the first character that appears only once.

# If every character repeats, print -1.
# Example 1
# Input:
# aabbcde

# Output:
# c


str = input("Enter string: ")
found = False

for i in range(len(str)):
    count = 0

    for j in range(len(str)):
        if str[i] == str[j]:
            count += 1

    if count == 1:
        print(str[i])
        break
else:
    print(-1)

