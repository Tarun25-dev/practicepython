# Given a list of words, group together all words that contain the same characters, even if their order is different.
# Example 1
# Input:
# words = ["eat", "tea", "tan", "ate", "nat", "bat"]


# Output:
# [
#     ["eat", "tea", "ate"],
#     ["tan", "nat"],
#     ["bat"]
# ]

N = int(input("Enter N value: "))
words = []

for i in range(N):
    value = input("Enter N words: ")
    words.append(value)

anagram_dict = {}

for word in words:
    key = "".join(sorted(word))

    if key not in anagram_dict:
        anagram_dict[key] = []
        
    anagram_dict[key].append(word)

result = list(anagram_dict.values())
print(result) # [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
print(anagram_dict) # {'aet': ['eat', 'tea', 'ate'], 'ant': ['tan', 'nat'], 'abt': ['bat']}