const values = [-5, 2, -5, 0, 2, -1], lo = Math.min(...values), hi = Math.max(...values);
const counts = Array(hi - lo + 1).fill(0); for (const value of values) counts[value - lo]++;
const out = []; counts.forEach((count, offset) => { for (let i = 0; i < count; i++) out.push(offset + lo); });
console.log(out.join(' '));
