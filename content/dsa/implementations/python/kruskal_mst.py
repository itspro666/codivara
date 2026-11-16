parent = list(range(4)); rank = [0] * 4
def find(x):
    while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(a,b):
    a,b=find(a),find(b)
    if a==b: return False
    if rank[a]<rank[b]: a,b=b,a
    parent[b]=a
    if rank[a]==rank[b]: rank[a]+=1
    return True
edges = [(0,1,1),(1,2,2),(0,2,4),(2,3,3),(1,3,6)]
weight = sum(w for u,v,w in sorted(edges, key=lambda e:e[2]) if union(u,v))
print(weight)
