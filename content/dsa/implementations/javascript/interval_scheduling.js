const intervals = [[1,3],[2,4],[3,5],[0,7],[5,7]].sort((a,b)=>a[1]-b[1] || a[0]-b[0]);
let count = 0, finish = -Infinity; for (const [start,end] of intervals) if (start >= finish) { count++; finish = end; }
console.log(count);
