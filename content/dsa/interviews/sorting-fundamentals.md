<!-- status: DRAFT | topic: sorting-fundamentals -->

# What does stability mean in sorting?

**Status:** DRAFT

## Short answer

A stable sort preserves the original relative order of records with equal sort keys.

## Detailed discussion

A stable sorting algorithm preserves the relative input order of records whose sort keys compare equal. Stability matters when sorting records by multiple fields in stages: first sort by a secondary key, then stably sort by a primary key. Equal primary keys retain the secondary ordering. Stability is a property of the algorithm/implementation and comparator behavior, not merely of the output values.

Merge sort is stable when equal elements from the left run are chosen before equal elements from the right run; it guarantees O(n log n) time and typically O(n) auxiliary storage for arrays. Quicksort is commonly in-place and fast in practice, but basic variants are not stable and can take O(n²) time with poor pivots.

The comparison-sorting lower bound follows from distinguishing n! possible input permutations: a binary decision tree needs height at least log₂(n!), which is Ω(n log n). Non-comparison sorts can beat this bound only by exploiting additional key structure, such as bounded integer ranges.

**Common mistake:** Assuming every O(n log n) sort is stable or that the comparison lower bound applies to counting/radix sort without their key assumptions.


## Follow-up prompts

Compare merge sort and quicksort. Why do general comparison sorts have an Omega(n log n) lower bound?
