const values = [2, 4, 7, 9, 12, 16, 21];
const target = 16;
let low = 0, high = values.length;
while (low < high) { const middle = low + Math.floor((high - low) / 2); if (values[middle] < target) low = middle + 1; else high = middle; }
console.log(low < values.length && values[low] === target ? low : -1);
