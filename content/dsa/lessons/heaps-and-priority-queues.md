<!-- status: DRAFT | topic: heaps-and-priority-queues | level: INTERMEDIATE | source_review: PENDING -->

# Heaps and Priority Queues — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — Binary Heaps](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 8: Binary Heaps (verify exact note sections)

# Heaps and Priority Queues

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

A binary heap is a complete binary tree usually stored in an array. In a min-heap every parent key is no greater than its children; in a max-heap the direction is reversed. The array layout makes parent/child indices arithmetic. A heap is not a fully sorted array: it guarantees only the parent-child order, so the root is the extremal item but arbitrary search remains linear.

## Algorithm or data-structure workflow

Insert by appending a new leaf, then sift it upward while it violates the heap property. Remove the root by moving the final array element to the root, removing the last slot, and sifting downward with the better child. Build a heap bottom-up by sifting down internal nodes in reverse order.

## Correctness invariant

Every parent-child relation satisfies the chosen min-heap or max-heap property, and the array corresponds to a complete binary tree.

## Worked trace

For a min-heap array [2, 5, 4, 9, 7], the root 2 is no larger than children 5 and 4; node 5 is no larger than 9 and 7. The remaining values need not be globally sorted.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(1) to inspect the root |
| Average / expected time | O(log n) insert and remove-root |
| Worst-case time | O(log n) insert/remove-root; O(n) build-heap |
| Auxiliary space | O(1) auxiliary for in-place array operations; O(n) storage for n items |

Bottom-up build-heap is O(n), not O(n log n), because most nodes are near the leaves and move only a short distance. Priority-queue implementations may support decrease-key or lazy duplicate entries with different trade-offs.

## Common mistakes and edge cases

Assuming a heap is fully sorted; using the wrong child when sifting down; mixing zero-based and one-based formulas; forgetting to restore the heap after root removal.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V24)

### A heap is a partial order, not a sorted array

In a binary min-heap, every parent key is no greater than either child key. This guarantees that the minimum is at the root, but it does not order siblings or entire levels. Peek is O(1); insert and remove-min are O(log n) because an element moves along a root-to-leaf path. A max-heap reverses the comparison. Array storage uses parent/child index formulas, but those formulas differ between zero-based and one-based conventions—write them down before coding.

Bottom-up heap construction is O(n), not O(n log n). Most nodes are near the leaves and require only a small sift-down; summing their heights gives a linear bound. Repeated insertion of n values costs O(n log n). For the k largest elements, a min-heap of size k can process n values in O(n log k) time and O(k) space; alternatively, sorting all values costs O(n log n) and may be simpler when n is modest.

### Comparator and stability decisions

A priority queue is not stable unless a tie-breaker is included. When equal priorities must preserve insertion order, attach a monotonically increasing sequence number and compare `(priority, sequence)`. A comparator must define a consistent strict ordering; an inconsistent comparator can break heap operations. Do not mutate an item's priority while it is inside a heap unless the heap is updated/rebuilt. Test empty removal, one item, equal priorities, ascending/descending input and the boundary k=0, k=1 and k=n.
