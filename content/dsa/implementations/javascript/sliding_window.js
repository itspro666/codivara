const values = [2, 1, 5, 1, 3, 2], k = 3;
let sum = values.slice(0, k).reduce((a, b) => a + b, 0), best = sum;
for (let right = k; right < values.length; right++) { sum += values[right] - values[right - k]; best = Math.max(best, sum); }
console.log(best);
