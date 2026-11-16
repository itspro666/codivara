<!-- status: DRAFT | topic: hash-tables -->

# Why is hash-table lookup expected O(1) but worst-case O(n)?

**Status:** DRAFT

## Short answer

Expected constant-time behavior relies on a suitable distribution of keys and controlled load factor. Severe collisions can force a search through many entries.

## Detailed discussion

A hash table maps a key to a bucket using a hash function. Collisions are unavoidable in general because many possible keys map into a finite bucket array. Chaining stores multiple entries per bucket; open addressing probes alternative slots. Expected lookup can be O(1) when hashes distribute keys adequately and the load factor is controlled, but adversarial or pathological collisions can make a lookup O(n).

A correct key contract is essential: equal keys must have equal hash codes, and equality must remain stable while a key is stored. If a key's hash-relevant fields mutate after insertion, lookup may search the wrong bucket. Resizing repositions entries into a larger bucket array; the individual resize is O(n), while geometric growth can make insertion amortized O(1).

**Trade-offs:** Hash tables do not inherently preserve sorted order. Tree-based maps provide ordered traversal and typically O(log n) operations; a sorted array can provide O(log n) lookup but costly insertion.

**Common mistake:** Presenting expected O(1) as an unconditional worst-case guarantee or violating the equality/hash contract.


## Follow-up prompts

What contract must hashCode and equals satisfy? How does resizing affect amortized cost?
