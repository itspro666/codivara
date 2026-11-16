function quickSort(a) { if (a.length < 2) return a; const pivot = a[Math.floor(a.length / 2)], left = [], equal = [], right = []; for (const value of a) { if (value < pivot) left.push(value); else if (value > pivot) right.push(value); else equal.push(value); } return [...quickSort(left), ...equal, ...quickSort(right)]; }
console.log(quickSort([4, 2, 4, 1, 9, 2, 5]).join(' '));
