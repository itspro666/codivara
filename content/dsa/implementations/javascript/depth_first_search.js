const graph = [[1, 2], [0, 3], [0, 4], [1], [2]], seen = new Set(), order = [];
function dfs(node) { seen.add(node); order.push(node); for (const next of graph[node]) if (!seen.has(next)) dfs(next); }
dfs(0);
console.log(order.join(' '));
