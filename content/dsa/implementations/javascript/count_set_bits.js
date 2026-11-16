for (const value of [0, 7, 8, 15]) { let n = value, count = 0; while (n) { count += n & 1; n >>>= 1; } console.log(count); }
