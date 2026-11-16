<!-- status: DRAFT | topic: frequency-counting | difficulty: BEGINNER | machine_io_candidate: true -->

# First unique character

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Given a lowercase string, return the index of its first character that occurs exactly once, or -1 if none exists.

## Input format

One line containing the string.

## Output format

Print the zero-based index or -1.

## Constraints

0 ≤ length ≤ 10^6; characters are a-z.

## Sample input

```text
swiss
```

## Expected sample output

```text
1

```

## Hints

1. Count all characters in one pass.
2. Scan the original string again to preserve first-occurrence order.

## Guided solution (DRAFT)

Use a 26-element counter. First count all letters; then scan indices in ascending order and return the first whose character count is one. Counting and scanning are both linear. The domain assumption allows O(1) counter storage.

**Time complexity:** O(n).  
**Auxiliary space:** O(1) for the fixed alphabet.


## Correctness, proof, and edge-case walkthrough (V27)

The required answer is the smallest index whose character has global frequency one. A single left-to-right pass can count each of the 26 lowercase letters in a fixed-size array. A second left-to-right pass then examines characters in index order and returns the first position whose frequency is exactly one. The counting pass establishes the exact total frequency for every character; the second pass preserves original string order. Thus the first returned position is the first unique character, not merely any character that occurs once.

Do not return the first character whose count is one during the counting pass: a character that appears once in an early prefix may appear again later. The full count must be known before deciding uniqueness. Do not sort the string, because sorting destroys the original indices. The fixed 26-counter approach is valid only because the contract restricts input to lowercase `a` through `z`; a Unicode or unrestricted-character version would need a different counting structure and a carefully defined indexing unit.

**Boundary review.** Check an empty line (answer `-1`), a one-character string, all repeated characters, a unique first character, a unique last character, multiple unique characters, and long strings. Confirm indices are zero-based.

**Complexity.** Two linear scans take `O(n)` time; 26 counters are constant auxiliary storage, so space is `O(1)` under the fixed alphabet assumption.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
