function mergeSort(a) { if (a.length < 2) return a; const m = Math.floor(a.length / 2), left = mergeSort(a.slice(0, m)), right = mergeSort(a.slice(m)), out = []; let i = 0, j = 0; while (i < left.length && j < right.length) out.push(left[i] <= right[j] ? left[i++] : right[j++]); return out.concat(left.slice(i), right.slice(j)); }
console.log(mergeSort([5, 2, 4, 6, 1, 3]).join(' '));
