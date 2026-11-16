const counts = new Map();
for (const word of ["banana", "apple", "banana"]) counts.set(word, (counts.get(word) ?? 0) + 1);
for (const word of [...counts.keys()].sort()) console.log(`${word}:${counts.get(word)}`);
