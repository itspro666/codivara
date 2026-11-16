<!-- status: DRAFT | machine_io_candidate: true | topic: linked-lists | difficulty: BEGINNER -->

# Reverse a singly linked list

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Reverse the links of a singly linked list and return the new head.

## Constraints

The list may be empty or contain one or more nodes.

## Example description

1 -> 2 -> 3 becomes 3 -> 2 -> 1.


## Input format

Read n followed by n integer node values.

## Output format

Print the node values after reversing the list, separated by spaces. Print an empty line for an empty list.

## Sample input

```text
5
1 2 3 4 5
```

## Expected sample output

```text
5 4 3 2 1
```


## Correctness, proof, and edge-case walkthrough (V27)

Use three references: `previous`, `current`, and `next`. Initially `previous` is null and `current` is the original head. Before changing a link, save `current.next` in `next`; then point `current.next` to `previous`, advance `previous = current`, and finally `current = next`. At the start of each iteration, the prefix already visited is reversed and headed by `previous`, while `current` still begins the untouched suffix. Saving `next` before redirecting the link is what keeps the remainder reachable. When `current` becomes null, every original link has been reversed and `previous` is the new head.

The operation changes links, not node values, so duplicate values and the original relative identity of nodes are preserved. In an implementation language with manual memory management, do not free or allocate nodes during this in-place reversal. An iterative solution also avoids recursion-stack growth on a long list.

**Trace.** For `1 → 2 → 3`, the links are redirected in sequence: `1 → null`, then `2 → 1`, then `3 → 2`; the returned head is node `3`.

**Boundary review.** An empty list returns an empty list; a one-node list is unchanged; two nodes reverse once; repeated values must still be emitted the same number of times. Confirm that the output contains exactly `n` values.

**Complexity.** Each node is visited once (`O(n)` time); three references are sufficient (`O(1)` auxiliary space).
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Keep previous, current, and next references.
2. Save next before redirecting current.next.

## Guided solution (DRAFT)

Each node is visited once. Time is O(n), and the iterative pointer method uses O(1) auxiliary space.
