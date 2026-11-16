<!-- status: DRAFT | machine_io_candidate: true | topic: stacks | difficulty: BEGINNER -->

# Balanced delimiters

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Check whether a string containing (), [], and {} has correctly nested and matched delimiters.

## Constraints

All other characters may be ignored.

## Example description

Input '([{}])' returns true; '([)]' returns false.


## Input format

Read one line containing delimiters (), [] and {} plus optional other characters. Ignore all non-delimiter characters.

## Output format

Print YES if delimiters are correctly nested and matched; otherwise print NO.

## Sample input

```text
if (a[0] == b) { return true; }
```

## Expected sample output

```text
YES
```


## Correctness, proof, and edge-case walkthrough (V27)

Process the input from left to right. Push each opening delimiter onto a stack. When a closing delimiter appears, it must match the most recently opened delimiter that has not yet been closed: reject immediately if the stack is empty or its top is a different opening type; otherwise pop. This last-in, first-out rule is exactly the nesting rule. Once the scan finishes, the string is valid precisely when the stack is empty. Any non-delimiter character is ignored under this exercise's contract and must not alter the stack.

The invariant after each processed character is that the stack, from bottom to top, contains the opening delimiters encountered but not yet matched, in their original order. A matching close removes exactly the top outstanding opener; a mismatched close violates proper nesting. This catches strings such as `([)]`, where the counts of each bracket type balance but the nesting order is wrong. Counting each bracket type separately is therefore insufficient.

**Boundary review.** Empty input and text without delimiters are valid; a single opener is invalid; a single closer is invalid; adjacent pairs are valid; nested mixed pairs are valid; crossing pairs are invalid; and unmatched openers at end are invalid. Ignore quoted or escaped syntax semantics because the contract says all other characters are ignored.

**Complexity.** Each character is pushed or popped at most once, giving `O(n)` time and `O(n)` worst-case stack space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Push each opening delimiter.
2. For a closing delimiter, the stack must be non-empty and its top must match.

## Guided solution (DRAFT)

Each character is processed once. Time is O(n) and worst-case auxiliary space is O(n).
