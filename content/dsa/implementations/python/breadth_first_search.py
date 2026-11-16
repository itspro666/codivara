from collections import deque
graph = [[1, 2], [0, 3], [0, 3], [1, 2, 4], [3]]
seen = {0}
queue = deque([0])
order = []
while queue:
    node = queue.popleft()
    order.append(node)
    for neighbor in graph[node]:
        if neighbor not in seen:
            seen.add(neighbor)
            queue.append(neighbor)
print(*order)
