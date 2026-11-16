<!-- status: DRAFT | topic: merge-sort | level: INTERMEDIATE | source_review: PENDING -->

# Merge Sort — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — Sorting](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 3: Sorting (merge sort; verify exact note sections)

# Merge Sort

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

Merge sort is a divide-and-conquer comparison sort. It splits the sequence into smaller parts until subproblems contain at most one item, then merges sorted halves by repeatedly taking the smaller front item. The merge operation is linear in the number of items being merged. A stable implementation chooses from the left half when keys compare equal.

## Algorithm or data-structure workflow

Split the input into left and right halves. Recursively sort each half. Merge with two indices: compare the current front values, append the smaller one, and advance that index. When one half is exhausted, append the remainder of the other half.

## Correctness invariant

During a merge, the output contains exactly the smallest elements consumed so far and is sorted. Every remaining input element is no smaller than the last emitted element.

## Worked trace

Merge [2, 7, 9] with [1, 4, 8]: choose 1, then 2, then 4, then 7, then 8, then append 9. The result is [1, 2, 4, 7, 8, 9].

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(n log n) |
| Average / expected time | O(n log n) |
| Worst-case time | O(n log n) |
| Auxiliary space | O(n) auxiliary for a typical array implementation, plus O(log n) recursion stack |

Merge sort's comparison count has a guaranteed O(n log n) bound and it can be stable. Linked-list variants can merge with less auxiliary array storage. External merge sort is useful when data exceeds memory.

## Common mistakes and edge cases

Losing an element while advancing a pointer; failing to append the remainder; using an unstable tie rule when stability is required; allocating excessive temporary arrays at every recursive level without controlling memory use.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V25)

### The merge step is where the order is established

Merge sort divides an array into two smaller ranges, sorts each range recursively, and merges the sorted ranges. During merge, maintain pointers to the next unread element in each half. Emit the smaller front item and advance its pointer; when one half is exhausted, copy the remainder of the other half. The invariant is that the output prefix is sorted and contains exactly the elements already consumed from the two input halves. Choosing from the left half when keys compare equal preserves stability.

For n elements, the recurrence is `T(n)=2T(n/2)+Θ(n)`, giving Θ(n log n) time in best, average and worst cases for the standard array algorithm. The usual array implementation uses Θ(n) auxiliary storage for merging and Θ(log n) recursion depth. Linked-list merge sort can merge by relinking nodes and may avoid an array-sized buffer. In-place variants exist but are more complex and are not the usual textbook guarantee.

### Distinguish inversion counting from sorting

An inversion is a pair i<j with a[i]>a[j]. During a merge, when a right-half value is smaller than the current left value, it forms inversions with every remaining item in the left half; add the number of remaining left items. Equal keys are not inversions under the strict definition. Test already sorted, reverse-sorted, duplicate-heavy, odd-length and empty arrays, plus count overflow when the maximum inversion count n(n−1)/2 exceeds the chosen integer type.
