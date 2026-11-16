<!-- status: DRAFT | topic: binary-search-trees -->

# Why does a binary search tree not guarantee O(log n) search?

**Status:** DRAFT

## Short answer

A plain BST's height depends on its shape. An insertion order such as already sorted keys can create a chain with height n, making search O(n). A self-balancing tree maintains an additional balance invariant to keep height logarithmic.

## Detailed discussion

A plain BST's height depends on its shape. An insertion order such as already sorted keys can create a chain with height n, making search O(n). A self-balancing tree maintains an additional balance invariant to keep height logarithmic.

Core reasoning: A binary search tree stores keys so that every key in a node's left subtree is smaller than the node key and every key in its right subtree is larger, under a chosen duplicate-key policy. The ordering applies to entire subtrees, not only to immediate children. Search compares the target with the current node and descends into only one child. Insertion follows the same path and attaches a new leaf where the search ends.

Trade-offs and limits: A plain BST does not guarantee logarithmic height. AVL and red-black trees maintain balance with additional invariants and rotations.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

How does deletion with two children work? What do AVL rotations preserve?
