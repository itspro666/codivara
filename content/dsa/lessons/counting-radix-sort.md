<!-- status: DRAFT | topic: counting-radix-sort | level: ADVANCED | source_review: PENDING -->

# Counting and Radix Sort — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — Linear Sorting](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 5: Linear Sorting (counting sort and radix sort; verify exact note sections)

# Counting and Radix Sort

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

Comparison sorting has an Ω(n log n) lower bound in the general comparison model. Counting sort avoids pairwise comparisons when keys are integers in a manageable range: it counts occurrences, computes cumulative positions, and places records into output. Radix sort processes keys digit by digit; each digit pass must be stable so earlier, less-significant digit ordering is preserved.

## Algorithm or data-structure workflow

Counting sort: determine the key range, count each key, compute cumulative counts, then place input elements into output in reverse input order when stable placement is needed. LSD radix sort: choose a base, stably sort by the least-significant digit, then each next digit until all digits are processed.

## Correctness invariant

After processing digit position p in LSD radix sort, the sequence is ordered by the p least-significant digits. Stability of each pass preserves the ordering established by earlier passes.

## Worked trace

For [21, 13, 12, 23] in base 10, the ones-digit stable pass yields [21, 12, 13, 23]. Sorting that result stably by tens yields [12, 13, 21, 23].

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | Counting sort O(n + k); radix sort O(d(n + b)) |
| Average / expected time | O(n + k) for counting sort; O(d(n + b)) for radix sort |
| Worst-case time | Same asymptotic bounds when the key range k, digit count d and base b are as specified |
| Auxiliary space | O(n + k) for stable counting sort; O(n + b) working memory per radix digit pass |

k is the key-range size, d the number of digits, and b the digit base. If k is much larger than n, counting sort can be wasteful. Negative values and variable-length strings need explicit normalization or a suitable digit/key mapping.

## Common mistakes and edge cases

Treating counting sort as independent of key range; using an unstable digit pass in LSD radix sort; overflowing cumulative counts; forgetting to preserve the association between a key and its record payload.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V24)

### Counting sort is a frequency table plus prefix positions

For keys in a known integer range `[min, max]`, allocate `k = max - min + 1` counters and map value x to index `x - min`. Count each value, then either emit each key its recorded number of times or compute prefix sums that identify each key's output range. The complexity is O(n+k) time and O(k) extra space. It is attractive when k is not much larger than n; if the key range is enormous or sparse, a comparison sort or map-based strategy may be more appropriate. Compute the range in a wider type to avoid overflow in `max-min+1`.

A stable counting-sort variant uses cumulative counts as end positions and traverses the input from right to left, placing each record into its final slot and decrementing the count. Right-to-left placement is what preserves the relative order of equal keys. Stability matters when sorting records by multiple fields: stable sorting by a secondary key and then a primary key can produce lexicographic ordering.

### Radix sort depends on stable passes

Least-significant-digit radix sort processes one digit position at a time. Each pass must be stable so that ordering established by less-significant digits is preserved while a more-significant digit is processed. For d passes and base b, a stable counting pass gives O(d(n+b)) time and O(n+b) space. Signed integers need a deliberate normalization or sign partition; treating their bit patterns as ordinary nonnegative magnitudes can place negatives incorrectly. Test empty input, repeated keys, negative values if supported, large sparse ranges, digit-width limits and records with equal keys.
