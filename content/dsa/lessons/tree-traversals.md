<!-- status: DRAFT | topic: tree-traversals | level: INTERMEDIATE | source_review: PENDING -->

# Tree Traversals — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare 6.006 — Binary Trees](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)  
**Section to verify:** Lecture 6: Binary Trees, Part 1; Lecture 7: Binary Trees, Part 2 (verify exact note sections)

# Tree Traversals

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

A traversal specifies when a node is visited relative to its children. Preorder is node-left-right, inorder is left-node-right, and postorder is left-right-node. Level-order traversal uses a queue and visits nodes by depth. For a binary search tree, inorder traversal returns keys in sorted order when the tree ordering invariant is valid.

## Algorithm or data-structure workflow

For recursive traversals, handle an empty node as the base case and place the visit action before, between or after child recursion according to the desired order. For level order, enqueue the root, repeatedly dequeue a node, visit it, and enqueue its existing children from left to right.

## Correctness invariant

Every node is visited exactly once. At each point, the recursive stack or queue contains precisely the nodes whose visit or descendants remain to be processed under the chosen order.

## Worked trace

For root 4, left child 2 with children 1 and 3, and right child 6: preorder is 4,2,1,3,6; inorder is 1,2,3,4,6; postorder is 1,3,2,6,4; level order is 4,2,6,1,3.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(1) for an empty tree |
| Average / expected time | O(n) to visit n nodes |
| Worst-case time | O(n) to visit n nodes |
| Auxiliary space | O(h) recursion for depth-first traversals; O(w) queue for level-order, where w is maximum tree width |

Traversal output is O(n) if all nodes are emitted. A skewed tree has h=n; iterative traversal can avoid call-stack limits. Inorder is sorted only for a binary search tree, not an arbitrary binary tree.

## Common mistakes and edge cases

Confusing inorder with level order; enqueueing null children unnecessarily; changing left/right order unintentionally; assuming inorder produces sorted values for every tree.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V25)

### The queue and stack encode different traversal guarantees

Level-order traversal uses a FIFO queue. Because each parent is processed before its children are enqueued, nodes are visited by nondecreasing depth. To produce level groups, capture the queue size at the start of each level and process exactly that many nodes before starting the next group. If the size is read repeatedly while children are added, the level boundary is lost. Zigzag traversal changes only the presentation order for alternating levels; it should not change which nodes belong to a level.

Iterative preorder can push right then left on a stack so that left is processed first. Inorder requires delaying the current node until its left subtree is complete; an explicit stack stores the path. Iterative postorder needs either two stacks or a one-stack visited/last-seen marker strategy. These methods trade recursive call-stack use for explicit heap-allocated state but still require O(h) space for depth-oriented traversals.

### Serialization order is part of the contract

A traversal sequence without null markers may not uniquely reconstruct a general binary tree. Level-order serialization commonly uses a null token to preserve missing-child positions. Define how trailing nulls are handled and reject unreachable extra tokens rather than silently ignoring malformed input. Test an empty tree, one node, left-only and right-only chains, alternating missing children and repeated values.
