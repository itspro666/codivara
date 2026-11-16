<!-- status: DRAFT | topic: binary-trees | difficulty: BEGINNER | machine_io_candidate: true -->

# Maximum depth

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given a binary tree, compute its maximum depth measured in nodes along a root-to-leaf path.

## Input format

Read the first line as n, the number of serialization tokens (including #). The second line contains exactly n tokens. The root is the first token. Then, for each non-null parent in breadth-first order, child slots are read left then right; integer tokens create nodes and # means that slot is null. A missing interior child slot must be written as #; only trailing null child slots after the final provided token may be omitted. If the root token is #, the tree is empty. Values must be valid signed 32-bit integers. No extra tokens are allowed.
## Output format

Print the maximum depth; an empty tree has depth 0.

## Constraints

- At most 100,000 non-null nodes.
- n counts all serialization tokens, including # markers; n is at most 200,001.
- The serialized input must describe a structurally valid binary tree.

## Sample input

```text
5
4 2 6 1 3
```

## Expected sample output

```text
3

```

## Hints

1. The depth of an empty tree is zero.
2. A non-empty node contributes one plus the larger child depth.

## Guided solution (DRAFT)

Use a postorder recursion: return zero for a missing node, otherwise return one plus max(depth(left), depth(right)). For very deep skewed inputs, implement the same recurrence iteratively to avoid call-stack exhaustion.

**Time complexity:** O(n).  
**Auxiliary space:** O(h) recursion or O(w) queue for an iterative level-order approach.


## Correctness, proof, and edge-case walkthrough (V28)

Define `depth(null) = 0`. For a non-null node, every root-to-leaf path through that node contains the node itself plus a path through exactly one child; the longest such path therefore has length `1 + max(depth(left), depth(right))`. Structural induction proves the recurrence: it is correct for an empty subtree, and if both child depths are correct then taking the larger and adding the current node gives the correct depth for the parent subtree. Starting at the root returns the depth in number of nodes, not number of edges.

The serialization is level-order with explicit `#` markers for interior missing children. Parse it according to the stated child-slot queue, and validate that exactly the declared number of tokens are consumed and that no unreachable tokens remain. Do not confuse an empty tree with a one-node tree: the former has depth zero and the latter depth one. A recursive solution can exhaust the language call stack on a maximally skewed tree; an iterative level-order traversal can count levels without recursive depth.

**Boundary review.** Check a root marker `#`, one node, only a left child, only a right child, a complete balanced tree, and a long skewed chain. Confirm the answer counts nodes and agrees for both left- and right-heavy trees.

**Complexity.** Every non-null node is visited once, so time is `O(n)`. Recursive storage is `O(h)`; breadth-first iteration uses `O(w)` queue storage, where `w` is maximum level width.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
