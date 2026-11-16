<!-- status: DRAFT | machine_io_candidate: true | topic: hash-tables | difficulty: INTERMEDIATE -->

# Group anagrams

**Status:** DRAFT — machine-readable input/output contract is a candidate and must be manually verified before judge activation.

Group words that contain the same letters with the same multiplicities.

## Constraints

Assume lowercase English letters.

## Example description

Input ['eat','tea','tan','ate','nat','bat'] forms three groups: ['eat','tea','ate'], ['tan','nat'], ['bat'].


## Input format

Read n followed by n lowercase words, one word per line.

## Output format

Print anagram groups in order of first appearance. Within each group, print words in input order. Print one group per line with words separated by one space.

## Sample input

```text
6
eat
tea
tan
ate
nat
bat
```

## Expected sample output

```text
eat tea ate
tan nat
bat
```


## Correctness, proof, and edge-case walkthrough (V29)

Use a canonical signature for each lowercase word: either its 26-letter frequency vector or a sorted copy of its characters. Two words are anagrams exactly when every letter occurs the same number of times, so their signatures are equal if and only if they belong to the same anagram group. Traverse input words in original order and append each word to the group associated with its signature. To preserve the specified output order, also record the first time each signature appears, or use an insertion-ordered map. Since words are appended as they are read, the order within each group is automatically the original input order.

A plain unordered hash-map iteration does not guarantee group order and can make output nondeterministic. Sorting the groups afterward by their first word is not equivalent when first appearance is the rule. Repeated identical words must remain repeated entries; do not deduplicate a group. The lowercase-English constraint allows a fixed 26-entry counter, but validate the input alphabet before indexing the counter.

**Boundary review.** Check `n=0`, one word, all words in one group, every word in a separate group, repeated identical words, empty strings if the line grammar permits them, and anagrams with different character order. Include words whose signatures collide only if the implementation's key encoding is ambiguous; serialize counters with unambiguous separators or fixed-width fields.

**Complexity.** For total character count `C` and `u` words, signature construction is `O(C)` with frequency vectors or `O(Σ |w| log |w|)` when sorting each word. Group storage is `O(C+u)`.
## Editorial checks before publication

Verify the input grammar, boundary cases, sample output, duplicate policy, overflow model, proof sketch, and complexity under the exact constraints. Add independent public and hidden testcases; the sample alone is not sufficient for judge activation.

## Hints

1. Use a canonical key such as a 26-count signature.
2. Append each word to the list associated with its key.

## Guided solution (DRAFT)

For total character count C, counting signatures takes O(C) time plus key/group storage; hash-map operations are expected constant time per key.
