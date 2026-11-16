<!-- status: DRAFT | topic: backtracking | difficulty: ADVANCED | machine_io_candidate: true -->

# N-Queens count

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

Count the number of ways to place n queens on an n×n chessboard so no two queens share a row, column or diagonal.

## Input format

A single integer n.

## Output format

Print the number of valid boards.

## Constraints

1 ≤ n ≤ 12.

## Sample input

```text
4
```

## Expected sample output

```text
2

```

## Hints

1. Place exactly one queen in each row.
2. Track occupied columns and the two diagonal index families.

## Guided solution (DRAFT)

Recurse row by row. For a candidate column c in row r, reject it if c, r-c or r+c is already occupied. Mark the three constraints, recurse to r+1, and undo the marks. Each complete row assignment adds one solution. Use bit masks for compact constraint state if desired.

**Time complexity:** O(n! ) upper bound before pruning; actual explored states are reduced by constraints.  
**Auxiliary space:** O(n) recursion and constraint state.


## Correctness, proof, and edge-case walkthrough (V28)

Place exactly one queen in each row, processing rows from top to bottom. A partial placement is represented by the selected column in each earlier row. A candidate at `(r,c)` is legal precisely when its column is unused and neither diagonal identifier `r-c` nor `r+c` is occupied. Two queens attack one another only if they share a column or one of these diagonal identifiers; rows are already unique because recursion advances one row at a time. Consequently every recursive branch is a valid partial board, and every valid complete board is reached by the unique sequence of its row-column choices. Count one only when `r == n`, after all rows have been assigned.

When backtracking, undo all three occupancy marks after the recursive call. Leaving one mark set contaminates sibling branches and undercounts solutions. The count must be wide enough for the maximum number of solutions at the permitted `n`; do not assume an 8-bit or 32-bit counter without validating the upper bound. Symmetry reduction can improve speed but is optional and requires careful multiplicity handling.

**Boundary review.** The provided constraints start at `n=1`, whose answer is one. Confirm `n=2` and `n=3` produce zero, `n=4` produces two, and larger allowed sizes complete within the resource budget. A solution counter counts distinct board arrangements, not recursive nodes or partial placements.

**Complexity.** A simple upper bound is `O(n!)` candidate row permutations before pruning, with `O(n)` recursion and occupancy state. This is an upper bound, not an exact count of explored states.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
