const values = [3, -2, 5, 1, 6], prefix = [0];
for (const value of values) prefix.push(prefix[prefix.length - 1] + value);
const left = 1, right = 3;
console.log(prefix[right + 1] - prefix[left]);
