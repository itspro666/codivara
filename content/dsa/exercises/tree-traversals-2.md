<!-- status: DRAFT | topic: tree-traversals | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Zigzag level order

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Return each tree level's values, alternating left-to-right and right-to-left order, beginning left-to-right at the root.

## Input format

Read the first line as n, the number of serialization tokens (including #). The second line contains exactly n tokens. The root is the first token. Then, for each non-null parent in breadth-first order, child slots are read left then right; integer tokens create nodes and # means that slot is null. A missing interior child slot must be written as #; only trailing null child slots after the final provided token may be omitted. If the root token is #, the tree is empty. Values must be valid signed 32-bit integers. No extra tokens are allowed.
## Output format

Print one line per level with values in zigzag order.

## Constraints

- At most 100,000 non-null nodes.
- n counts all serialization tokens, including # markers; n is at most 200,001.
- The serialized input must describe a structurally valid binary tree.

## Sample input

```text
7
4 2 6 1 3 5 7
```

## Expected sample output

```text
4
6 2
1 3 5 7

```

## Hints

1. BFS still discovers nodes level by level.
2. Reverse the values for every other level, not the queue's child-enqueue order.

## Guided solution (DRAFT)

Process exactly the number of nodes currently in the queue to isolate a level. Collect values in a temporary list, enqueue children in normal left-to-right order, then reverse the collected list on alternating levels. Keeping queue order stable avoids changing which nodes belong to later levels.

**Time complexity:** O(n).  
**Auxiliary space:** O(w + n) including level output.


## Correctness, proof, and edge-case walkthrough (V31)

Use ordinary breadth-first traversal to identify each level. At the start of a level, record the current queue size; process exactly that many nodes, appending their values to a temporary level list and enqueueing children in the normal left-then-right order. Emit the first level as collected, reverse the second level, and alternate thereafter. Since the queue's child order is never changed, the next level's membership and left-to-right baseline remain correct. Reversing only the output values for alternating levels produces the required zigzag order without changing the tree or traversal state.

Do not enqueue children in reversed order on every other level and also reverse the output; doing both reverses the result twice or changes parent grouping. The parser must first build a structurally valid tree from the `#` child-slot serialization; traversal should operate only on actual nodes. Duplicate values are valid and must not be used as node identity. An empty tree emits no level lines.

**Boundary review.** Test empty tree, one node, two levels, an odd/even number of levels, a complete tree, sparse levels with missing children, duplicate values, and a long narrow tree. Verify the root level is left-to-right and directions alternate by depth.

**Complexity.** Each node is enqueued and processed once, for `O(n)` time. The queue uses `O(w)` space; the largest temporary level contains at most `O(w)` values.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
