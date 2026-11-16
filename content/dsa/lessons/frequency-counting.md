<!-- status: DRAFT | topic: frequency-counting | level: BEGINNER | source_review: PENDING -->

# Frequency Counting and Grouping — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — Hashing](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 4: Hashing (verify exact note sections)

# Frequency Counting and Grouping

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

Frequency counting maps each distinct value to the number of times it occurs. If the value domain is small and known, an array of counters can be faster and more compact than a hash map. For a large or unknown domain, a map provides flexible keys. A count map can support duplicate detection, majority checks, grouping, anagram signatures and streaming statistics.

## Algorithm or data-structure workflow

Initialize an empty counter. Scan each input value and increment its count. A second pass can preserve first-occurrence order or select elements by count. If only a fixed alphabet is valid, map each symbol to a bounded counter index and validate input before indexing.

## Correctness invariant

After processing the first i items, the stored count for every key equals its number of occurrences in that processed prefix.

## Worked trace

For [a, b, a, c, b, a], after scanning the first four items the map is {a:2, b:1, c:1}; after all items it is {a:3, b:2, c:1}.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(n) time for counting an n-item input |
| Average / expected time | O(n) expected with a hash map |
| Worst-case time | O(n²) in a collision-degraded hash map; O(n + k) with a direct counter over range k |
| Auxiliary space | O(u) for u distinct keys, or O(k) for a fixed key domain |

A map-based frequency pass is expected linear time under suitable hashing. Deterministic ordered maps may add a log u factor. The chosen iteration strategy determines whether output order is stable or deterministic.

## Common mistakes and edge cases

Using a counter index before validating the character domain; confusing most-frequent with first-seen; relying on unspecified map iteration order; integer overflow for very large counts.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V24)

### Separate the frequency invariant from output ordering

After scanning the first i input items, a frequency table should contain exactly the count of each key in that prefix. This invariant is independent of how results are later ordered. A hash map is convenient for a large or unknown key domain; a fixed counter array is simpler when the input domain is small and bounded. For arbitrary strings, define equality and normalization first: case-folded text, raw code points and normalized Unicode strings can produce different groups.

A frequency map does not guarantee deterministic iteration order across all languages or runtimes. If the output contract requires alphabetical order, first-seen order or a tie-break on the key, sort explicitly or maintain a separate order structure. To rank keys by descending frequency with a lexicographic tie-break, the comparator must include both fields. Sorting u distinct keys costs O(u log u), often dominating the O(n) counting pass.

### Avoid invalid counter assumptions

A direct-address counter must check that an input value maps inside the allocated range; otherwise a negative value can become an invalid index or an out-of-bounds access. Counts need a type large enough for n. In streaming systems, exact counts require O(u) state; approximate sketches trade exactness for bounded memory and must not be presented as exact. Test empty input, one distinct key, all-unique keys, tied frequencies, case variants, Unicode forms and very large counts.
