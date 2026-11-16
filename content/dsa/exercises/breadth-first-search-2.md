<!-- status: DRAFT | topic: breadth-first-search | difficulty: INTERMEDIATE | machine_io_candidate: true -->

# Minimum knight moves on a board

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

## Problem

On an n×n chessboard, find the minimum number of legal knight moves from a start cell to a target cell.

## Input format

One line: n sr sc tr tc, with zero-based row and column coordinates.

## Output format

Print the minimum number of moves, or -1 if unreachable.

## Constraints

1 ≤ n ≤ 200; all coordinates are within the board.

## Sample input

```text
8 0 0 7 7
```

## Expected sample output

```text
6

```

## Hints

1. Each cell is a vertex and each legal knight move is an unweighted edge.
2. Generate the eight candidate offsets and reject out-of-board cells.

## Guided solution (DRAFT)

Run BFS over board cells. The distance array is initialized to -1; the first time a cell is reached is its minimum move count. Stop when the target is dequeued or discovered. The board graph has at most n² vertices and at most eight outgoing moves per vertex.

**Time complexity:** O(n²).  
**Auxiliary space:** O(n²).


## Correctness, proof, and edge-case walkthrough (V28)

Treat each in-bounds board cell as a graph vertex. Connect it to the at most eight cells reached by offsets `(±1,±2)` and `(±2,±1)`. Every legal knight move has unit cost, so BFS from the start cell visits cells in non-decreasing number of moves. As with any unweighted BFS, the first discovery of a cell gives its minimum move count. A `visited` or distance array prevents revisiting a cell and therefore bounds the search to at most `n²` cells.

Generate all eight offsets from the current cell and reject a destination if either coordinate is outside `[0,n)`. Do not wrap from one board edge to the opposite edge. The start and target are guaranteed in range; if they are equal, the answer is zero without taking a move. A BFS that uses a priority queue is unnecessary because all edges have equal cost.

**Boundary review.** Test start equals target, a `1×1` board, corner-to-corner movement, edge cells, boards where the target is unreachable due to small size, and symmetric pairs of start/target coordinates. Confirm that a move is counted once per knight jump, not once per coordinate difference.

**Complexity.** There are `n²` cells and at most eight outgoing candidate moves per cell, so time and visited/distance storage are both `O(n²)`.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. If this exercise is made executable, add independent public and hidden testcases; do not derive all tests from this sample.
