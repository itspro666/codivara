const graph = [[1, 2], [0, 3], [0, 3], [1, 2, 4], [3]];
const seen = new Set([0]), queue = [0], order = [];
for (let head = 0; head < queue.length; head++) { const node = queue[head]; order.push(node); for (const next of graph[node]) if (!seen.has(next)) { seen.add(next); queue.push(next); } }
console.log(order.join(' '));
