<!-- status: DRAFT | topic: binary-search-trees | level: INTERMEDIATE | source_review: PENDING -->

# Binary Search Trees — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — Binary Trees and AVL Trees](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 6: Binary Trees, Part 1; Lecture 7: Binary Trees, Part 2: AVL (verify exact note sections)

# Binary Search Trees

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

A binary search tree stores keys so that every key in a node's left subtree is smaller than the node key and every key in its right subtree is larger, under a chosen duplicate-key policy. The ordering applies to entire subtrees, not only to immediate children. Search compares the target with the current node and descends into only one child. Insertion follows the same path and attaches a new leaf where the search ends.

## Algorithm or data-structure workflow

For search, compare the target with the current key; stop on equality, otherwise move left or right according to the ordering. For insertion, follow the search path and attach a new node at the first null child. For deletion, handle a leaf, a node with one child, or a node with two children; in the two-child case replace the node with its inorder successor or predecessor and remove that replacement from its former position.

## Correctness invariant

Every key in the left subtree is below the node key and every key in the right subtree is above it. State the duplicate policy explicitly (for example, reject duplicates or consistently place them on one side).

## Worked trace

Insert 8, 3, 10, 1, 6. The root is 8; 3 becomes its left child; 10 its right child; 1 is left of 3; 6 is right of 3. An inorder traversal yields 1, 3, 6, 8, 10, which is sorted.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(1) when the root matches |
| Average / expected time | O(log n) for randomly shaped trees under suitable insertion-order assumptions |
| Worst-case time | O(n) when the tree degenerates into a chain |
| Auxiliary space | O(h) for recursive operations; h is tree height, O(log n) balanced and O(n) worst case |

A plain BST does not guarantee logarithmic height. AVL and red-black trees maintain balance with additional invariants and rotations.

## Common mistakes and edge cases

Checking only each node against its immediate children; mishandling duplicates; assuming a plain BST is balanced; deleting a two-child node without preserving the whole-subtree ordering.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V24)

### Carry the whole-subtree ordering constraint

The BST rule is global: every key in a node's left subtree must satisfy the lower bound and be strictly below the node key, while every key in its right subtree must be strictly above the node key and below the upper bound. Checking only a node against its immediate children is insufficient. A recursive validator therefore passes an interval `(low, high)` down the tree. The left call receives `(low, node.key)` and the right call receives `(node.key, high)`. The initial interval must represent the full key domain without accidentally excluding a legal minimum or maximum.

Duplicate handling is a separate contract decision. A strict BST rejects duplicates; a multiset BST may store a count at a node; another design may consistently direct equal keys to one side. Search, insert, delete and validation must all follow the same policy. Do not rely on a language's default comparator when nulls, custom objects or inconsistent ordering are possible.

### Deletion and the height limitation

Deleting a node with two children cannot discard either subtree. Replacing the node with its inorder successor (the smallest key in its right subtree) preserves ordering; then remove that successor from its original location, where it has no left child. The operation costs O(h), where h is tree height. A plain BST can degenerate to h=n after sorted insertion, so O(log n) is not guaranteed. AVL and red-black trees add rotations and balance invariants to bound height. Test empty trees, one node, duplicate policy, deleting root/leaf/one-child/two-child nodes, and a sorted insertion sequence.
