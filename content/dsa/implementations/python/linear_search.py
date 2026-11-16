values = [4, 8, 2, 9, 5]
target = 9
print(next((i for i, value in enumerate(values) if value == target), -1))
