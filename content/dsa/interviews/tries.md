<!-- status: DRAFT | topic: tries -->

# How does a trie differ from a hash set for prefix queries?

**Status:** DRAFT

## Short answer

A hash set supports exact-key membership efficiently but does not directly organize shared prefixes. A trie follows one edge per query character, so prefix existence and prefix enumeration can use the shared path structure. The trade-off is node and child-map memory overhead.

## Detailed discussion

A hash set supports exact-key membership efficiently but does not directly organize shared prefixes. A trie follows one edge per query character, so prefix existence and prefix enumeration can use the shared path structure. The trade-off is node and child-map memory overhead.

Core reasoning: A trie is a rooted tree in which edges are labeled with symbols and a path from the root spells a prefix. Each node can map the next symbol to a child node and may have a terminal marker indicating that a complete key ends there. Multiple words share nodes for their common prefixes. A trie supports exact lookup and prefix lookup in time proportional to query length, subject to child-map costs.

Trade-offs and limits: A fixed alphabet array gives predictable child access but can waste space; maps support sparse or Unicode alphabets with overhead. Deletion should remove nodes only when they are non-terminal and have no children.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

Why does a trie need a terminal marker? How do alphabet size and child representation affect space?
