# Given a string, find the length of the longest substring that contains no repeated characters.

# A substring means characters must be continuous (next to each other).
# Examples

# Example 1
# Input:  "abcabcbb"
# Output: 3


# Explanation: "abc" has 3 unique characters.

# Example 2
# Input:  "bbbbb"
# Output: 1


# Explanation: Only "b" is possible.

# Example 3
# Input:  "pwwkew"
# Output: 3


# Explanation: "wke" has 3 unique characters.

s = input("Enter String: ")

char_dict = {}

left = 0
max_length = 0

for right in range(len(s)):

    if s[right] in char_dict and char_dict[s[right]] >= left:
        left = char_dict[s[right]] + 1

    char_dict[s[right]] = right
    length = right - left + 1

    if length > max_length:
        max_length = length

print(max_length)

    