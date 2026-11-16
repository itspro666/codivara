<!-- status: DRAFT | topic: prefix-sums | level: INTERMEDIATE | source_review: PENDING -->

# Prefix Sums — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — algorithmic techniques](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 1: Mathematical modeling and problem solving; verify the prefix-sum example in supporting recitation notes

# Prefix Sums

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

For an array a, define prefix[0]=0 and prefix[i+1]=prefix[i]+a[i]. Then the sum of the half-open range [l,r) is prefix[r]−prefix[l]. Building the prefix array takes one pass; each static range-sum query then takes O(1). The convention [l,r) avoids special cases for a range starting at index zero.

## Algorithm or data-structure workflow

Allocate a prefix array of length n+1. Set prefix[0] to the identity value 0. For each position i, compute prefix[i+1] from prefix[i] and a[i]. For inclusive query [l,r], return prefix[r+1]−prefix[l]. Validate query bounds and choose a numeric type large enough for cumulative sums.

## Correctness invariant

prefix[i] equals the sum of the first i input elements. This is true for i=0 and remains true after adding the next element.

## Worked trace

For [3, -1, 4, 2], prefix is [0, 3, 2, 6, 8]. The sum of inclusive indices 1 through 3 is prefix[4]−prefix[1] = 8−3 = 5.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(n) preprocessing and O(1) per static range query |
| Average / expected time | O(n + q) for n input elements and q queries |
| Worst-case time | O(n + q) for n input elements and q queries |
| Auxiliary space | O(n) for the prefix array; can be O(1) extra if only a single running total is needed |

A basic prefix array does not support arbitrary point updates efficiently; a Fenwick or segment tree may be better when updates and queries are mixed. Prefix differences also support frequency/counting transformations.

## Common mistakes and edge cases

Off-by-one errors between inclusive and half-open ranges; integer overflow; applying static prefix sums when point updates are frequent; assuming prefix sums solve every subarray condition without an additional data structure.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V25)

### Prefix sums turn a range into two boundaries

Define P[0]=0 and P[i+1]=P[i]+a[i]. Then the inclusive range sum from l through r is `P[r+1]-P[l]`; the exclusive endpoint makes empty prefixes and whole-array queries consistent. Build P in Θ(n) time and answer each static range-sum query in Θ(1). Validate `0 <= l <= r < n` before using the formula. If the contract uses one-based indexing, translate once at the input boundary rather than mixing conventions in the core algorithm.

For counting subarrays with sum k when values may be negative, maintain a running prefix sum S and a frequency map of earlier prefix sums. At each position, add the count of `S-k` already seen, then increment the count of S. Seed the map with `{0:1}` so a subarray starting at index zero is counted. This yields expected O(n) time with a hash map; a two-pointer sliding window is not valid for arbitrary negative values because extending a window can decrease its sum.

### Updates change the data-structure choice

A static prefix array becomes stale after an element update. For point updates and range sums, a Fenwick tree or segment tree supports updates and queries in O(log n). Prefix accumulation can overflow even when every individual value fits, so choose a sufficiently wide sum type. Test empty arrays, full-range and singleton queries, negative values, repeated prefix sums, invalid boundaries and maximum aggregate magnitude.
