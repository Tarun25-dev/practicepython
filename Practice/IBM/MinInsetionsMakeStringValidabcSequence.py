# You are given a string s containing characters from a, b, and c.

# Your task is to find the minimum number of insertions required to make the string follow this repeating pattern:
# abcabcabcabc...


# You can insert characters anywhere, but you cannot delete or rearrange existing characters.

# Example 1
# Input:
# s = "ab"


# Output:
# 1

s = input()

pattern = "abc"
index = 0
count = 0

for ch in s:

    while ch != pattern[index]:
        count += 1
        index = (index + 1) % 3 # %3 does roatation after c to a why 3 means we have three charecters only like 0 -> 1 -> 2 -> 0 -> 1 ....

    index = (index + 1) % 3

if index != 0:
    count += 3 - index

print(count)

    
