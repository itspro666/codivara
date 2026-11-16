<!-- status: DRAFT | topic: tree-traversals -->

# Why does inorder traversal of a BST produce sorted values?

**Status:** DRAFT

## Short answer

The BST invariant places all left-subtree keys before the node and all right-subtree keys after it. Inorder visits left subtree, node, then right subtree, recursively preserving that order for the whole tree.

## Detailed discussion

The BST invariant places all left-subtree keys before the node and all right-subtree keys after it. Inorder visits left subtree, node, then right subtree, recursively preserving that order for the whole tree.

Core reasoning: A traversal specifies when a node is visited relative to its children. Preorder is node-left-right, inorder is left-node-right, and postorder is left-right-node. Level-order traversal uses a queue and visits nodes by depth. For a binary search tree, inorder traversal returns keys in sorted order when the tree ordering invariant is valid.

Trade-offs and limits: Traversal output is O(n) if all nodes are emitted. A skewed tree has h=n; iterative traversal can avoid call-stack limits. Inorder is sorted only for a binary search tree, not an arbitrary binary tree.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

What is the space complexity of level-order traversal? How does iterative inorder traversal simulate recursion?
