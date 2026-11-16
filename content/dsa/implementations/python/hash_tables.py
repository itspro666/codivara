from collections import Counter
words = ["banana", "apple", "banana"]
for word in sorted(Counter(words)):
    print(f"{word}:{Counter(words)[word]}")
