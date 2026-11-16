<!-- status: DRAFT | machine_io_candidate: true | topic: strings | difficulty: BEGINNER -->

# ASCII palindrome check

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Check whether an ASCII string is a palindrome after ignoring spaces and punctuation and comparing letters without case.

## Constraints

Input contains printable ASCII characters only.

## Example description

Input 'A man, a plan, a canal: Panama' returns true.


## Input format

Read one line of printable ASCII text.

## Output format

Ignore spaces and punctuation, compare letters without case, and print YES if the remaining sequence is a palindrome; otherwise print NO.

## Sample input

```text
A man, a plan, a canal: Panama
```

## Expected sample output

```text
YES
```


## Correctness, proof, and edge-case walkthrough (V31)

Use two pointers that move inward from the ends of the input. Advance the left pointer until it reaches a character included by the normalization rule, and retreat the right pointer in the same way. Compare the normalized characters; a mismatch proves the filtered sequence is not a palindrome, while a match allows both pointers to advance. If the pointers cross without a mismatch, every mirrored pair in the normalized sequence is equal, which is exactly the palindrome condition. The scan can stop at the first mismatch.

The problem wording should be made fully precise before judging: “ignore spaces and punctuation” does not state unambiguously whether digits are retained, while the hint says to skip non-alphanumeric characters. The final contract must choose one rule and apply it consistently in all four language implementations and testcase oracles. ASCII case folding is straightforward, but locale-sensitive Unicode case conversion is outside the stated ASCII domain. Do not trim the input line before scanning because leading/trailing characters are part of the text and should be filtered by the same rule.

**Boundary review.** Test empty input, one included character, punctuation-only input, mixed case, spaces at both ends, an even- and odd-length palindrome, a one-character mismatch, and digits once their policy is clarified. Define whether a sequence with no included characters is a palindrome (the usual result is YES).

**Complexity.** Each pointer advances at most `n` positions: `O(n)` time and `O(1)` auxiliary space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Move one pointer from each end.
2. Skip non-alphanumeric characters, normalize case, and compare.

## Guided solution (DRAFT)

Two pointers scan inward. Each character is skipped or compared once, so time is O(n) and auxiliary space is O(1).
