<!-- status: DRAFT | topic: binary-trees | level: INTERMEDIATE | source_review: PENDING -->

# Binary Trees — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — Binary Trees](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 6: Binary Trees, Part 1; Lecture 7: Binary Trees, Part 2: AVL (verify exact note sections)

# Binary Trees

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

A binary tree is either empty or consists of a root node and two binary subtrees called left and right. This recursive definition makes recursive algorithms natural: compute a property for the left subtree, compute it for the right subtree, then combine both results at the parent. Height is the length of the longest downward path under a stated edge-count or node-count convention; be consistent about the base case for an empty tree.

## Algorithm or data-structure workflow

For a postorder aggregate such as height, return the empty-tree base value, recursively compute the left and right results, then combine them. For height measured in nodes, return 1 + max(leftHeight, rightHeight), with empty height zero. For iterative processing, use an explicit stack or queue and store the node state needed for later work.

## Correctness invariant

When a recursive call returns, its result must describe the entire subtree rooted at that node. The parent combines two complete subtree results; it must not assume that a partially visited child is complete.

## Worked trace

For root 4 with children 2 and 7, and node 2 with children 1 and 3, the left subtree height is 2 nodes, the right subtree height is 1, and root height is 3 nodes.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(1) for an empty tree |
| Average / expected time | O(n) to compute a full-tree aggregate |
| Worst-case time | O(n) to visit every node |
| Auxiliary space | O(h) recursive call stack; O(n) worst case for a highly skewed tree |

The height h can be log n for a balanced tree but n for a chain. Some APIs define height in edges rather than nodes; document the convention.

## Common mistakes and edge cases

Mixing node-height and edge-height conventions; failing to handle an empty root; recursive stack overflow on a very deep unbalanced tree; confusing a complete tree with a full or perfect tree.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V24)

### Choose a traversal from the information dependency

Preorder processes a node before its children and is useful for copying or serializing a tree. Inorder visits left, node, right and is sorted only when the input is a BST. Postorder finishes both child subtrees before combining their results, which suits height, subtree sizes and expression evaluation. Level-order traversal uses a queue and visits nodes by distance from the root. Choosing a traversal is about when the parent needs child results, not about which traversal looks simplest.

For a node-count height definition, an empty tree has height zero and a leaf has height one. The recurrence is `height(node) = 1 + max(height(left), height(right))`. Under an edge-count convention, the base values differ; never mix definitions inside one API. A full traversal is Θ(n). Recursive depth is O(h), and a skewed tree can make h=n, potentially exhausting a language call stack. An explicit stack or iterative postorder can avoid native recursion limits, although it still uses O(h) auxiliary storage.

### Trees versus general graphs

A tree has no cycles and each non-root node has one parent. A general graph may revisit a vertex through another path, so DFS/BFS needs a visited set. If a tree is represented by parent pointers or shared child references, decide whether it is truly a tree before assuming one visit per node. Test empty and singleton trees, skewed chains, missing children, repeated values and malformed serialization tokens.
