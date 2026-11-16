import heapq
n = 5; graph = [[(1,4),(2,1)],[(3,1)],[(1,2),(3,5)],[(4,3)],[]]
dist = [float('inf')] * n; dist[0] = 0; heap = [(0,0)]
while heap:
    cost,u = heapq.heappop(heap)
    if cost != dist[u]: continue
    for v,w in graph[u]:
        candidate=cost+w
        if candidate<dist[v]: dist[v]=candidate; heapq.heappush(heap,(candidate,v))
print(*('INF' if x==float('inf') else int(x) for x in dist))
