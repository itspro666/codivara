n = 4
edges = [(0, 2), (0, 1), (2, 3)]
graph = [[] for _ in range(n)]
for u, v in edges: graph[u].append(v)
for u, neighbors in enumerate(graph): print(f"{u}:", *sorted(neighbors) if neighbors else ['-'])
