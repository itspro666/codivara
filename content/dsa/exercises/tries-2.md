<!-- status: DRAFT | topic: tries | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Word dictionary with exact search

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Implement insert, exact-word search and prefix search for a set of lowercase words.

## Input format

First line q; each following line is INSERT word, SEARCH word or PREFIX word.

## Output format

For SEARCH and PREFIX, print YES or NO; INSERT prints nothing.

## Constraints

1 ≤ q ≤ 2×10^5; total characters ≤ 2×10^6.

## Sample input

```text
5
INSERT code
INSERT coder
SEARCH code
SEARCH cod
PREFIX cod
```

## Expected sample output

```text
YES
NO
YES

```

## Hints

1. A trie node needs children and an end-of-word marker.
2. Exact search checks the marker; prefix search checks only path existence.

## Guided solution (DRAFT)

Maintain a root node. INSERT creates child nodes as needed and marks the final node terminal. SEARCH follows the word and returns true only if the final node is terminal. PREFIX follows the characters and returns true as soon as the whole prefix path exists. Empty-word handling should be specified separately if allowed by the judge.

**Time complexity:** O(total characters) across operations with fixed alphabet child arrays.  
**Auxiliary space:** O(total distinct prefix nodes).


## Correctness, proof, and edge-case walkthrough (V31)

A trie node represents the prefix spelled by the path from the root. INSERT follows or creates each character edge, then marks the final node terminal. SEARCH succeeds only if the complete path exists and its final node is terminal; PREFIX succeeds if the path exists, regardless of the terminal flag. This distinction handles a word that is a prefix of another: after inserting `coder`, searching for `code` is false unless `code` was also inserted, while the prefix query `code` is true. Re-inserting an existing word must leave the trie state unchanged.

Use a fixed 26-child array or a map consistent with the lowercase alphabet. Check for missing edges before dereferencing a child. An empty word is not represented by the ordinary token grammar and should remain unsupported unless the statement defines how it is encoded. The query parser must preserve the operation and word as separate tokens and must emit no line for INSERT, exactly one line for SEARCH and PREFIX.

**Boundary review.** Test inserting a word once and twice, searching for exact and non-exact prefixes, a word that is a prefix of another, querying a missing branch, operations before any insert, and a large shared-prefix dictionary. Confirm PREFIX does not require the terminal flag and SEARCH always does.

**Complexity.** Each operation visits at most the number of characters in its word: total time is `O(total processed characters)` and storage is `O(total distinct trie prefixes)`.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
