<!-- status: DRAFT | topic: tree-traversals | difficulty: BEGINNER | machine_io_candidate: true -->

# Level-order traversal

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Print the nodes of a binary tree by level from left to right.

## Input format

Read the first line as n, the number of serialization tokens (including #). The second line contains exactly n tokens. The root is the first token. Then, for each non-null parent in breadth-first order, child slots are read left then right; integer tokens create nodes and # means that slot is null. A missing interior child slot must be written as #; only trailing null child slots after the final provided token may be omitted. If the root token is #, the tree is empty. Values must be valid signed 32-bit integers. No extra tokens are allowed.
## Output format

Print all non-null keys in level-order.

## Constraints

- At most 100,000 non-null nodes.
- n counts all serialization tokens, including # markers; n is at most 200,001.
- The serialized input must describe a structurally valid binary tree.

## Sample input

```text
7
4 2 6 1 3 # 7
```

## Expected sample output

```text
4 2 6 1 3 7

```

## Hints

1. Use a FIFO queue.
2. Enqueue non-null children when a node is removed.

## Guided solution (DRAFT)

Initialize a queue with the root if it exists. Repeatedly dequeue, emit the node, then enqueue its non-null left and right children. This visits each node once and uses memory proportional to the maximum width of the tree.

**Time complexity:** O(n).  
**Auxiliary space:** O(w), where w is maximum level width.


## Correctness, proof, and edge-case walkthrough (V31)

Initialize a FIFO queue with the root when the tree is non-empty. Repeatedly remove the front node, emit its value, then enqueue its non-null left child followed by its non-null right child. FIFO order processes all nodes at depth `d` before nodes at depth `d+1`; within a level, parents are dequeued in left-to-right order and their children are enqueued left before right. Therefore the emitted sequence is exactly level order. A node is added to the queue only from its unique parent, so each valid tree node is emitted once.

The serialized input includes explicit `#` tokens for interior missing child slots. Build the tree according to the provided queue of non-null parents and left/right child-slot order, and reject malformed or unreachable extra tokens before traversal. A root token `#` represents the empty tree and should produce an empty output line. Do not enqueue null placeholders for traversal; they are serialization markers, not nodes.

**Boundary review.** Test an empty root, one node, a complete tree, a left-only chain, a right-only chain, a missing left child with a right child, duplicate node values, and the maximum node count. Confirm children are enqueued left before right.

**Complexity.** Each node is enqueued and removed once: `O(n)` time and `O(w)` queue space, where `w` is the maximum tree width.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
