const n = 4, edges = [[0,2],[0,1],[2,3]], graph = Array.from({length:n}, () => []);
for (const [u,v] of edges) graph[u].push(v);
graph.forEach((neighbors,u) => console.log(`${u}: ${neighbors.length ? neighbors.sort((a,b)=>a-b).join(' ') : '-'}`));
