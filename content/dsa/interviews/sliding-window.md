<!-- status: DRAFT | topic: sliding-window -->

# When does a variable-size sliding window fail for a subarray-sum problem?

**Status:** DRAFT

## Short answer

The common shrink-while-sum-exceeds-target pattern relies on non-negative values. Negative numbers break the monotonic relationship between extending a window and its sum.

## Detailed discussion

A variable-size window often grows its right endpoint and moves its left endpoint while a condition is violated. For a sum-at-most-target or positive-sum target pattern, correctness commonly relies on non-negative values: extending the right endpoint cannot decrease the sum, and removing the leftmost value cannot increase it. Negative values break this monotonicity, so a greedy left-pointer movement may discard a future optimal interval.

For arbitrary signed values, prefix sums transform a subarray sum into P[r]-P[l]. Depending on the exact objective, use a hash map for equal-prefix differences or a monotonic deque for shortest-subarray constraints. These are different problems and need their own invariants; “use prefix sums” alone is not a complete algorithm.

The standard fixed-window technique is O(n) because each endpoint advances at most n times. State the value assumptions and whether the window condition is monotone before claiming this complexity/correctness pattern.

**Common mistake:** Applying a positive-number sliding-window proof to arrays containing negative values.


## Follow-up prompts

How can prefix sums and a monotonic deque solve cases that do not meet the non-negative assumption?
