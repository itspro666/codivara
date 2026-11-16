const graph = [[ [1,4],[2,1] ], [[3,1]], [[1,2],[3,5]], [[4,3]], []];
const dist=Array(5).fill(Infinity);dist[0]=0;const heap=[[0,0]];
while(heap.length){heap.sort((a,b)=>a[0]-b[0]);const [cost,u]=heap.shift();if(cost!==dist[u])continue;for(const [v,w] of graph[u])if(cost+w<dist[v]){dist[v]=cost+w;heap.push([dist[v],v]);}}
console.log(dist.map(x=>Number.isFinite(x)?x:'INF').join(' '));
