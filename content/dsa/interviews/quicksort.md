<!-- status: DRAFT | topic: quicksort -->

# Why does randomized quicksort have expected O(n log n) time but O(n²) worst-case time?

**Status:** DRAFT

## Short answer

Random pivots make balanced partitions likely over the run, leading to expected logarithmic recursion depth and O(n log n) expected work. The extreme sequence of repeatedly unbalanced partitions is still possible and takes quadratic time.

## Detailed discussion

Random pivots make balanced partitions likely over the run, leading to expected logarithmic recursion depth and O(n log n) expected work. The extreme sequence of repeatedly unbalanced partitions is still possible and takes quadratic time.

Core reasoning: Quicksort is a divide-and-conquer comparison sort. Partitioning rearranges an interval so values fall on the required side of a pivot, with one partition scheme placing the pivot into its final sorted position. The algorithm then recursively sorts the left and right regions. Balanced partitions give O(n log n) expected behavior under common pivot assumptions; repeatedly extreme partitions produce quadratic worst-case work.

Trade-offs and limits: Partition schemes differ in boundary rules and returned pivot position. Three-way partitioning can handle many duplicate keys efficiently. Randomization reduces dependence on input order but does not remove the theoretical worst case.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

How does three-way partitioning help with duplicates? What does an in-place partition guarantee?
