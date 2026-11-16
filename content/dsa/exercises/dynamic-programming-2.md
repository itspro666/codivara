<!-- status: DRAFT | topic: dynamic-programming | difficulty: ADVANCED | machine_io_candidate: true -->

# Longest common subsequence length

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given two strings, compute the length of their longest common subsequence (not necessarily contiguous).

## Input format

Two lines containing strings A and B.

## Output format

Print the LCS length.

## Constraints

0 ≤ |A|,|B| ≤ 2000; strings contain lowercase English letters.

## Sample input

```text
abcde
ace
```

## Expected sample output

```text
3

```

## Hints

1. Use a two-dimensional state over prefixes of the two strings.
2. When final characters match, add one to the diagonal predecessor; otherwise take the larger of top and left.

## Guided solution (DRAFT)

Let dp[i][j] be the LCS length of the first i characters of A and first j of B. Empty prefixes have value zero. If A[i-1]==B[j-1], dp[i][j]=1+dp[i-1][j-1]; otherwise it is max(dp[i-1][j],dp[i][j-1]). The table is filled in increasing i and j.

**Time complexity:** O(|A|×|B|).  
**Auxiliary space:** O(|A|×|B|), reducible to O(min(|A|,|B|)) for length only.


## Correctness, proof, and edge-case walkthrough (V29)

Let `dp[i][j]` be the LCS length of prefixes `A[0..i)` and `B[0..j)`. If either prefix is empty, the answer is zero. If the final characters match, an optimal common subsequence can include that matching character: removing it from both prefixes leaves an LCS of the two shorter prefixes, so the value is `1 + dp[i-1][j-1]`. If the final characters differ, a common subsequence cannot use both final characters as a matched pair; at least one of them is unused, so the optimum is the larger of dropping the last character of A or dropping the last character of B. Filling rows and columns in increasing order ensures all dependencies have already been computed.

The exercise asks for the length only, not the subsequence itself. Two rolling rows are sufficient because row `i` depends only on row `i-1` and the current row's previous column; initialize the zero row and column to zero. If using a full table, ensure the dimensions are `(len(A)+1) × (len(B)+1)` so empty prefixes are represented. Empty input lines are meaningful empty strings and should not be skipped by a whitespace-token parser if the agreed input protocol uses two lines.

**Boundary review.** Test both strings empty, one empty, identical strings, disjoint alphabets, one-character matches, repeated characters, and the maximum permitted lengths. Include cases where a longest common subsequence is not contiguous.

**Complexity.** The full table costs `O(|A|·|B|)` time and space; a rolling-row implementation retains `O(min(|A|,|B|))` auxiliary space for length only.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
