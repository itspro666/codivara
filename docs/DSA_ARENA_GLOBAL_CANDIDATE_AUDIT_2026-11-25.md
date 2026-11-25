# Codivara DSA Arena — Global Candidate Inventory Audit

**Date:** 2026-11-25  
**Branch:** `feature/dsa-original-question-bank-batch-001`  
**Scope:** 1,030 candidate titles across 123 question-bank JSON packs. This is a title-level global overlap scan plus a structural/contract spot-check of the 14 newly added Arrays, Strings, and Advanced Algorithms packs. It is not a full editorial, legal, or executable-code audit.

## 1. Inventory totals by primary topic

| Primary topic | Candidate records |
|---|---:|
| Arrays | 100 |
| Strings | 70 |
| Hashing | 50 |
| Two Pointers | 40 |
| Sliding Window | 40 |
| Binary Search | 50 |
| Sorting | 30 |
| Recursion and Backtracking | 60 |
| Linked Lists | 45 |
| Stacks and Queues | 45 |
| Trees and Binary Trees | 90 |
| Binary Search Trees | 35 |
| Heaps and Priority Queues | 35 |
| Greedy Algorithms | 45 |
| Dynamic Programming | 100 |
| Graphs | 80 |
| Tries | 20 |
| Bit Manipulation | 30 |
| Intervals | 20 |
| Math and Number Theory | 25 |
| Advanced Algorithms | 20 |
| **Total** | **1,030** |

These are candidate inventory counts, not accepted or publication-ready problem counts.

## 2. Duplicate and semantic-overlap findings

The title-level scan surfaced the following clusters for human adjudication. A cluster is a **possible duplicate or cross-topic overlap**, not an automatic finding that two records are identical. The full statements, constraints, solution approaches, examples, and tests must be compared before deciding to retain, merge, re-scope, or reject a candidate.

### Arrays / Binary Search / Sorting / Heaps / Two Pointers
- First/last target occurrence: `CDA-ARR-0011`, `CDA-ARR-0012` vs `CDA-BS-0001`, `CDA-BS-0002`. The sorted-array precondition may distinguish the binary-search variants; finalize and compare contracts.
- Closest value / smallest absolute difference: `CDA-ARR-0045`, `CDA-ARR-0046` vs `CDA-SRT-0007`, `CDA-SRT-0008`, `CDA-BS-0006`, `CDA-TP-0019`, `CDA-TP-0024`.
- K-th selection and top-K frequency: `CDA-ARR-0051`–`0054` vs `CDA-HEAP-0008`, `CDA-HEAP-0012`, `CDA-HEAP-0023`, `CDA-SRT-0016`, and relevant Binary Search selection candidates.
- Frequency sorting: `CDA-ARR-0055` vs `CDA-SRT-0012`, `CDA-HEAP-0023`.
- Parity/sign partitioning: `CDA-ARR-0020`, `CDA-ARR-0021` vs `CDA-TP-0015`, `CDA-TP-0016`; the stability and partition contract must distinguish them if retained.
- Restricted duplicate/missing/majority/frequency candidates: `CDA-ARR-0031`, `0033`–`0039` vs `CDA-BS-0050`, `CDA-HSH-0012`, `CDA-HSH-0030`, `CDA-HSH-0031`.
- Array intersections and multiset equality: `CDA-ARR-0040`–`0044` vs `CDA-HSH-0005`, `0006`, `CDA-HSH-0026`, `CDA-TP-0007`, `CDA-TP-0030`.
- Minimum pair difference: `CDA-ARR-0048` vs `CDA-SRT-0007`; sorting and two-pointer solution variants may be the same core problem.
- Swap-to-sort / grouping candidates: `CDA-ARR-0098`, `0099` vs `CDA-SW-0023`, `CDA-SW-0032`, `CDA-SRT-0015`, `CDA-TP-0025`–`0026`.

### Arrays / Hashing / Sliding Window / Prefix Sums
- Subarray sum count/existence/longest: `CDA-ARR-0082`–`0084` vs `CDA-HSH-0016`, `0017`.
- Divisible-sum and balanced binary subarrays: `CDA-ARR-0086`, `0087` vs `CDA-HSH-0018`, `0023`, `CDA-SW-0025`.
- Fixed-width maximum/minimum windows: `CDA-ARR-0096`, `0097` vs `CDA-SW-0006`, `0007`, `CDA-HEAP-0015`.
- Bounded max-minus-min range: `CDA-ARR-0095` vs `CDA-SW-0005`.
- Shortest subarray reaching a threshold: `CDA-ARR-0085` vs `CDA-SW-0008`; signed-value support vs positive-only constraints may be a meaningful distinction.
- Prefix/range aggregates: `CDA-ARR-0071`, `0074` vs `CDA-INT-0017`, `0019` and advanced range-query structures. Confirm that each has a genuinely different operation model.

