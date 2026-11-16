<!-- status: DRAFT | topic: sliding-window | level: INTERMEDIATE -->

# Sliding Window — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare — 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/)  
**Section to verify:** Algorithmic problem solving and sequence algorithms

# Sliding window

A sliding window is a contiguous range represented by a left and right boundary. Instead of recomputing a property for every candidate range, update the current window when one element enters or leaves.

## Fixed-size window
For a window of exactly k elements, compute the first window's aggregate. Then remove the outgoing element and add the incoming element for each next position. A sum or count can be maintained in O(1) per shift, so the full scan is O(n). Validate that 1 ≤ k ≤ n.

## Variable-size window
Expand the right boundary while adding elements. When a constraint is violated, advance the left boundary and remove those elements until the window is valid again. This can be O(n) when each boundary only moves forward and the maintained state can be updated in O(1).

## Important limitation
A common minimum-length-subarray technique that shrinks while a sum is above a target relies on non-negative values. Negative numbers can make the sum increase or decrease in ways that break the monotonic argument. Choose prefix sums, a deque, or another method when the assumptions do not hold.

## Practice prompt
Find the maximum sum of any contiguous subarray of length k. Explain why each array element enters and leaves the window at most once.

## Advanced reasoning workshop (V23)

### Fixed and variable windows have different proof obligations

A fixed-width window of length k moves one position at a time. After the first window is computed, update the aggregate by removing the outgoing item and adding the incoming item. For sums, this is O(1) per shift after O(k) initialization. Check k=0, k=1, k=n and k>n according to the problem's stated contract.

A variable-width window is valid only when its condition supports a safe monotonic movement. For example, with non-negative values, extending a window cannot reduce its sum and removing its leftmost value cannot increase the sum. That property can justify shrinking a window whose sum is too large. With negative values, the same inference fails: adding a negative value can reduce a sum, and removing a negative value can increase it. A two-pointer window cannot be applied merely because the prompt mentions a contiguous subarray.

State the invariant in terms of the current [left,right] range and what the maintained aggregate represents. Decide whether boundaries are inclusive or half-open, update the aggregate exactly once for each entering/leaving item, and handle the empty-window transition. When monotonicity does not hold, consider prefix sums with a monotonic deque, binary search over an answer, or a different dynamic-programming/data-structure approach.
