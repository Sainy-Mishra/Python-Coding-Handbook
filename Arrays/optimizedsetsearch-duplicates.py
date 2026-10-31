arr = [1, 2, 2, 3, 4, 4, 5]

seen = set()
result = []

for num in arr:
    if num not in seen:
        result.append(num)
        seen.add(num)

print(result)