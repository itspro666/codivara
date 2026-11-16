<!-- status: DRAFT | topic: two-pointers | level: BEGINNER -->

# Two Pointers — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare — 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/)  
**Section to verify:** Algorithm design and performance analysis

# Two pointers

Two pointers are indices or references that move through a sequence. The technique is useful when the problem structure lets you discard or finalize part of the search space after each comparison.

## Opposite-direction pattern
For a sorted array and target sum, begin at the left and right ends. If the sum is too small, move the left pointer right; if too large, move the right pointer left. Sorted order proves that the discarded endpoint cannot participate in a solution with the current opposite endpoint. Each pointer moves only inward, so the scan is O(n) time and O(1) extra space.

## Same-direction pattern
A slow pointer can mark the end of a retained region while a fast pointer scans the remainder. This is useful for in-place filtering, removing duplicates from sorted arrays, and partition-like operations.

## Preconditions and pitfalls
The sorted two-sum argument depends on sorted input. For an unsorted array, either sort a copy (changing complexity and possibly index semantics) or choose another strategy such as hashing. Be careful with duplicate values and whether the task asks for values or original indices.

## Practice prompt
Given a sorted non-decreasing array, determine whether any pair of distinct positions sums to a target. Explain why moving the left or right pointer is safe.

## Advanced reasoning workshop (V23)

### Prove each pointer move is safe

For a sorted array and target sum, begin at the smallest and largest remaining values. If their sum is too small, the left value paired with any value at or before the current right endpoint is no larger, so the current left position cannot participate in a valid pair; advancing left is safe. If the sum is too large, the right value paired with any value at or after the current left endpoint is no smaller, so the current right position can be discarded. The interval of candidate pairs shrinks until a match is found or no pair remains. The proof depends on sorted order and arithmetic that does not overflow.

### Same-direction pointers

A slow pointer can mark the next write position while a fast pointer scans each input item. For in-place duplicate removal from a sorted array, the prefix before slow contains the unique values already retained. The fast pointer advances through every item and slow advances only when a new retained value is found. This gives Θ(n) time and O(1) extra storage.

Do not transfer the sorted two-sum proof to unsorted input. Sorting first changes the cost to O(n log n) and can destroy original-index information unless indices are carried along. For a linked list, slow/fast pointers can detect cycles because the faster pointer eventually laps the slower one in a finite cycle.
