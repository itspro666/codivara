<!-- status: DRAFT | topic: problem-solving-patterns | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Longest substring without repeats

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Find the length of the longest substring that contains no repeated character.

## Input format

One line containing the input string.

## Output format

Print the maximum length.

## Constraints

0 ≤ string length ≤ 2×10^5; the input character set is ASCII for this exercise.

## Sample input

```text
abcabcbb
```

## Expected sample output

```text
3

```

## Hints

1. Maintain a sliding window with distinct characters.
2. Track the last index of each character and move left beyond the previous occurrence.

## Guided solution (DRAFT)

Maintain left, right and a last-seen map. When the current character was last seen at or after left, move left to lastSeen+1. Update the character's last-seen index and maximize right-left+1. Since left only moves forward, each index is processed once. The stated ASCII assumption avoids ambiguity about code points and grapheme clusters.

**Time complexity:** O(n) expected.  
**Auxiliary space:** O(min(n, alphabet size)).


## Correctness, proof, and edge-case walkthrough (V30)

Maintain a window `[left,right]` whose characters are all distinct. Store the most recent index of every ASCII character. When processing character `s[right]`, if its previous index is at least `left`, move `left` to one position after that occurrence; otherwise the new character does not invalidate the window. Then update its last-seen index and maximize `right-left+1`. The window remains duplicate-free because the only newly introduced duplicate is the current character, and moving past its previous occurrence removes that duplicate's earlier copy. Every valid substring ending at `right` must start at or after the updated `left`, so the current window is the longest valid substring ending there.

Never move `left` backward: a last-seen occurrence before the current window does not create a duplicate inside it. The input contract says ASCII characters, so a 128- or 256-entry table may be used if the encoding is explicit; a Unicode code-point implementation would require a different length/index contract. Empty input yields zero. If the input reader trims whitespace, it may incorrectly remove valid leading or trailing ASCII space characters, so preserve the line exactly.

**Boundary review.** Test empty input, one character, all unique characters, all identical characters, a repeat exactly at the left boundary, repeats only before the current window, spaces/punctuation, and strings near the maximum length.

**Complexity.** Each index is processed once and `left` advances at most `n` times: expected `O(n)` time and `O(min(n, alphabet size))` map/table space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
