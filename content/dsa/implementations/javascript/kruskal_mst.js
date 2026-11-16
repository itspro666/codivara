const parent = [0,1,2,3], rank = [0,0,0,0];
function find(x) { if (parent[x] !== x) parent[x] = find(parent[x]); return parent[x]; }
function join(a,b) { a=find(a); b=find(b); if(a===b)return false; if(rank[a]<rank[b])[a,b]=[b,a]; parent[b]=a; if(rank[a]===rank[b])rank[a]++; return true; }
const edges = [[0,1,1],[1,2,2],[0,2,4],[2,3,3],[1,3,6]].sort((a,b)=>a[2]-b[2]); let total=0; for(const [u,v,w] of edges) if(join(u,v)) total+=w; console.log(total);
