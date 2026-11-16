<!-- status: DRAFT | topic: algorithm-analysis | difficulty: BEGINNER -->

# Count the nested work

**Status:** DRAFT

A function has one loop over n items followed by another loop over n items. Give a tight asymptotic time bound and explain why the loops do not multiply.

## Constraints

n is a positive input size.

## Example description

Theta(n)

## Hints

1. Analyze each sequential block separately.
2. Add the two linear counts, then drop constant factors.

## Guided solution (DRAFT)

The first loop performs n iterations and the second performs n more. Total work is 2n plus constant setup, which is Theta(n).
