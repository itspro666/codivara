<!-- status: DRAFT | machine_io_candidate: true | topic: stacks | difficulty: INTERMEDIATE -->

# Next greater element

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

For each array value, find the first strictly greater value to its right, or -1 when none exists.

## Constraints

Equal values do not count as greater.

## Example description

Input [2, 1, 2, 4, 3] returns [4, 2, 4, -1, -1].


## Input format

Read n followed by n integers.

## Output format

For each value, print the first strictly greater value to its right, or -1 if none exists. Separate results with spaces.

## Sample input

```text
4
2 1 2 4
```

## Expected sample output

```text
4 2 4 -1
```


## Correctness, proof, and edge-case walkthrough (V31)

Scan the array from right to left while maintaining a stack of candidate values to the right of the current position. Before answering position `i`, pop every stack value less than or equal to `a[i]`: none can be the first strictly greater value for `i`, and they are also no better candidates for an earlier position than the current value. After these removals, the stack top, if present, is the nearest remaining value to the right that is strictly greater than `a[i]`; output it, or `-1` when the stack is empty. Then push `a[i]` as a candidate for earlier positions. Induction over the reverse scan establishes the stack contains the non-dominated candidates in the processed suffix.

Equal values must be popped because the problem asks for strictly greater, not greater-or-equal. Store values if only the next-greater value is required; store indices if a future version asks for the distance or exact position. Do not scan only to the right with a nested loop, which can take quadratic time on monotone inputs.

**Boundary review.** Test empty input, one element, strictly increasing and decreasing arrays, all equal values, repeated plateaus followed by a larger value, negative values, and a maximum at the far right. Confirm the final element always returns `-1` and each output corresponds to the first greater value, not the greatest value overall.

**Complexity.** Each element is pushed once and popped at most once, so the full scan is amortized `O(n)` time and `O(n)` stack space.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Scan from right to left.
2. Pop stack values that are not greater than the current value.

## Guided solution (DRAFT)

Each index is pushed and popped at most once, so time is O(n) and space is O(n).
