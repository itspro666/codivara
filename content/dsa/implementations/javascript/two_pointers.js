const values = [1, 2, 4, 6, 10], target = 10;
let left = 0, right = values.length - 1, answer = [-1, -1];
while (left < right) { const sum = values[left] + values[right]; if (sum === target) { answer = [left, right]; break; } if (sum < target) left++; else right--; }
console.log(answer.join(' '));
