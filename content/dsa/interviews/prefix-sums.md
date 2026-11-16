<!-- status: DRAFT | topic: prefix-sums -->

# Why does a prefix-sum array usually have n+1 entries?

**Status:** DRAFT

## Short answer

The extra zero at prefix[0] represents the sum of an empty prefix. It lets every half-open range [l,r) use one formula, prefix[r]-prefix[l], including ranges that begin at index zero.

## Detailed discussion

The extra zero at prefix[0] represents the sum of an empty prefix. It lets every half-open range [l,r) use one formula, prefix[r]-prefix[l], including ranges that begin at index zero.

Core reasoning: For an array a, define prefix[0]=0 and prefix[i+1]=prefix[i]+a[i]. Then the sum of the half-open range [l,r) is prefix[r]−prefix[l]. Building the prefix array takes one pass; each static range-sum query then takes O(1). The convention [l,r) avoids special cases for a range starting at index zero.

Trade-offs and limits: A basic prefix array does not support arbitrary point updates efficiently; a Fenwick or segment tree may be better when updates and queries are mixed. Prefix differences also support frequency/counting transformations.

A strong interview response should state the invariant, the assumptions required for the claimed complexity, and at least one case where a different technique is more appropriate.

## Follow-up prompts

Why is a basic prefix array unsuitable for frequent point updates? How do negative values affect sliding-window alternatives?
