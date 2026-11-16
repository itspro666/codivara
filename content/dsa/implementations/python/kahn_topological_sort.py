import heapq
n=5; edges=[(0,1),(0,2),(1,3),(2,3),(3,4)]
g=[[] for _ in range(n)]; indeg=[0]*n
for u,v in edges:g[u].append(v);indeg[v]+=1
ready=[i for i,d in enumerate(indeg) if d==0];heapq.heapify(ready);order=[]
while ready:
 u=heapq.heappop(ready);order.append(u)
 for v in g[u]:
  indeg[v]-=1
  if indeg[v]==0:heapq.heappush(ready,v)
print(*order)
