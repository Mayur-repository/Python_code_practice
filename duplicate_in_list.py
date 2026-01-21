nums = [1, 2, 3, 2, 4, 5, 1]

dupliacates = set()
seen = set()
for num in nums:
    if num in seen:
        dupliacates.add(num)
    else:
        seen.add(num)

print("Duplicates in the list:", dupliacates)

























