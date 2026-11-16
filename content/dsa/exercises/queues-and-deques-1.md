<!-- status: DRAFT | machine_io_candidate: true | topic: queues-and-deques | difficulty: BEGINNER -->

# Implement a circular queue

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Implement enqueue, dequeue, front, and isEmpty for a fixed-capacity circular queue.

## Constraints

Reject enqueue when full and dequeue when empty using an explicit result.

## Example description

Capacity 3: enqueue 10, 20; dequeue returns 10; enqueue 30, 40; front returns 20.


## Input format

Read capacity q, then q commands. Commands are ENQ x, DEQ, FRONT and EMPTY. The queue starts empty.

## Output format

For ENQ print OK or FULL. For DEQ and FRONT print the value or EMPTY. For EMPTY print TRUE or FALSE. Print one response per command.

## Sample input

```text
3 7
ENQ 10
ENQ 20
FRONT
DEQ
EMPTY
DEQ
DEQ
```

## Expected sample output

```text
OK
OK
10
10
FALSE
20
EMPTY
```


## Correctness, proof, and edge-case walkthrough (V30)

Represent the queue with a fixed array, a `front` index and a `size`. The logical back position is `(front+size) mod capacity`. Enqueue writes at that position and increments size; dequeue reads the front, advances `front` modulo capacity and decrements size. `FRONT` reads without changing state. The invariant is that the `size` consecutive circular slots beginning at `front` contain the queue elements in FIFO order. Each operation preserves this invariant, including when the physical array wraps from its final slot to index zero.

Check empty and full conditions using size before reading or writing. A full enqueue must print `FULL` and leave every queue field unchanged; an empty dequeue must print `EMPTY` and leave the queue empty. A capacity of zero makes modulo arithmetic invalid, so the contract or input validator must require a positive capacity before processing commands. Duplicate values are ordinary queue entries and must not be collapsed.

**Boundary review.** Test capacity one, fill then reject, dequeue then enqueue after wraparound, several wraparounds, front without removal, repeated values, empty dequeue, empty front, and `EMPTY` before/after each transition. Compare command output line-by-line with a simple reference FIFO queue.

**Complexity.** Enqueue, dequeue, front and isEmpty each take `O(1)` time. Storage is `O(capacity)` for the fixed buffer and `O(1)` for state.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Track the front index and current size.
2. Compute the logical tail using (front + size) modulo capacity.

## Guided solution (DRAFT)

Each operation is O(1). Storage is O(capacity). Test wraparound and full/empty transitions.
