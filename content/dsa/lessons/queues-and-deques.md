<!-- status: DRAFT | topic: queues-and-deques | level: BEGINNER -->

# Queues and Deques — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [Open Data Structures](https://opendatastructures.org/)  
**Section to verify:** Queues, deques, and array/list implementations

# Queues and deques

A queue is first-in, first-out (FIFO): the earliest enqueued item is the next dequeued item. A deque supports insertion and removal at both the front and the back.

## Implementation choices
A linked queue can maintain both head and tail pointers for O(1) enqueue and dequeue. An array-backed circular queue uses a fixed or growable buffer plus front and size indices; modulo arithmetic wraps the logical tail to the beginning of the buffer. Removing index zero from a simple array list shifts remaining values and is O(n), so avoid that as a queue implementation.

## Common uses
- Breadth-first search processes vertices in layers.
- Job schedulers process work in arrival order.
- Producer-consumer pipelines buffer items between stages.
- Deques support sliding-window maximum algorithms.

## Edge cases
Test empty dequeue, full capacity, wraparound, repeated enqueue/dequeue, and the transition between empty and non-empty. If a queue grows dynamically, account for resize cost and preserve item order.

## Practice prompt
Implement a circular queue with a fixed capacity. After several dequeue and enqueue operations, verify that the logical front-to-back order remains correct even when indices wrap.

## Advanced reasoning workshop (V23)

### Ring-buffer model

A bounded circular queue stores elements in an array with a head index and a size (or head and tail indices plus an explicit full/empty distinction). The physical location of logical offset k is `(head + k) mod capacity`. Enqueue writes at the logical tail; dequeue reads at head and advances head modulo capacity. This avoids shifting the remaining elements. A zero-capacity buffer must be rejected or handled explicitly, because modulo zero is invalid.

When head and tail alone are used, equal indices can mean either empty or full; reserve one slot or store a separate size/state flag. For a dynamically growing ring buffer, resizing copies elements in logical FIFO order into a fresh array and resets head to zero. That individual resize is Θ(n), while enqueue remains amortized Θ(1) under geometric growth.

A deque supports operations at both ends. A monotonic deque can maintain candidates for a sliding maximum: remove expired indices from the front and dominated values from the back. Every index enters and leaves at most once, so total processing is Θ(n). The comparison used to discard equal values determines which duplicate index survives and must match the required output contract.
