<!-- status: DRAFT | machine_io_candidate: true | topic: linked-lists | difficulty: INTERMEDIATE -->

# Detect a cycle

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Determine whether a singly linked list contains a cycle.

## Constraints

Do not modify the list.

## Example description

A list whose tail points to its second node returns true.


## Input format

Read n cycleIndex followed by n integer node values. cycleIndex is the zero-based index that the tail links to, or -1 when the list has no cycle.

## Output format

Print YES when a cycle exists; otherwise print NO.

## Sample input

```text
4 1
3 2 0 -4
```

## Expected sample output

```text
YES
```


## Correctness, proof, and edge-case walkthrough (V30)

Use two references that advance at different rates: `slow` moves one link and `fast` moves two links per iteration. If the list ends, `fast` or `fast.next` becomes null and no cycle exists. If a cycle exists, both references eventually enter it. Once inside a cycle of length `c`, the relative position changes by one modulo `c` on each iteration because fast advances one node farther than slow; therefore they must meet within at most `c` further iterations. Check for null before dereferencing `fast.next.next`.

The input's `cycleIndex` describes construction: when it is `-1`, the tail remains null-terminated; otherwise the tail points to the node at that zero-based index. The values themselves do not determine cycle membership, so duplicate values must not be used as a visited marker. Floyd's algorithm detects the cycle without modifying links and without allocating a set of node references. For an empty list there is no tail to connect.

**Boundary review.** Test `n=0`, one node without a cycle, one node pointing to itself, a two-node cycle, a tail pointing to the head, a tail pointing to an interior node, duplicate node values in an acyclic list, and a long acyclic chain. Validate `cycleIndex` is either `-1` or in `[0,n)`.

**Complexity.** Each pointer advances at most a constant number of steps per loop iteration; time is `O(n)` and auxiliary space is `O(1)`.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Use slow and fast pointers.
2. If they meet, there is a cycle; if fast reaches null, there is not.

## Guided solution (DRAFT)

Floyd's tortoise-and-hare algorithm uses O(n) time and O(1) extra space.
