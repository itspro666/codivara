<!-- status: DRAFT | topic: algorithm-analysis -->

# What is the difference between worst-case, average-case, and amortized complexity?

**Status:** DRAFT

## Short answer

Worst-case bounds one operation over the most expensive valid input; average-case depends on an input distribution; amortized analysis bounds the average cost across a sequence of operations without assuming random inputs.

## Detailed discussion

Worst-case analysis asks for the maximum cost over every valid input of a given size. Average-case analysis computes an expected cost only after an input probability model has been stated; saying “average O(1)” without describing that model is incomplete. Amortized analysis instead studies a sequence of operations and bounds its total cost, so an occasional expensive operation can be paid for by many cheap ones.

For example, appending to a dynamic array is usually constant time, but a resize copies the existing elements and costs O(n). Across m appends with geometric capacity growth, the total number of copied elements is O(m), so the amortized append cost is O(1). This is not a claim that every individual append is O(1).

**How to defend the claim:** State the input-size variable, the operation sequence or probability assumptions, and whether the bound is worst-case, expected or amortized. Hash-table expected lookup time depends on hashing assumptions and load factor; it is not the same argument as dynamic-array amortization.

**Common mistake:** Treating average-case and amortized analysis as synonyms, or describing one observed benchmark as a complexity proof.


## Follow-up prompts

Give an example of an amortized O(1) operation. How does expected hash-table complexity differ from amortized complexity?
