<!-- status: DRAFT | topic: heaps-and-priority-queues -->

# Why is building a heap bottom-up O(n), not O(n log n)?

**Status:** DRAFT

## Short answer

Most nodes are near the leaves and can move down only a small number of levels. Summing the work by node height gives a linear total, unlike inserting n items individually, which costs O(n log n) in the usual bound.

## Detailed discussion

Most nodes are near the leaves and can move down only a small number of levels. Summing the work by node height gives a linear total, unlike inserting n items individually, which costs O(n log n) in the usual bound.

Core reasoning: A binary heap is a complete binary tree usually stored in an array. In a min-heap every parent key is no greater than its children; in a max-heap the direction is reversed. The array layout makes parent/child indices arithmetic. A heap is not a fully sorted array: it guarantees only the parent-child order, so the root is the extremal item but arbitrary search remains linear.

Trade-offs and limits: Bottom-up build-heap is O(n), not O(n log n), because most nodes are near the leaves and move only a short distance. Priority-queue implementations may support decrease-key or lazy duplicate entries with different trade-offs.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

Why is arbitrary search in a heap O(n)? How does a priority queue differ from a sorted array?
