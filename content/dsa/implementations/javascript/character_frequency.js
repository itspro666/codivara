const counts = new Map(); for (const char of 'banana') counts.set(char, (counts.get(char) ?? 0) + 1);
for (const char of [...counts.keys()].sort()) console.log(`${char}:${counts.get(char)}`);