### Strings / Stacks and Queues / Recursion / Greedy / Sorting
- Reverse words and reverse characters within words: `CDA-STR-0042`, `0043` vs `CDA-TP-0031`, `0032`.
- Delimiter validation and balanced prefixes: `CDA-STR-0053`, `0064` vs `CDA-SQ-0002`, `CDA-SQ-0041`.
- Repetition decoding: `CDA-STR-0054` vs `CDA-SQ-0023`, `CDA-RB-0046`.
- Version comparison: `CDA-STR-0055` vs `CDA-SRT-0014`.
- Invalid-parentheses removal and expression evaluation: `CDA-STR-0065`, `0066` vs `CDA-RB-0047`, `0049`, `CDA-SQ-0021`.
- Unique-character partitioning: `CDA-STR-0068` vs `CDA-GRD-0014`.
- Frequency-based string sorting/anagram grouping: `CDA-STR-0047`–`0049` may overlap one another or existing string/hash frequency tasks depending on whether the output is grouping, counting, or ordering.

### Advanced Algorithms / Graphs / Tries / Trees / DP
- Prefix/suffix string indexing: `CDA-ADV-0003`–`0006` and `0015` vs `CDA-STR-0002`, `0004`, `0018`, `CDA-TRIE-0014`, `0015`. Keep only if the indexed query/operation contract is materially distinct.
- Tree path queries and decomposition: `CDA-ADV-0016`, `0017` vs `CDA-GRAPH-0070`–`0074` and binary-tree path candidates.
- Range-query structures: `CDA-ADV-0001`, `0002`, `0007`–`0010` vs array, interval, and graph offline-query candidates.
- Divide-and-conquer DP / convex hull / Li Chao: `CDA-ADV-0011`–`0013` vs Dynamic Programming optimization candidates; distinguish the optimization task from a generic technique demonstration.
- Aho-Corasick and trie pattern search: `CDA-ADV-0015` vs Trie and String pattern matching candidates.
- Tree centroid decomposition: `CDA-ADV-0017` vs `CDA-GRAPH-0073` (finding a centroid is not the same as centroid decomposition, but the task contract must demonstrate the distinction).
- NTT convolution: `CDA-ADV-0018` vs Math and Number Theory modular arithmetic/recurrence content; define the transform task and modulus constraints.

### Other notable cross-topic overlaps
- Greedy and interval scheduling: `CDA-GRD-0001`, `0002`, `0016`, `0026`, `0028` vs interval compatibility/weighted scheduling candidates. Distinguish objective, resource model, and endpoint semantics.
- Graph/Dynamic Programming path problems: several DAG paths, bounded-edge shortest paths, Hamiltonian paths, and bitmask assignment records span both topics. Cross-topic labels are acceptable only where the primary task and required technique genuinely differ.
- Recursion/DP/string segmentation, parentheses, and expression evaluation candidates need statement-level comparison to avoid duplicate problem contracts expressed with different solution paradigms.

## 3. Schema and contract completeness spot-check

- The 14 newly added packs (90 Arrays, 30 Strings, 20 Advanced Algorithms) each contain 10 records, expected ID ranges, and draft/unpublished/user-owned pack metadata.
- The sampled first record in each of those packs includes the expected top-level schema fields, but its input/output, examples, tests, editorial, complexity, and reference-solution content still contains explicit pending/generic placeholders.
- Across the new packs, the five testcase entries per candidate are placeholder slots, not concrete input/output pairs; all four reference-solution languages are marked pending.
- The previous audit notes already identify additional quality gaps in earlier Greedy, DP, Graph, Trie, Heap, Tree/BST, Stack/Queue, and other packs. These older records have not yet undergone a complete field-by-field content audit in this pass.
- No validators, compilers, or testcase runners were invoked. This preserves the user's deferred-validation instruction.

## 4. Disposition and next review gate

