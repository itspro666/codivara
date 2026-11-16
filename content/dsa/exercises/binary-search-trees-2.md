<!-- status: DRAFT | topic: binary-search-trees | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Kth smallest in a BST

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given a BST and an integer k, return the kth smallest key using one-based indexing.

## Input format

First line n and k; second line gives n distinct keys to insert into an initially empty BST.

## Output format

Print the kth smallest key, or INVALID when k is outside 1..n.

## Constraints

1 ≤ n ≤ 10^5; keys are distinct.

## Sample input

```text
5 3
8 3 10 1 6
```

## Expected sample output

```text
6

```

## Hints

1. Inorder traversal visits BST keys in ascending order.
2. Stop after visiting k nodes instead of storing the entire traversal.

## Guided solution (DRAFT)

Perform iterative inorder traversal with an explicit stack. Push the full left chain, pop the next node, decrement k, and return its key when k reaches zero; then move to its right child. Building an ordinary unbalanced BST can itself take O(n²) in the worst case, so distinguish build cost from query cost.

**Time complexity:** O(n) including a traversal; O(h + k) until the answer is reached.  
**Auxiliary space:** O(h) stack.


## Correctness, proof, and edge-case walkthrough (V28)

An inorder traversal of a strict BST visits keys in increasing order: every left subtree key is smaller than its node, then the node is visited, then every right subtree key is larger. Therefore the kth node visited by inorder traversal is exactly the kth smallest key under one-based indexing. Use an explicit stack: push the current node and its full left chain, pop the next node, decrement the remaining rank, and return its key when the rank reaches zero; then continue from its right child.

Check `k` against the number of inserted distinct keys before traversal or return `INVALID` if the stack empties before the rank reaches zero. The contract specifies distinct keys, so no tie-breaking convention is needed. Do not subtract one from `k` before validating it; `k=0` is invalid and should not wrap or accidentally select an item. Building the ordinary BST from the given insertion order has a separate worst-case `O(n²)` cost when values arrive sorted; the query's `O(h+k)` bound does not erase that construction cost.

**Boundary review.** Test `k=1`, `k=n`, `k=0`, `k=n+1`, ascending and descending insertion orders, and a balanced insertion order. Validate a key at each end of the integer domain.

**Complexity.** The traversal uses `O(h)` stack space and visits only the nodes needed to reach rank `k` (`O(h+k)` in this stopping implementation); the full worst case is `O(n)`. Include the separate BST insertion cost in any end-to-end analysis.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
