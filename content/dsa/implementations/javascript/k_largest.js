const values = [4, 1, 9, 2, 8, 5, 3], k = 3;
values.sort((a, b) => b - a);
console.log(values.slice(0, k).join(' '));
