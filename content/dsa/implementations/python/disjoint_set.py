parent=list(range(5));size=[1]*5
def find(x):
    if parent[x]!=x:parent[x]=find(parent[x])
    return parent[x]
def union(a,b):
    a,b=find(a),find(b)
    if a==b:return False
    if size[a]<size[b]:a,b=b,a
    parent[b]=a;size[a]+=size[b]
    return True
for a,b in [(0,1),(1,2),(3,4)]:union(a,b)
print('YES' if find(0)==find(2) else 'NO')
print(len({find(i) for i in range(5)}))
