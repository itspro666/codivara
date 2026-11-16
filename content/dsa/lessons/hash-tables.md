<!-- status: DRAFT | topic: hash-tables | level: BEGINNER -->

# Hash Tables, Maps, and Sets — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [Open Data Structures](https://opendatastructures.org/)  
**Section to verify:** Hash tables, hash codes, and dictionary implementations

# Hash tables, maps, and sets

A hash table maps a key to a bucket using a hash function. A map stores key-value associations; a set stores unique keys. Collisions occur when different keys map to the same bucket and must be handled by a strategy such as chaining or open addressing.

## Complexity
Insert, lookup, and removal are expected O(1) under a suitable hash distribution and controlled load factor. Worst-case operations can be O(n) when many keys collide or the table degrades. Resizing costs O(n) for that operation but is usually amortized across insertions.

## Equality contract
Keys that compare equal must produce the same hash value. Keys should not change in a way that affects their hash while stored. The exact contract and API differ across languages.

## When to use hashing
Frequency counting, duplicate detection, grouping, memoization, and two-sum lookup are common examples. If deterministic order or range queries are required, an ordered tree or sorted structure may be a better fit.

## Practice prompt
Return the first value that appears twice in an array. Use a set and explain why the expected running time is O(n), while the worst-case guarantee is not O(n) for every hash-table implementation.

## Advanced reasoning workshop (V23)

### Equality and hashing form one contract

A key type must obey the rule that equal keys have equal hash values. The reverse is not required: two unequal keys may collide and must still be distinguished by equality. If a key is mutated after insertion and the mutation changes its hash or equality behavior, the table may no longer find it in the bucket where it was stored. Prefer immutable keys or fields with stable equality/hash semantics.

### Expected cost is conditional

With a well-distributed hash function and a controlled load factor, lookup, insert and delete are expected Θ(1). This is not an unconditional worst-case guarantee: many collisions can make one operation Θ(n). Resizing reduces the load factor but costs Θ(n) when the table rehashes its entries; implementations amortize that cost over a sequence of updates. Open-addressed tables also need a deletion strategy such as tombstones so that a deleted slot does not prematurely terminate a later search probe.

Use a hash table for repeated membership tests, frequency counts and key-to-value association when expected constant-time access is useful. Consider ordered trees when sorted iteration, predecessor/successor queries or deterministic logarithmic bounds are required. Validate duplicate-key policy, collision behavior, null-key support and worst-case adversarial inputs for the chosen language/runtime.
