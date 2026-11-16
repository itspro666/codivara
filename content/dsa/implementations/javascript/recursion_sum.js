function sum(values, index = 0) { return index === values.length ? 0 : values[index] + sum(values, index + 1); }
console.log(sum([1, -2, 3, 4, 5]));
