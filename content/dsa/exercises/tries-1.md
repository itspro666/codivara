<!-- status: DRAFT | topic: tries | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Prefix lookup

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given a dictionary of words and queries, determine whether each query is a prefix of at least one inserted word.

## Input format

First line n q; next n lines are dictionary words; next q lines are query prefixes.

## Output format

Print YES or NO for every query.

## Constraints

Total input characters ≤ 2×10^6; lowercase English letters.

## Sample input

```text
4 3
car
cat
dog
dove
ca
dov
do
```

## Expected sample output

```text
YES
YES
YES

```

## Hints

1. Create one trie node per distinct prefix.
2. Prefix lookup succeeds when the query path exists; it need not end at a terminal word.

## Guided solution (DRAFT)

Insert each word by following/creating its character children from the root. For a query, follow its characters; a missing edge means NO, while reaching the final query node means YES. A terminal flag is irrelevant for prefix existence but is required for exact-word search.

**Time complexity:** O(total input characters).  
**Auxiliary space:** O(total distinct prefix nodes).


## Correctness, proof, and edge-case walkthrough (V31)

Insert every dictionary word by starting at the root and following one child edge per character, creating a child node whenever the edge is absent. This constructs exactly the set of prefixes of inserted words. To answer a prefix query, follow its characters from the root. If an edge is missing, no inserted word can have that prefix. If every character edge exists, the query is a prefix of at least one inserted word, whether or not the final node is marked as a complete word. A terminal marker is therefore not needed for this prefix-only exercise.

Use one root node even for an empty dictionary; every non-empty query then fails, while the empty prefix would match the root if the contract later permits it. The specified alphabet is lowercase English, so validate before mapping a character to one of 26 child slots. Do not confuse prefix existence with exact-word membership: `car` inserted makes `ca` a prefix, but `ca` need not itself be a dictionary word.

**Boundary review.** Test an empty dictionary, one inserted word, a query equal to a full word, a proper prefix, a missing branch, shared prefixes, duplicate dictionary words, and a query longer than any inserted word. Confirm output has one YES/NO result per query in input order.

**Complexity.** Insertion and lookup each take time proportional to the word/query length. Across the dataset, time is `O(total input characters)` and trie storage is `O(total distinct prefix nodes)`.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
