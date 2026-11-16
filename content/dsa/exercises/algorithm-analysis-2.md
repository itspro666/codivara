<!-- status: DRAFT | topic: algorithm-analysis | difficulty: INTERMEDIATE -->

# Trace a triangular loop

**Status:** DRAFT

A loop uses i from 1 through n; inside it, j runs from 1 through i. How many inner-loop iterations occur in total? Give the asymptotic bound.

## Constraints

n is a positive integer.

## Example description

n(n+1)/2 iterations; Theta(n^2)

## Hints

1. Write the sum 1 + 2 + ... + n.
2. Use the arithmetic-series formula.

## Guided solution (DRAFT)

The total is n(n+1)/2, so the dominant growth is quadratic.
