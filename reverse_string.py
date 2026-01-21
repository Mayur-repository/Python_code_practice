s = "python"
l = []

# Loop through each character and insert at the beginning of the list
for char in s:
    l.insert(0, char)  # insert at index 0 pushes existing elements to the right

# Join the list into a string
reversed_s = ''.join(l)
print(reversed_s)
