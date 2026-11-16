<!-- status: DRAFT | machine_io_candidate: true | topic: sliding-window | difficulty: INTERMEDIATE -->

# Longest substring without repeated characters

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Return the length of the longest substring with no repeated characters.

## Constraints

Treat input as a sequence of Unicode code points for the conceptual problem; implementation details depend on language.

## Example description

Input 'abcabcbb' returns 3.


## Input format

Read one line of UTF-8 text. Treat each Unicode code point as one character.

## Output format

Print the length, in Unicode code points, of the longest substring without repeated code points.

## Sample input

```text
abcabcbb
```

## Expected sample output

```text
3
```


## Correctness, proof, and edge-case walkthrough (V30)

Maintain a window `[left,right]` with no repeated Unicode code points, and a map from code point to its most recent position. When a code point reappears at position `right`, move `left` to one past the previous occurrence only if that occurrence is still inside the current window. This removes the earlier duplicate while preserving the longest valid suffix ending at `right`. If its previous occurrence lies before `left`, the current window remains valid and must not be shortened. Updating the last-seen position and recording the maximum window length after this adjustment yields the length of the longest duplicate-free substring.

The contract measures Unicode code points, not UTF-8 bytes, UTF-16 code units or grapheme clusters. In JavaScript and Java, a naïve string index may count UTF-16 code units; in Python, string iteration counts Unicode code points. Implementations in UTF-16 languages should iterate code points and maintain code-point positions. A composed character and a base character plus combining mark are distinct code-point sequences under this contract even if they look similar.

**Boundary review.** Test empty input, one ASCII character, repeated ASCII characters, supplementary-plane symbols, combining marks, mixed scripts, a repeat inside versus before the current window, and a long all-distinct sequence. Preserve leading/trailing spaces if the line is valid input.

**Complexity.** Each code point is processed once and the left boundary only advances: expected `O(n)` time and `O(min(n, alphabet size))` map storage.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Track the last seen position of each character.
2. Move the left boundary past a repeated character only when its previous position is inside the current window.

## Guided solution (DRAFT)

Each boundary moves forward at most n times. A map tracks last positions; expected time is O(n) and extra space is O(min(n, alphabet size)).
