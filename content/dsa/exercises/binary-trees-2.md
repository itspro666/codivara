<!-- status: DRAFT | topic: binary-trees | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Check height balance

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Determine whether every node in a binary tree has left and right subtree heights that differ by at most one.

## Input format

Read the first line as n, the number of serialization tokens (including #). The second line contains exactly n tokens. The root is the first token. Then, for each non-null parent in breadth-first order, child slots are read left then right; integer tokens create nodes and # means that slot is null. A missing interior child slot must be written as #; only trailing null child slots after the final provided token may be omitted. If the root token is #, the tree is empty. Values must be valid signed 32-bit integers. No extra tokens are allowed.
## Output format

Print BALANCED or UNBALANCED.

## Constraints

- At most 100,000 non-null nodes.
- n counts all serialization tokens, including # markers; n is at most 200,001.
- The serialized input must describe a structurally valid binary tree.

## Sample input

```text
7
1 2 3 4 5 # #
```

## Expected sample output

```text
BALANCED

```

## Hints

1. A naive height call at every node can repeat work.
2. Return both height and a failure sentinel in one postorder pass.

## Guided solution (DRAFT)

Compute a subtree height while propagating an unbalanced sentinel as soon as a child fails. At each node compare the two returned heights; if their absolute difference exceeds one, return the sentinel. This visits each node once rather than recomputing subtree heights.

**Time complexity:** O(n).  
**Auxiliary space:** O(h) recursion.


## Correctness, proof, and edge-case walkthrough (V28)

A bottom-up postorder computation should return either the subtree height or an unbalanced sentinel. The empty subtree has height zero. For a non-empty node, obtain the two child results; if either child is already unbalanced, propagate the sentinel immediately. Otherwise, if the absolute height difference exceeds one, return the sentinel; if not, return one plus the larger child height. By induction, every finite returned height is the true height of a balanced subtree. A sentinel means that subtree already violates the balance condition. The root result therefore classifies the entire tree correctly.

Computing heights independently from every node can repeatedly traverse the same descendants and degrade to `O(n²)` on a skewed tree. The postorder sentinel approach processes each node once. Since the maximum number of nodes is large, an iterative postorder variant may be needed where recursion depth is unsafe. Keep the meaning of height consistent: this contract measures height in nodes, with an empty subtree at zero; using edges instead shifts every value but not the absolute difference if used consistently.

**Boundary review.** An empty tree and a single node are balanced. Test a perfectly balanced tree, a chain of three or more nodes, a tree where imbalance is only deep in one subtree, and a node whose child heights differ by exactly one (still balanced). Malformed serialization must be rejected before evaluating balance.

**Complexity.** Each node's height is computed once: `O(n)` time and `O(h)` recursive stack space, or an explicit stack for deep trees.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
