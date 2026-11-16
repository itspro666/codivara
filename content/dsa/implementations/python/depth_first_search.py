graph = [[1, 2], [0, 3], [0, 4], [1], [2]]
seen = set()
order = []
def dfs(node):
    seen.add(node)
    order.append(node)
    for neighbor in graph[node]:
        if neighbor not in seen:
            dfs(neighbor)
dfs(0)
print(*order)
