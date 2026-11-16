const parent=[0,1,2,3,4],size=[1,1,1,1,1];
function find(x){if(parent[x]!==x)parent[x]=find(parent[x]);return parent[x];}
function unionSet(a,b){a=find(a);b=find(b);if(a===b)return;if(size[a]<size[b])[a,b]=[b,a];parent[b]=a;size[a]+=size[b];}
for(const [a,b] of [[0,1],[1,2],[3,4]])unionSet(a,b);console.log(find(0)===find(2)?'YES':'NO');console.log(new Set(parent.map((_,i)=>find(i))).size);