- No candidate was automatically deleted, merged, reclassified as accepted, or published. The overlap clusters require a human decision after statement-level comparison.
- No learner-visible exercise tables, judge configurations, migrations, database changes, or runner settings were touched.
- Rights review, editorial review, executable-solution review, and concrete-test verification remain outstanding.
- All candidates remain USER_OWNED / DRAFT / NOT_PUBLISHED; the judge remains disabled.
- GitHub is temporary staging only. GitLab remains authoritative; PR #3 remains open, draft, and unmerged.

**Audit conclusion:** The 1,030-record planning inventory exists, but the bank must not be represented as 1,030 unique, complete, accepted, or judge-ready questions. The immediate next task is statement-level adjudication of the listed overlap clusters, followed by full per-record contract and four-language solution/test completion.


## Follow-up inventory and audit reconciliation — 2026-11-25

The progress tracker was reconciled against the repository's 123 question-bank JSON pack paths and the 21-topic allocation table. The topic allocations sum to 1,030 candidate records: Arrays 100; Strings 70; Hashing 50; Two Pointers 40; Sliding Window 40; Binary Search 50; Sorting 30; Recursion and Backtracking 60; Linked Lists 45; Stacks and Queues 45; Trees and Binary Trees 90; Binary Search Trees 35; Heaps and Priority Queues 35; Greedy Algorithms 45; Dynamic Programming 100; Graphs 80; Tries 20; Bit Manipulation 30; Intervals 20; Math and Number Theory 25; Advanced Algorithms 20. All allocations now show their current candidate inventory rather than stale pre-authoring counts.

The duplicate-audit ledger has since advanced through pass 36. Passes 23–36 covered 650 candidate records: 355 across seven authored topics received contract-level comparisons, while 295 across seven later topics are placeholder-only and remain blocked from definitive semantic adjudication. The earlier global scan remains title-level evidence for all 1,030 candidates; it must not be mistaken for completed statement-level adjudication.

The tracker now distinguishes 5,150 declared testcase slots per language (five per candidate; 20,600 across four languages) from verified execution. Reference-solution executions remain zero. All candidates remain draft/unpublished; no automatic merges/deletions, acceptance, rights clearance, publication, or validation runs were performed. GitHub PR #3 remains temporary staging, open/draft/unmerged; GitLab remains authoritative.


## Next-agent continuation — 2026-11-25

The latest progress ledger and duplicate-adjudication log are authoritative for current counts and prior findings. Continue from `docs/DSA_ARENA_NEXT_AGENT_HANDOFF_2026-11-25.md`, not from an older generic instruction. The immediate workstream is Trie authoring readiness: inspect both Trie JSON packs on the current PR branch and complete the legacy-content comparison before changing any candidate. The legacy audit has already inspected `content/dsa/lessons/tries.md`, `content/dsa/exercises/tries-1.md`, `content/dsa/exercises/tries-2.md`, `content/dsa/interviews/tries.md`, and `content/dsa/implementations/python/trie_prefix_search.py`. Their blob SHAs and the overlap decisions are recorded in the handoff document. Do not repeat the 1,030-title scan or passes 1–36. The 295 placeholder records remain blocked until complete problem contracts exist. No acceptance, publication, validation, or execution is implied by inventory counts.

## Trie candidate disposition and authoring update — 2026-11-26

The Trie candidate inventory remains 20. A candidate-by-candidate disposition was added to the duplicate adjudication log. One candidate, CDA-TRIE-0003, has now been fully authored as a draft multiset problem with multiplicity-aware add/remove/exact/prefix operations, concrete examples, testcase pairs and four-language reference solutions. It remains DRAFT / NOT_PUBLISHED; this does not increase accepted or published counts. The other 19 Trie candidates remain unchanged and subject to the documented overlap/contract blockers. No validation, compilation, testcase execution, rights clearance, acceptance, publication or judge activation is claimed.


## Trie candidate contract update — 2026-11-26

CDA-TRIE-0005 has been fully drafted as a static dictionary query: select the longest word for which every non-empty prefix is present as a complete dictionary word, with lexicographically smallest tie-break and `-1` if none. The full statement, bounds, examples, five concrete input/output testcase definitions, hints, editorial, complexity and four-language reference solutions are present. Statement-level comparison against the 20 authored String candidates and the known legacy Trie exercises found no same-contract task; this is a preliminary distinctness disposition only. TRIE-0003 and TRIE-0005 are the two complete authored records in the current Trie increment; all remain draft/unpublished and acceptance count remains zero. No validation, compilation, execution, rights clearance, publication or judge activation was performed.
