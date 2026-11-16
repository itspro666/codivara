<!-- status: DRAFT | topic: monotonic-stack | level: ADVANCED | source_review: PENDING -->

# Monotonic Stack and Queue — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [CP-Algorithms — Data structures and monotonic techniques](https://cp-algorithms.com/)  
**Section to verify:** Data structures and range-query techniques; verify the specific monotonic-stack treatment for the chosen problem

# Monotonic Stack and Queue

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

A monotonic stack stores candidates in increasing or decreasing order. When a new value arrives, elements that can no longer be answers are removed from the top. Each index is pushed once and popped at most once, which often turns a nested-looking scan into O(n) total work. A monotonic deque adds removal from the front, making it useful for fixed-width sliding maxima or minima.

## Algorithm or data-structure workflow

Choose whether the required answer is next greater or next smaller and decide whether equality should remove an existing candidate. Scan left-to-right or right-to-left consistently. Pop candidates that are dominated by the current element; the remaining top is the nearest valid candidate. Push the current index after answering its query.

## Correctness invariant

Stack indices remain in the chosen monotonic order and represent unresolved positions whose answer has not yet been found. Every popped position is resolved or permanently dominated under the problem's comparison rule.

## Worked trace

For [2, 1, 2, 4], scanning for next greater to the right: 2 waits; 1 waits above it; 2 resolves 1; 4 resolves both earlier 2 values. The final 4 has no greater value to its right.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(n) total operations |
| Average / expected time | O(n) total operations |
| Worst-case time | O(n) total operations because each index is pushed and popped at most once |
| Auxiliary space | O(n) for the stack/deque and output |

A single iteration can pop O(n) items, but aggregate work remains O(n). The exact comparison (>, >=, <, <=) encodes duplicate handling and must match the prompt.

## Common mistakes and edge cases

Popping on equality when duplicates must remain distinct; storing values when indices are needed for distances; forgetting to expire indices outside a sliding window; claiming each loop iteration is O(1) without the amortized argument.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V25)

### State what remains unresolved on the stack

A monotonic stack stores indices or values in a nondecreasing or nonincreasing order. For next-greater-element, when the current value is greater than the value at the top index, the current position is the first later position that resolves that top index; pop it and record the distance or answer. Continue until the stack is empty or its top is not smaller, then push the current index. Each index is pushed once and popped at most once, so the total number of stack operations is O(n), even though a single iteration may pop many items.

Use indices when output depends on distance or when equal values at different positions must remain distinguishable. The comparison operator controls duplicate behavior: `>` asks for a strictly greater value, while `>=` allows equal values to resolve the top. For sliding-window maxima, a deque is often more suitable because old indices must expire from the front while dominated values leave the back.

### Prove the amortized bound

A nested while loop does not automatically mean O(n²). Charge one push to each input index and one pop to the unique earlier index removed; there can be at most n of each. The total work is O(n). Test strictly increasing, strictly decreasing, all-equal, alternating peaks/valleys, window size one and window size n. State whether a missing next-greater result is encoded as zero, -1 or an empty optional.
