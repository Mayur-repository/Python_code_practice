s = "automation"

char_frequency = {}
for char in s:
    if char in char_frequency:
        char_frequency[char] += 1
    else:
        char_frequency[char] = 1

print("Character frequency in the string:", char_frequency)

