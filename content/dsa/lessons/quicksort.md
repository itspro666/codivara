<!-- status: DRAFT | topic: quicksort | level: INTERMEDIATE | source_review: PENDING -->

# Quicksort and Partitioning — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — Sorting](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 3: Sorting (quicksort and partitioning; verify exact note sections)

# Quicksort and Partitioning

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

Quicksort is a divide-and-conquer comparison sort. Partitioning rearranges an interval so values fall on the required side of a pivot, with one partition scheme placing the pivot into its final sorted position. The algorithm then recursively sorts the left and right regions. Balanced partitions give O(n log n) expected behavior under common pivot assumptions; repeatedly extreme partitions produce quadratic worst-case work.

## Algorithm or data-structure workflow

Choose a pivot (for example, random or median-of-three). Partition the active interval using a clearly specified scheme and duplicate-key rule. Recursively sort the strict subranges that remain. Use an iterative or tail-recursion strategy to bound stack depth when robustness matters.

## Correctness invariant

After partition completes, every element in the left region satisfies the partition relation relative to the pivot and every element in the right region satisfies the opposite relation; the pivot is not included in recursive subranges when it is already in final position.

## Worked trace

For [7, 2, 9, 4, 3] with pivot 4, a partition may place [2, 3] to the left and [7, 9] to the right. Recursively sorting those regions yields [2, 3, 4, 7, 9].

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(n log n) for balanced partitions |
| Average / expected time | O(n log n) with randomized pivots under common assumptions |
| Worst-case time | O(n²) for repeatedly unbalanced partitions |
| Auxiliary space | O(log n) expected recursion stack; O(n) worst-case stack for naive recursion; in-place partition usually uses O(1) extra array storage |

Partition schemes differ in boundary rules and returned pivot position. Three-way partitioning can handle many duplicate keys efficiently. Randomization reduces dependence on input order but does not remove the theoretical worst case.

## Common mistakes and edge cases

Incorrect recursive boundaries causing infinite recursion; failing to handle duplicates; claiming worst-case O(n log n); using a deterministic poor pivot on already ordered input.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V25)

### Partitioning establishes one local guarantee

A partition procedure rearranges a range so that elements on one side satisfy a relation to the pivot and elements on the other side satisfy the complementary relation. The exact relation depends on the partition scheme: Lomuto typically places values `<= pivot` before the final pivot position, while Hoare partition returns a split boundary and does not necessarily place the pivot at its final sorted index. Mixing the return-value assumptions of these schemes causes off-by-one errors and incorrect recursion ranges.

Quicksort's expected time is Θ(n log n) with sufficiently balanced pivots, but worst-case time is Θ(n²) when partitions repeatedly split as 0 and n−1. Randomized pivots or median sampling reduce the chance of pathological input but do not turn the worst-case guarantee into Θ(n log n). Three-way partitioning is useful when many keys equal the pivot. In-place partitioning typically uses O(log n) expected recursion stack and O(n) worst-case stack depth unless guarded by recursion-depth or smaller-side recursion techniques.

### Stability and pivot behavior

Standard quicksort is not stable. Stability requires a different implementation or extra storage. Test already sorted, reverse-sorted, all-equal, duplicate-heavy, minimum/maximum values and very small ranges. Ensure empty and singleton partitions terminate, and perform arithmetic/index calculations without overflow.
