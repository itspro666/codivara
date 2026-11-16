<!-- status: DRAFT | topic: queues-and-deques -->

# Why should a queue not remove the first item from a dynamic array on every dequeue?

**Status:** DRAFT

## Short answer

Removing index zero shifts remaining elements and costs O(n). A linked queue or circular buffer supports O(1) dequeue.

## Detailed discussion

A queue follows FIFO order: enqueue adds at the rear and dequeue removes from the front. Removing index zero from a dynamic array shifts the remaining elements, making repeated dequeues O(n) each and potentially O(n²) across a full drain. A linked queue can maintain head and tail references, while a circular buffer reuses a fixed array by advancing front and rear indices modulo capacity.

For a circular buffer of capacity C, the physical position for logical offset k is (front+k) mod C. Track size explicitly to distinguish full from empty when front and rear indices coincide. Enqueue writes at (front+size) mod C; dequeue reads at front, then advances front modulo C and decrements size. Handle C=0 separately or disallow it by contract.

A deque supports insertion and removal at both ends. A ring buffer provides O(1) end operations while capacity remains fixed; a resizable ring buffer needs a resize policy and amortized analysis.

**Common mistake:** Using front==rear alone without defining how full and empty states are distinguished.


## Follow-up prompts

Describe how the front and size indices implement a circular queue.
