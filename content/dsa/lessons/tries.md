<!-- status: DRAFT | topic: tries | level: ADVANCED | source_review: PENDING -->

# Tries and Prefix Trees — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [CP-Algorithms — Data structures; MIT OpenCourseWare 6.006 — strings and data structures](https://cp-algorithms.com/)  
**Section to verify:** Data structures / string-processing references; verify the trie implementation and alphabet assumptions for the selected design

# Tries and Prefix Trees

## Learning objectives

By the end of this draft lesson, a learner should be able to explain the core invariant, select the approach when its assumptions hold, and analyze time and auxiliary-space usage.

## Mental model

A trie is a rooted tree in which edges are labeled with symbols and a path from the root spells a prefix. Each node can map the next symbol to a child node and may have a terminal marker indicating that a complete key ends there. Multiple words share nodes for their common prefixes. A trie supports exact lookup and prefix lookup in time proportional to query length, subject to child-map costs.

## Algorithm or data-structure workflow

Start at the root. For insertion, follow or create one child per symbol, then mark the final node terminal. For exact search, follow each symbol and require the final node to be terminal. For prefix search, require only that the path exists. To enumerate matching words, DFS from the prefix node and collect terminal paths.

## Correctness invariant

The path from the root to a node represents exactly the prefix formed by its edge labels. A terminal marker means that prefix is itself a stored key, not merely the start of a longer key.

## Worked trace

Insert 'car' and 'cat'. Both share c→a; the third edge branches to r or t. A prefix query 'ca' succeeds even though 'ca' is not a complete stored word.

## Complexity analysis

| Case or resource | Bound |
|---|---|
| Best-case time | O(1) for an empty key/root-prefix query |
| Average / expected time | O(L) expected with hash-map child links, for key length L |
| Worst-case time | O(L) with a fixed alphabet/direct child array; O(L) expected per operation for suitable map lookup |
| Auxiliary space | O(total number of stored characters) nodes in the worst case, plus per-node child-map overhead |

A fixed alphabet array gives predictable child access but can waste space; maps support sparse or Unicode alphabets with overhead. Deletion should remove nodes only when they are non-terminal and have no children.

## Common mistakes and edge cases

Treating every path node as a complete word; forgetting terminal markers; assuming one alphabet without validating characters; deleting a shared prefix node still needed by another word.

## Practice checkpoint

Implement the core operation, then test empty input, one element, duplicates, boundary values, disconnected/unreachable states where applicable, and the largest documented constraint. Explain why the invariant still holds after every update.

## Visual trace notes

The interactive trace attached to this draft is illustrative. It is an explanatory sequence, not a measured benchmark or proof of every edge case.

## Advanced reasoning workshop (V25)

### A trie shares prefixes, not arbitrary substrings

A trie node represents a prefix. Following an edge for each next symbol reaches the node for the longer prefix; a terminal marker distinguishes a complete stored key from a prefix that merely begins other keys. For a key of length L, lookup/insert/delete take O(L) expected time with a hash-map child table, or O(L·σ) in a dense-array representation depending on alphabet size σ and initialization. Space is proportional to the number of created prefix nodes plus child-container overhead, which can be much larger than the total character count for sparse representations.

Deleting a key should clear its terminal marker and prune upward only while a node is nonterminal and has no children. Removing a shared prefix node too early deletes other keys. Empty strings need a root terminal marker. Case folding, Unicode normalization and tokenization determine whether two input strings share a prefix; define this before choosing the alphabet representation. A bitwise trie for fixed-width integers has different branching and complexity assumptions from a text trie.

### Prefix queries versus substring queries

A trie efficiently supports prefix search and dictionary-style autocomplete, but it does not automatically solve arbitrary substring search. Compressed radix tries merge single-child paths to reduce node overhead and require edge-label matching during traversal. Test an empty key, one key, one key that prefixes another, shared long prefixes, deletion of one among several siblings, Unicode input and a key with no matching first symbol.
