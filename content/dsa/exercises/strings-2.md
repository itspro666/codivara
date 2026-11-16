<!-- status: DRAFT | machine_io_candidate: true | topic: strings | difficulty: INTERMEDIATE -->

# First unique character

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Return the index of the first character that occurs exactly once, or -1 when none exists.

## Constraints

Input contains lowercase English letters a-z.

## Example description

Input 'swiss' returns 1 (the character 'w').


## Input format

Read one line containing lowercase English letters a-z.

## Output format

Print the zero-based index of the first character that occurs exactly once, or -1 if no such character exists.

## Sample input

```text
swiss
```

## Expected sample output

```text
1
```


## Correctness, proof, and edge-case walkthrough (V31)

First count the occurrences of each lowercase letter in the string. Then scan the original string from left to right and return the first index whose character has frequency one. This second scan is necessary because a frequency table alone does not preserve the order in which characters first appeared. The first matching index is the smallest index satisfying the uniqueness condition, exactly as required. If no frequency equals one, return `-1`.

The domain is lowercase `a` through `z`, so a fixed array of 26 counters gives constant auxiliary storage. Count using the offset `ch-'a'` only after validating the character range. Return the zero-based index in the original string; do not return the character or its alphabetical position. Repeated occurrences later in the string change the count for all copies, so the first scan must finish before the second scan begins.

**Boundary review.** Test empty input, one character, all distinct characters, all identical characters, no unique character, the unique character at index zero or the final index, and a unique candidate that becomes repeated near the end. Confirm indexes are zero-based and `-1` is returned only when no unique character exists.

**Complexity.** Two linear passes take `O(n)` time. The 26-entry frequency table uses `O(1)` auxiliary space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Count each letter in a fixed-size frequency array.
2. Scan again from left to right to find the first count of one.

## Guided solution (DRAFT)

Two passes over n characters are O(n); the 26-entry frequency table is O(1) auxiliary space.
