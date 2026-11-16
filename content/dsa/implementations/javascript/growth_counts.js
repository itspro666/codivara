const n = 4; let pairs = 0;
for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) pairs++;
console.log(`n=${n} linear=${n} pairwise=${pairs}`);
