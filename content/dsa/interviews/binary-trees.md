<!-- status: DRAFT | topic: binary-trees -->

# What is the difference between depth and height in a tree?

**Status:** DRAFT

## Short answer

Depth is measured from the root down to a node; height is measured from a node down to its deepest leaf. Definitions may count edges or nodes, so a solution must state its convention and base cases.

## Detailed discussion

Depth is measured from the root down to a node; height is measured from a node down to its deepest leaf. Definitions may count edges or nodes, so a solution must state its convention and base cases.

Core reasoning: A binary tree is either empty or consists of a root node and two binary subtrees called left and right. This recursive definition makes recursive algorithms natural: compute a property for the left subtree, compute it for the right subtree, then combine both results at the parent. Height is the length of the longest downward path under a stated edge-count or node-count convention; be consistent about the base case for an empty tree.

Trade-offs and limits: The height h can be log n for a balanced tree but n for a chain. Some APIs define height in edges rather than nodes; document the convention.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

How can you compute height and balance in one postorder pass? When should recursion be replaced with an explicit stack?
