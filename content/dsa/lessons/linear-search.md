<!-- status: DRAFT | topic: linear-search | level: BEGINNER | source_review: PENDING -->

# Linear Search — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — Introduction and elementary data structures](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 1: How to solve an algorithmic problem; Lecture 2: Data Structures (verify exact note sections)

# Linear Search

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

Linear search checks each element until it finds a match or reaches the end. It works on unsorted collections and can preserve the first occurrence by scanning from left to right and returning immediately. If the target is absent, every element must be examined in the comparison model because an unseen position could contain it.

## Algorithm or data-structure workflow

Set the current index to zero. Compare the current element to the target. Return the index when equal; otherwise advance. If the index reaches the length, report not found. For a streaming collection, the algorithm can process items as they arrive without storing the full sequence.

## Correctness invariant

Before examining index i, no earlier index in [0, i) contains the target. If the scan finishes, no element contains it.

## Worked trace

Searching for 7 in [4, 2, 7, 9] compares 4, then 2, then 7, and returns index 2 without examining 9.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(1) when the first element matches |
| Average / expected time | O(n) under common position assumptions |
| Worst-case time | O(n) when the target is last or absent |
| Auxiliary space | O(1) auxiliary space for an iterative scan |

Linear search is often the correct choice for small, unsorted data or one-off searches. If many searches will be performed, sorting or an index may amortize its preprocessing cost.

## Common mistakes and edge cases

Returning a value when the contract asks for an index; missing duplicate policy; reading beyond the last index; assuming a sorted collection is required.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V25)

### Define the scan invariant and the stopping rule

A linear scan is appropriate when the data is unsorted, the collection is small, or the required answer depends on the original order. For a first-match search, after examining positions before i, the algorithm knows that none of those positions contains the target. It can safely return i as soon as equality holds; if the scan reaches n, the target is absent. For a last-match search, it must keep scanning and update the saved index each time equality holds. These are different contracts even though both use O(n) worst-case time.

For a minimum/maximum pass, maintain an aggregate over the processed prefix. Initialize from the first actual element rather than an arbitrary sentinel when values may be negative or the domain is wider than the sentinel. An empty collection needs a distinct result such as an optional value or explicit EMPTY state. A one-element collection should return that element without reading a nonexistent second position.

### Cost and early exit

The best case for a successful first-match search is Θ(1); the worst case is Θ(n) when the target is absent or last. Average comparisons depend on target distribution and position, so state the assumed distribution before giving an expected count. Do not confuse early exit with a better worst-case bound. Test empty input, first/last match, absent target, duplicates, all-negative values and an input whose size approaches the maximum constraint.
