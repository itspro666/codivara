<!-- status: DRAFT | topic: monotonic-stack -->

# Why can a monotonic-stack algorithm be O(n) even with a while loop inside a for loop?

**Status:** DRAFT

## Short answer

Each index is pushed once and popped at most once. Although one iteration can pop many indices, the total number of pops over the entire run is bounded by the number of pushes, giving O(n) aggregate work.

## Detailed discussion

Each index is pushed once and popped at most once. Although one iteration can pop many indices, the total number of pops over the entire run is bounded by the number of pushes, giving O(n) aggregate work.

Core reasoning: A monotonic stack stores candidates in increasing or decreasing order. When a new value arrives, elements that can no longer be answers are removed from the top. Each index is pushed once and popped at most once, which often turns a nested-looking scan into O(n) total work. A monotonic deque adds removal from the front, making it useful for fixed-width sliding maxima or minima.

Trade-offs and limits: A single iteration can pop O(n) items, but aggregate work remains O(n). The exact comparison (>, >=, <, <=) encodes duplicate handling and must match the prompt.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

How does equality handling affect next-greater answers? When is a deque needed instead of a stack?
