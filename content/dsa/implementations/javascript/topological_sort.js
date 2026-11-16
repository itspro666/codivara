const n=5,edges=[[0,1],[0,2],[1,3],[2,3],[3,4]],graph=Array.from({length:n},()=>[]),indeg=Array(n).fill(0);
for(const [u,v] of edges){graph[u].push(v);indeg[v]++;}
const ready=[];for(let i=0;i<n;i++)if(indeg[i]===0)ready.push(i);const order=[];
while(ready.length){ready.sort((a,b)=>a-b);const u=ready.shift();order.push(u);for(const v of graph[u])if(--indeg[v]===0)ready.push(v);}
console.log(order.join(' '));
