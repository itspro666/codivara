<!-- status: DRAFT | topic: binary-search-trees | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Validate a BST

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given a binary tree in level-order form with null markers, determine whether it satisfies strict binary-search-tree ordering.

## Input format

Read the first line as n, the number of serialization tokens (including #). The second line contains exactly n tokens. The root is the first token. Then, for each non-null parent in breadth-first order, child slots are read left then right; integer tokens create nodes and # means that slot is null. A missing interior child slot must be written as #; only trailing null child slots after the final provided token may be omitted. If the root token is #, the tree is empty. Values must be valid signed 32-bit integers. Duplicate keys are invalid under strict BST ordering. No extra tokens are allowed.
## Output format

Print VALID or INVALID.

## Constraints

- At most 100,000 non-null nodes.
- n counts all serialization tokens, including # markers; n is at most 200,001.
- The serialized input must describe a structurally valid binary tree.

## Sample input

```text
7
8 3 10 1 6 # 14
```

## Expected sample output

```text
VALID

```

## Hints

1. Carry an allowed lower and upper bound down the tree.
2. A left child inherits the upper bound; a right child inherits the lower bound.

## Guided solution (DRAFT)

Validate recursively with a half-open or explicit strict range. A node must be greater than its lower bound and less than its upper bound; pass the node key as the new bound to each child. This catches a value that is incorrectly placed deep in a subtree even when it satisfies its immediate parent's comparison.

**Time complexity:** O(n).  
**Auxiliary space:** O(h) recursive stack.


## Correctness, proof, and edge-case walkthrough (V28)

A node is valid only relative to every ancestor, not just its parent. Carry a strict lower and upper bound down the recursion. At a node with key `x`, require `lower < x < upper`. Its left subtree receives `(lower, x)` and its right subtree receives `(x, upper)`. By induction, if both subtrees satisfy their inherited ranges and the node itself lies inside its range, every key in the complete subtree satisfies the global BST ordering rule. This catches a misplaced descendant that is locally smaller than its parent but violates a more distant ancestor bound.

The bounds must be wider than the signed 32-bit key domain (or represented as optional values) so a legal key equal to the minimum or maximum 32-bit integer is not rejected by a colliding sentinel. The contract is strict: duplicate keys are invalid. An empty tree is valid because there is no node that violates the ordering rule. The serialization parser must also reject malformed/unreachable node tokens before applying the ordering check; a valid BST result assumes the input first describes a structurally valid tree.

**Boundary review.** Check an empty tree, a one-node tree, a legal left/right pair, a duplicate key, a deep descendant that violates an ancestor's bound, and minimum/maximum signed 32-bit keys. Test left- and right-skewed trees.

**Complexity.** Each node is visited once, so validation is `O(n)`; recursive stack space is `O(h)` and can become `O(n)` for a skewed tree. An explicit stack avoids language call-stack exhaustion.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
