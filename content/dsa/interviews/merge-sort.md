<!-- status: DRAFT | topic: merge-sort -->

# Why is merge sort stable when ties are taken from the left half?

**Status:** DRAFT

## Short answer

The left half contains elements that appeared earlier in the original sequence. Choosing the left item first when keys are equal preserves their original relative order during the merge, and recursive stability preserves that property within each half.

## Detailed discussion

The left half contains elements that appeared earlier in the original sequence. Choosing the left item first when keys are equal preserves their original relative order during the merge, and recursive stability preserves that property within each half.

Core reasoning: Merge sort is a divide-and-conquer comparison sort. It splits the sequence into smaller parts until subproblems contain at most one item, then merges sorted halves by repeatedly taking the smaller front item. The merge operation is linear in the number of items being merged. A stable implementation chooses from the left half when keys compare equal.

Trade-offs and limits: Merge sort's comparison count has a guaranteed O(n log n) bound and it can be stable. Linked-list variants can merge with less auxiliary array storage. External merge sort is useful when data exceeds memory.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

How does merge sort compare with quicksort in memory use and worst-case time?
