import heapq
values, k = [4, 1, 9, 2, 8, 5, 3], 3
print(*heapq.nlargest(k, values))
