<!-- status: DRAFT | topic: heaps-and-priority-queues | difficulty: ADVANCED | machine_io_candidate: true -->

# Merge k sorted lists

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given k sorted integer sequences, merge them into one globally sorted sequence.

## Input format

First line k; then for each sequence, a line begins with its length followed by its elements.

## Output format

Print all values in sorted order.

## Constraints

Total elements N ≤ 2×10^5; k ≤ 10^4.

## Sample input

```text
3
3 1 4 7
2 2 8
3 0 5 9
```

## Expected sample output

```text
0 1 2 4 5 7 8 9

```

## Hints

1. Insert the first element of each non-empty list into a min-heap.
2. After removing one item, add the next item from that same list.

## Guided solution (DRAFT)

Use heap entries (value,listIndex,elementIndex). Remove the smallest item, append its value, and push the next value from that source list if one remains. Every element is inserted and removed once. Include stable tie fields if output must preserve a particular list order among equal keys.

**Time complexity:** O(N log k).  
**Auxiliary space:** O(k + N) including output; O(k) working heap.


## Correctness, proof, and edge-case walkthrough (V29)

Insert the first remaining element from each non-empty list into a min-heap, tagged with its source-list index and position. The heap root is the smallest unconsumed head among all lists. Because each source list is sorted, every unconsumed element in that list is at least its current head. Thus the root is the smallest value remaining globally and is safe to append to the output. Advance only that source list and insert its next element if one exists. Repeating this argument inductively emits the complete multiset in non-decreasing order, exactly once per input element.

Empty lists contribute no heap entry; `k=0` therefore produces an empty result if admitted by the input format. Equal values may be extracted in any order unless the contract specifies stable source-order ties; the source/list/index tuple can provide a deterministic tie order. Do not insert every value initially, which would turn the working structure into an `O(N)` heap instead of an `O(k)` frontier. Validate each list length and its sorted precondition if the judge contract treats malformed input as an error.

**Boundary review.** Test no lists, all lists empty, one non-empty list, one element per list, duplicate values across lists, negative values, a single list containing all values, and `k` larger than the total element count. Confirm the output count equals the sum of list lengths.

**Complexity.** Every one of `N` values is inserted and removed once, each heap operation costs `O(log k)`, so time is `O(N log k)` and working heap space is `O(k)`, excluding the input and output buffers.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
