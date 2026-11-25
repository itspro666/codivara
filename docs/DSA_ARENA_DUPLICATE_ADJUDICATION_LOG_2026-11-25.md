# DSA Arena Duplicate Adjudication Log — 2026-11-25

**Repository:** `itspro666/codivara`  
**Branch:** `feature/dsa-original-question-bank-batch-001`  
**Parent audit:** `docs/DSA_ARENA_GLOBAL_CANDIDATE_AUDIT_2026-11-25.md`  
**Purpose:** Persistent continuation ledger. Future agents MUST read this file and resume from the explicit next-start point below. Do not restart the global audit or repeat already recorded comparisons.

## 1. Scope and method of this pass

This first adjudication pass inspected full JSON content for selected candidate packs in Arrays, Hashing, Sorting, Strings, Two Pointers, Stacks/Queues, Recursion/Backtracking, and Greedy. It compared problem titles, statements, I/O contracts, examples, tests, and reference-solution fields where available.

A critical limitation emerged: many of the newer candidate records contain generic authoring templates rather than finalized problem contracts. For those records, title-level intent can expose obvious duplicates, but exact distinction cannot be certified until the problem statements and constraints are authored. Therefore this log separates **high-confidence duplicate candidates**, **possible overlaps**, and **distinct tasks**. It does not silently delete or rewrite candidate records.

## 2. High-confidence duplicate candidates — consolidation recommended

These records appear to express the same core problem, not merely the same algorithm. Retain one canonical candidate after content-owner approval and move the other(s) to a duplicate/superseded disposition; do not count both as unique accepted problems.

| Canonical recommendation | Duplicate candidate(s) | Reason / decision |
|---|---|---|
| `CDA-HSH-0005` | `CDA-ARR-0044` | Both ask whether two arrays have identical multisets, ignoring order and preserving multiplicities. Hashing record has a concrete statement, I/O, examples, tests, and four-language solutions; Arrays record is a generic placeholder. |
| `CDA-HSH-0026` | `CDA-ARR-0041` | Both compute multiset intersection with multiplicity equal to the minimum frequency. Hashing record specifies ascending output and has concrete examples/tests/solutions; Arrays record is generic. |
| `CDA-SRT-0007` | `CDA-ARR-0045` | Both find the pair of array values with minimum absolute difference. Sorting record specifies pair output and lexicographic tie-break; Arrays record is generic. Confirm the intended output contract before final consolidation. |
| `CDA-GRD-0014` | `CDA-STR-0068` | Both describe partitioning a string into the maximum number of contiguous segments such that each character occurs in at most one segment (the familiar last-occurrence partition contract). Greedy record contains a concrete statement/example; Strings record is still generic. Retain only one problem contract unless a materially different variant is authored. |
| `CDA-TP-0031` | `CDA-STR-0042` | Both reverse word order while preserving word contents. The exact whitespace policy is not yet finalized in the Strings record; do not count as distinct merely because the topic differs. |
| `CDA-TP-0032` | `CDA-STR-0043` | Both reverse characters independently within each word while preserving token order. The Strings record's separator policy is pending. |
| `CDA-SQ-0023` | `CDA-STR-0054`, `CDA-RB-0046` | All three describe decoding a nested repetition encoding. A recursive implementation versus a stack implementation is not by itself a distinct problem. Keep variants only if the grammar/limits/output contract is materially different. |
| `CDA-RB-0049` | `CDA-STR-0065` | Both remove the minimum number of parentheses to make a string valid. Same core optimization target; topic label does not make a duplicate unique. |
| `CDA-SQ-0021` | `CDA-STR-0066` | Both evaluate an infix/basic arithmetic expression. Retain separate records only if grammar, operator precedence, unary operators, or parsing guarantees materially differ. |

**Disposition:** These are logged as duplicate candidates with canonical recommendations. No JSON candidate was deleted, changed, merged, or marked accepted because the established workflow is additive and this pass is an audit; final retirement/aliasing requires explicit content-owner approval and a non-destructive migration plan.

## 3. Possible overlaps requiring a finalized contract comparison

| Candidate group | Current assessment | What must distinguish them |
|---|---|---|
| `CDA-ARR-0035` vs `CDA-HSH-0012` | Likely duplicate: both return a majority value (> n/2). | If both remain, one must have a materially different input/query/update model, not just a different algorithm. |
| `CDA-ARR-0038` vs `CDA-HSH-0008` | Likely duplicate: most-frequent value with tie handling. | Exact tie rule, whether one/all modes are returned, and output ordering. |
| `CDA-ARR-0040` vs `CDA-HSH-0006` | Likely duplicate: distinct common values in two arrays. | Confirm whether result ordering and duplicate treatment differ. |
| `CDA-ARR-0041` vs `CDA-HSH-0026` | High-confidence duplicate (see Section 2). | No meaningful distinction currently present. |
| `CDA-ARR-0044` vs `CDA-HSH-0005` | High-confidence duplicate (see Section 2). | No meaningful distinction currently present. |
| `CDA-ARR-0054` vs `CDA-HEAP-0012` | Same Top-K frequent values task likely. | Require explicit k bounds, tie policy, and whether output order is significant. |
| `CDA-ARR-0055` vs `CDA-SRT-0012` | Likely duplicate. Sorting record orders distinct values by decreasing frequency then ascending value and prints frequencies; Arrays record has same title-level objective but generic contract. | Keep one canonical output contract. |
| `CDA-ARR-0045` vs `CDA-SRT-0007` | High-confidence duplicate (see Section 2). | No meaningful distinction currently present. |
| `CDA-ARR-0099` vs `CDA-SRT-0015` | Likely duplicate: minimum arbitrary swaps to sort distinct values. | Confirm both allow the same swap operation and distinct-value precondition. |
| `CDA-ARR-0098` vs `CDA-SW-0023`, `CDA-SW-0032`, `CDA-TP-0025` | Related grouping/minimum-swaps family; not all are necessarily identical. | Distinguish target values, whether swaps are arbitrary or adjacent, and whether all ones or all values <= K are grouped. |
| `CDA-STR-0055` vs `CDA-SRT-0014` | **Not a duplicate as currently titled:** compare two version strings vs sort a collection of version strings. | Keep separate if the collection-sorting contract remains distinct. |
| `CDA-STR-0053` vs `CDA-SQ-0002` | Possible overlap: nested delimiter parsing vs validating a bracket-only string. | Source-text lexical rules, quote/comment handling, delimiter types, and malformed-token behavior. |
| `CDA-GRD-0014` vs `CDA-STR-0068` | High-confidence duplicate (see Section 2). | No meaningful distinction currently present. |

## 4. Data-quality defect discovered during comparison

- **`CDA-GRD-0017` — Minimize Adjacent Swaps to Balance Brackets:** the record's statement and title describe a bracket-string task, but its two PUBLIC testcase inputs are interval-pair data (e.g. a count followed by pairs such as `1 2`, `2 3`, etc.) and their outputs do not correspond to a bracket-string input. The hidden test placeholders are also generic. Mark this record **BLOCKED — testcase/contract mismatch**. Do not accept or use its test suite until the authoring contract and every test are rebuilt. No runner was invoked.
- Many newer Arrays and Strings records still use generic input/output, example, testcase, editorial, complexity, and four-language solution placeholders. This prevents genuine statement-level deduplication for those records. The placeholders are not valid examples or tests.

## 5. Progress boundary — what is and is not complete

- Completed: initial full-content comparison for the candidate pairs listed above; identified high-confidence duplicates and possible overlaps; documented one concrete Greedy testcase mismatch.
- Not completed: global pairwise semantic adjudication of all 1,030 records; no automated similarity output should be treated as a final decision.
- No duplicate records were deleted, merged, or accepted.
- No validators, compilers, testcase runners, migrations, database changes, or judge changes were performed.
- All candidates remain USER_OWNED / DRAFT / NOT_PUBLISHED; the judge remains disabled.
- GitLab remains authoritative. GitHub PR #3 remains draft and unmerged.

## 6. Mandatory next-start point for the next AI agent

**Do not start from the beginning. Continue from this section.**

1. Read this adjudication log and the parent global audit.
2. Resume with the remaining Arrays/Hashing/Heaps/Sliding Window overlap clusters, starting with:
   - `CDA-ARR-0035` vs `CDA-HSH-0012` (majority element),
   - `CDA-ARR-0038` vs `CDA-HSH-0008` (most frequent value),
   - `CDA-ARR-0040` vs `CDA-HSH-0006` (distinct intersection),
   - `CDA-ARR-0054` vs `CDA-HEAP-0012` (Top-K frequent),
   - `CDA-ARR-0055` vs `CDA-SRT-0012` (frequency ordering),
   - then subarray/window families and swap/grouping families from the parent audit.
3. For each pair, compare full statement, input/output, constraints, examples, tests, and four-language solutions. Record a disposition of DUPLICATE, DISTINCT, POSSIBLE_OVERLAP, or BLOCKED with a short reason. Do not infer uniqueness from topic labels or different algorithms.
4. Where the contract is generic/pending, mark BLOCKED rather than pretending a definitive comparison was possible. Do not manufacture missing tests or run validators/compilers/testcase runners until the user lifts the deferral.
5. After Arrays/Hashing/Heap/Window, continue the Strings/Stacks/Recursion/Greedy groups, then Advanced Algorithms/Graphs/Tries/Trees/DP groups.
6. Only after the overlap ledger is adjudicated should content-owner-approved duplicate retirement/merging and complete problem authoring begin. Keep changes additive and non-destructive unless separately authorized.

**Next agent's first action:** inspect the six pack files needed for the first five clusters above, then append dispositions to this log. Do not regenerate the inventory table, recount the 1,030 candidates, or rerun already documented comparisons.


## 7. Adjudication pass 2 — Arrays / Hashing / Heap / Sorting (2026-11-25)

Inspected the complete JSON records for the first five continuation clusters across the relevant Arrays, Hashing, Heap, and Sorting packs. Compared statement, I/O, constraints, examples, editorial, complexity, language solution fields, and testcase definitions. No validators, compilers, or testcase runners were invoked.

| Cluster | Disposition | Finding |
|---|---|---|
| `CDA-ARR-0035` vs `CDA-HSH-0012` | **DUPLICATE candidate** | Both seek a value occurring strictly more than half the array positions, or report none. The Arrays record is a generic placeholder; Hashing provides the concrete contract. Recommend `CDA-HSH-0012` as canonical, subject to content-owner approval. |
| `CDA-ARR-0038` vs `CDA-HSH-0008` | **BLOCKED** | Both seek the most frequent value, but the Arrays record does not specify its tie rule or empty-input behavior. Hashing specifies smallest numeric value on ties and `NONE` for empty input. Finalize the Arrays contract before deciding whether it is identical or a deliberate variant. |
| `CDA-ARR-0040` vs `CDA-HSH-0006` | **DISTINCT as currently scoped; Arrays remains blocked for acceptance** | Arrays says to return the common distinct values; Hashing asks only for the count of distinct common values. Different required outputs make these different problem contracts, even though the underlying set-intersection computation is related. Arrays output ordering and full I/O still need authoring. |
| `CDA-ARR-0054` vs `CDA-HEAP-0012` | **BLOCKED / likely overlap** | Both are Top-K frequent values. Heap specifies k, descending frequency, ascending numeric tie-break, and an ordered result; Arrays has no finalized k input, output, tie rule, examples, or implementations. No evidence of a distinct contract yet. |
| `CDA-ARR-0055` vs `CDA-SRT-0012` | **BLOCKED / related frequency-ordering tasks** | Both sort/order values by frequency with a value tie-break. Sorting explicitly emits each distinct value once with its frequency; Arrays does not define whether it emits all occurrences or distinct-value/count records. Resolve this output distinction before final disposition. |

### Pack-quality observations from this pass

- Arrays candidates `CDA-ARR-0035`, `0038`, `0040`, `0054`, and `0055` contain generic/pending contract fields, placeholder examples and testcase inputs/outputs, pending editorials/complexity, and pending four-language implementations. These are not usable tests or executable solutions.
- `CDA-HSH-0012`, `CDA-HSH-0008`, and `CDA-HSH-0006` have concrete contracts, examples, four language implementations, and concrete test definitions.
- `CDA-HEAP-0012` has a partially specified Top-K contract and examples, but its reference-solution fields are algorithm notes rather than executable implementations and its hidden tests are descriptive placeholders. It is not acceptance-ready.
- `CDA-SRT-0012` has a concrete frequency-reporting contract, examples, four implementations, and concrete test definitions.
- No candidate was deleted, rewritten, merged, accepted, or published. No database, migration, learner-visible table, judge, or runner setting was changed.

### Next continuation point

Continue with the remaining subarray/prefix-sum and sliding-window clusters from Section 2 of the parent global audit. Start with `CDA-ARR-0082`–`0087` against `CDA-HSH-0016`–`0018`, `CDA-HSH-0023`, and `CDA-SW-0025`; then compare fixed-width/bounded windows (`ARR-0095`–`0097`, `SW-0005`–`0008`, `HEAP-0015`) and swap/grouping clusters. Do not repeat the five comparisons in this section. Continue marking generic contracts BLOCKED and preserve the no-runner deferral.


## 8. Adjudication pass 3 — subarray / prefix-sum / sliding-window (2026-11-25)

Inspected the full records for Arrays `CDA-ARR-0082`–`0087`, Hashing `CDA-HSH-0016`–`0018` and `0023`, and Sliding Window `CDA-SW-0005`–`0008` and `0025`. Compared contracts, constraints, examples, editorials, complexity, all four reference-solution fields, and test definitions. No validators, compilers, or testcase runners were invoked.

| Cluster | Disposition | Finding |
|---|---|---|
| `CDA-ARR-0082` vs `CDA-HSH-0016` | **DUPLICATE candidate** | Both count non-empty contiguous subarrays with sum exactly a target, including signed values. Hashing supplies the complete target input, output, signed-value constraints, examples, prefix-frequency editorial, four implementations, and concrete tests. Arrays is generic/pending. Recommend `HSH-0016` canonical, subject to content-owner approval. |
| `CDA-ARR-0083` vs `CDA-HSH-0016` / `0017` | **BLOCKED / related contracts** | Arrays says return one matching subarray; HSH-0016 counts all matches and HSH-0017 returns the longest matching length. The Arrays record lacks target placement, output range format, and tie rule. It may be a distinct witness-output task, but cannot be finalized until the contract is written. |
| `CDA-ARR-0084` vs `CDA-HSH-0017` | **DUPLICATE candidate** | Both seek the maximum length of a contiguous subarray with sum exactly K and support signed values. HSH-0017 has a concrete complete contract and first-occurrence prefix-sum implementation; Arrays is generic/pending. Recommend `HSH-0017` canonical, subject to approval. |
| `CDA-ARR-0085` vs `CDA-SW-0008` | **DISTINCT if Arrays signed-value support is retained; Arrays still blocked for acceptance** | Arrays title/statement and signed-value constraints allow negative values; SW-0008 explicitly requires strictly positive values and a positive target, enabling the standard two-pointer window. Signed-value support changes the valid algorithmic domain. Arrays still lacks target I/O, result details, examples, tests, and solutions. |
| `CDA-ARR-0086` vs `CDA-HSH-0018` | **DUPLICATE candidate** | Both count non-empty contiguous subarrays whose sum is divisible by positive K, including negative array values and normalized remainders. HSH-0018 provides the concrete contract, implementations, and tests. Recommend `HSH-0018` canonical, subject to approval. |
| `CDA-ARR-0087` vs `CDA-HSH-0023` | **DUPLICATE candidate** | Both find the maximum length of a contiguous binary subarray with equal zero and one counts. HSH-0023 provides a complete binary input contract and four implementations/tests; Arrays is generic/pending. Recommend `HSH-0023` canonical, subject to approval. |
| `CDA-ARR-0087` vs `CDA-SW-0025` | **DISTINCT** | SW-0025 counts binary subarrays with an exact sum target; ARR-0087/HSH-0023 maximize the length under equal zero/one counts. These have different objectives and output contracts. |
| `CDA-ARR-0086` vs `CDA-SW-0025` | **DISTINCT** | Divisibility by arbitrary positive K is not the same contract as exact sum on a binary array. Their prefix/window counting techniques do not make them duplicates. |
| `CDA-ARR-0085` vs `CDA-SW-0005` | **DISTINCT** | Minimum-length threshold-sum range and longest range with max-minus-min bounded are different objectives and predicates. |

### Additional Sliding Window pack observations

- `CDA-SW-0005` defines the longest window with max-minus-min <= k, with monotonic deques and concrete four-language implementations/tests. Its first public example's prose is internally inconsistent: the stated output is 3, while the explanation concludes 2 and mislabels ranges. Treat that explanation as a content defect; do not change the record in this adjudication pass.
- `CDA-SW-0006` and `CDA-SW-0007` are distinct contracts: maximum per fixed-width window vs minimum per fixed-width window. Each has concrete implementations and testcases.
- `CDA-SW-0008` is specifically positive-only shortest-subarray-at-least-target, not a general signed-value version.
- `CDA-SW-0025` is exact-sum counting for binary arrays, distinct from equal-zero/one maximum-length and arbitrary-K divisible-sum tasks.
- The six inspected Arrays records `ARR-0082`–`0087` remain generic/pending across I/O, examples, editorials, complexity, reference solutions, and concrete tests. These placeholders are not valid examples/tests or executable solutions.

### Next continuation point

Continue with the fixed-width/bounded-window group: compare `CDA-ARR-0095` against `CDA-SW-0005`, `ARR-0096` against `SW-0006` and `HEAP-0015`, and `ARR-0097` against `SW-0007` and `HEAP-0015`. Then review swap/grouping clusters `ARR-0098`–`0099` vs `SW-0023`, `SW-0032`, `SRT-0015`, and `TP-0025`–`0026`. Do not repeat the comparisons in this section; preserve the no-runner deferral and non-destructive policy.


## 9. Adjudication pass 4 — fixed-window and sorting/grouping (2026-11-25)

Inspected full records for Arrays `CDA-ARR-0095`–`0099`, Sliding Window `CDA-SW-0005`–`0007`, Heap `CDA-HEAP-0015`, and Sorting `CDA-SRT-0015`. Compared statement, input/output, constraints, examples, editorial, complexity, four solution fields, and tests. No validators, compilers, or testcase runners were invoked.

| Cluster | Disposition | Finding |
|---|---|---|
| `CDA-ARR-0095` vs `CDA-SW-0005` | **DUPLICATE candidate** | Both ask for the longest contiguous window whose maximum minus minimum is at most k. SW-0005 has the concrete n/k input, max/min deque contract, implementations, and tests. Arrays is generic/pending. Recommend SW-0005 canonical, subject to approval. |
| `CDA-ARR-0096` vs `CDA-SW-0006` | **DUPLICATE candidate** | Both output the maximum of every contiguous fixed-width window in left-to-right order. SW-0006 provides the complete contract and concrete implementations/tests. |
| `CDA-ARR-0096` vs `CDA-HEAP-0015` | **DUPLICATE candidate** | Same fixed-window maximum output contract; the heap approach is an algorithmic alternative, not a distinct problem statement. HEAP-0015 is weaker: reference solutions are pseudocode notes and hidden tests are generic placeholders. Prefer SW-0006 as canonical because its deque solution is concrete and O(n). |
| `CDA-ARR-0097` vs `CDA-SW-0007` | **DUPLICATE candidate** | Both output the minimum of every contiguous fixed-width window. SW-0007 provides a concrete contract, implementations, and tests. |
| `CDA-ARR-0098` vs swap/grouping family | **BLOCKED** | Arrays only says group values satisfying an unspecified predicate. Without predicate, swap operation (arbitrary vs adjacent), target block semantics, and input/output contract, it cannot be compared reliably with one-count, <=K grouping, or other swap tasks. |
| `CDA-ARR-0099` vs `CDA-SRT-0015` | **DUPLICATE candidate** | Both require the minimum number of arbitrary swaps to sort an array of distinct integers. SRT-0015 specifies distinctness and arbitrary swaps and has concrete cycle-decomposition solutions/tests; ARR-0099 is generic/pending. Recommend SRT-0015 canonical, subject to approval. |

### Quality notes

- `CDA-ARR-0095`–`0099` remain generic/pending in input/output, examples, editorials, complexity, reference solutions, and testcase values. Their placeholder slots are not tests.
- `CDA-HEAP-0015` is a technique-specific restatement of fixed-window maximum, not a separate objective; its four language solution fields contain implementation notes rather than executable programs, and its hidden tests are descriptive placeholders.
- `CDA-SW-0005` has a first PUBLIC example explanation inconsistent with its stated output, as already noted in Section 8; no change was made.
- `CDA-SW-0006`, `CDA-SW-0007`, and `CDA-SRT-0015` have concrete contracts, reference implementations, and test values. No correctness execution was performed.
- No candidate was changed, deleted, merged, accepted, or published.

### Next continuation point

Continue swap/grouping adjudication by locating and comparing the full records for `CDA-SW-0023`, `CDA-SW-0032`, `CDA-TP-0025`, and `CDA-TP-0026` against `CDA-ARR-0098`; include `CDA-ARR-0099` / `CDA-SRT-0015` only as a recorded duplicate already adjudicated here (do not repeat it). Distinguish target predicate (ones vs values <= K), arbitrary vs adjacent swaps, whether a minimum swap count or resulting arrangement is requested, and any distinct-value preconditions. Then continue the other clusters in the parent audit. Preserve all no-runner and non-destructive constraints.


## Duplicate adjudication pass 5 — minimum-swaps grouping (2026-11-25)

### Records inspected
Full records were inspected for CDA-ARR-0098, CDA-SW-0023, CDA-SW-0032, CDA-TP-0025, and CDA-TP-0026, including statement, input/output, constraints, examples, hints, editorial, complexity, starter contracts, all four reference-solution fields, and all five testcase entries.

### Findings

| Pair / cluster | Disposition | Evidence and rationale |
|---|---|---|
| ARR-0098 vs SW-0023 | **BLOCKED / likely same family** | ARR-0098 is an unfinalized generic placeholder: its predicate, window width, output, tie behavior, and swap semantics are not specified. SW-0023 concretely asks for minimum arbitrary swaps to group all values <= k, with a fixed window whose width is the global qualifying count. No definitive duplicate decision can be made until ARR-0098 receives a concrete contract. |
| ARR-0098 vs SW-0032 | **BLOCKED / likely same family** | ARR-0098 does not specify a predicate or swap semantics. SW-0032 concretely asks for minimum arbitrary swaps to group all ones in a binary array, minimizing zeroes in a window of width equal to the number of ones. |
| SW-0023 vs SW-0032 | **DUPLICATE candidate / specialization** | Both ask for the minimum number of arbitrary swaps to group qualifying values in one contiguous segment. Both use the same global qualifying-count window width and minimize the number of non-qualifying elements inside. SW-0032's binary-one predicate is a specialized instance of the more general predicate in SW-0023. Recommend retaining SW-0023 as the generalized canonical candidate and referring SW-0032 for human content-owner review; do not delete, merge, or reclassify either automatically. |
| TP-0025 vs ARR-0098 / grouping cluster | **DISTINCT** | TP-0025 minimizes boats under a two-person capacity constraint using sorted greedy pairing. It does not arrange qualifying values into a contiguous segment and does not minimize arbitrary swaps. |
| TP-0026 vs ARR-0098 / grouping cluster | **DISTINCT** | TP-0026 maximizes one-to-one child/cookie assignments under a size threshold after sorting two independent lists. It is a matching/resource-allocation objective, not contiguous grouping or swap minimization. |

### Quality and review status
- SW-0023 and SW-0032 have concrete statements, I/O, examples, O(n) editorials, four-language reference implementations, and five concrete testcase entries each. Their semantic overlap is based on full task contracts and the shared invariant, not title similarity alone.
- ARR-0098 remains generic/pending in the statement, I/O, examples, editorial, complexity, starter signatures, all four reference implementations, and testcase payloads. It is not acceptance-ready and cannot serve as a definitive comparator.
- TP-0025 and TP-0026 have concrete, distinct contracts and implementations. Their editorial hints contain a copied generic phrase about an interval that is incongruous with the stated resource-allocation tasks; this is a documentation-quality defect to log for later editorial review, not evidence of duplicate problem contracts.
- No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed. No candidate was modified, deleted, merged, accepted, or published. All remain USER_OWNED / DRAFT / NOT_PUBLISHED.

### Next start point
Continue the global cross-topic audit with the next not-yet-adjudicated clusters from the global audit and original log: first/last target occurrence (ARR-0011/0012 vs BS-0001/0002), then closest/smallest absolute difference (ARR-0045/0046 vs SRT-0007/0008, BS-0006, TP-0019/0024). Inspect full records before disposition. Do not repeat passes 1–5.


## Duplicate adjudication pass 6 — target occurrence and absolute-difference clusters (2026-11-25)

### First/last target occurrence
Full records inspected: ARR-0011, ARR-0012, BS-0001, and BS-0002.

| Pair | Disposition | Rationale |
|---|---|---|
| ARR-0011 vs BS-0001 | **BLOCKED / related but not equivalent as specified** | ARR-0011 describes a first-occurrence linear scan on a general array; BS-0001 requires a strictly increasing array and returns the unique exact-match index by binary search. The ARR record's input/output remain generic placeholders and it has no explicit target token in its input grammar. A concrete finalized ARR contract is needed before adjudication. |
| ARR-0012 vs BS-0002 | **BLOCKED / likely overlap** | Both name the last index containing target and return -1 when absent. BS-0002 requires non-decreasing order and uses binary search; ARR-0012 says scan the full array and has no sorted precondition. The generic ARR input/output/test placeholders prevent deciding whether the intended general-array contract is materially distinct or merely a redundant linear version. |

ARR-0011 and ARR-0012 remain non-acceptance-ready: their examples, output grammar, editorial, complexity, starter signatures, four reference solutions, and testcase payloads are generic/pending.

### Closest / smallest absolute difference
Full records inspected: ARR-0045, ARR-0046, SRT-0007, SRT-0008, BS-0006, and TP-0024. TP-0019 was not located in the inspected two-pointer packs and is explicitly left unreviewed; no conclusion is made about it.

| Pair / cluster | Disposition | Rationale |
|---|---|---|
| ARR-0045 vs SRT-0007 | **DUPLICATE candidate** | Both seek two elements from one array minimizing absolute difference. SRT-0007 specifies ascending pair output, lexicographically smallest tie, NONE for n<2, and a sort-plus-adjacent scan. ARR-0045 is a generic placeholder with no finalized pair/output/tie contract. Recommend SRT-0007 as canonical; ARR-0045 is a likely duplicate candidate subject to human review. |
| ARR-0046 vs BS-0006 | **BLOCKED / likely overlap** | Both seek the array value closest to a target, with BS-0006 explicitly breaking equal-distance ties toward the smaller value. ARR-0046's title and summary imply the same objective, but its target input position, sortedness precondition, tie rule, and output contract are unresolved placeholders. Do not claim equivalence until ARR-0046 is finalized. |
| ARR-0045 vs TP-0024 | **DISTINCT** | ARR-0045 concerns a pair within one array; TP-0024 selects one value from each of two sorted arrays and uses a two-pointer scan with lexicographic pair tie-breaking. |
| SRT-0007 vs TP-0024 | **DISTINCT** | Both minimize an absolute difference, but SRT-0007 chooses two distinct elements from one array and outputs the value pair; TP-0024 chooses across two independent sorted arrays. The domains, preconditions, and output pair semantics differ. |
| ARR-0046 vs SRT-0008 | **DISTINCT objective** | ARR-0046 seeks one closest value to a target; SRT-0008 sorts and returns the entire input sequence by distance from a target, preserving duplicates. |
| BS-0006 vs SRT-0008 | **DISTINCT objective** | BS-0006 returns one nearest value from a sorted array; SRT-0008 orders every value by distance and a numeric tie-break. |

SRT-0007, SRT-0008, BS-0006, and TP-0024 have concrete contracts and four-language reference implementations/test definitions. ARR-0045 and ARR-0046 remain generic/pending across statement details, I/O, examples, editorial, complexity, implementations, and tests. No correctness execution was performed.

### Review boundary and next start point
- No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed. No candidates were modified, deleted, merged, accepted, or published; all remain USER_OWNED / DRAFT / NOT_PUBLISHED.
- TP-0019 remains uninspected; locate its exact pack and inspect it before closing the absolute-difference family.
- Next continue with Kth selection / Top-K clusters (ARR-0051–0054 against Heap, Sorting, and Binary Search records), then parity/sign partition and duplicate/missing/frequency clusters. Do not repeat passes 1–6.


## Duplicate adjudication pass 7 — order statistics, medians, frequency selection, and distance ordering (2026-11-25)

### TP-0019 completion — closest pair sum vs closest pair difference

Inspected the complete `CDA-TP-0019` record in `original-two-pointers-batch-004.json`. It selects two distinct positions minimizing `|A[i]+A[j]|`, with ascending-value lexicographic tie-breaking. This is **DISTINCT** from `CDA-ARR-0045` / `CDA-SRT-0007`, which minimize `|A[i]-A[j]|`. The objective functions differ; a pair summing closest to zero need not have the smallest pairwise difference. TP-0019 has concrete input/output, examples, O(n log n) sorting plus two-pointer editorial, four reference implementations, and concrete test definitions. No execution was performed.

### ARR-0051–0054 selection and frequency candidates

Inspected the full candidate records in `original-arrays-batch-006.json` and the relevant Heap, Sorting, and Binary Search comparators.

| Cluster | Disposition | Evidence / rationale |
|---|---|---|
| `ARR-0051` vs `HEAP-0008` | **BLOCKED / likely duplicate** | Both intend the k-th smallest value in an unsorted array. HEAP-0008 explicitly counts duplicate occurrences and supplies n,k input, examples, and a bounded max-heap solution. ARR-0051 still has no finalized k input grammar, duplicate/rank semantics, examples, executable solutions, or concrete tests. If ARR-0051 does not introduce a materially different rank contract, recommend HEAP-0008 canonical. |
| `ARR-0052` vs `SRT-0016` | **BLOCKED / likely duplicate** | Both intend the k-th largest value in an unsorted array. SRT-0016 explicitly counts duplicate occurrences and uses three-way Quickselect. ARR-0052's rank/duplicate/output contract remains generic. A finalized contract is required before confirming equivalence; if it retains the same multiset-rank semantics, recommend SRT-0016 canonical. |
| `ARR-0053` vs `HEAP-0016` | **DISTINCT** | ARR-0053 asks for one median of a static unsorted array. HEAP-0016 emits a median after every stream insertion. The output cardinality and processing model differ. |
| `ARR-0053` vs `BS-0024` / `BS-0027` | **DISTINCT** | BS-0024 is a row-wise sorted matrix with odd total size; BS-0027 combines two already-sorted arrays and defines the even-length arithmetic mean. Neither is the same static unsorted-array contract. |
| `ARR-0054` vs `HEAP-0012` | **DUPLICATE candidate** | Both select the k highest-frequency values and break frequency ties by smaller numeric value. HEAP-0012 has concrete examples and a heap/frequency-map approach; ARR-0054 is a generic placeholder. Recommend HEAP-0012 canonical, subject to human approval. |
| `ARR-0054` vs `SRT-0012` | **DISTINCT output contract** | SRT-0012 emits every distinct value with its frequency in descending-frequency / ascending-value order; it does not select only the top k values. |
| `ARR-0055` vs `HEAP-0023` / `SRT-0012` | **BLOCKED / likely frequency-order overlap** | ARR-0055 does not specify ascending vs descending frequency, value tie direction, whether duplicates are expanded, or whether frequencies are printed. HEAP-0023 expands all values by ascending frequency then descending value; SRT-0012 emits distinct value-frequency rows by descending frequency then ascending value. Finalize ARR-0055's output and comparator before deciding whether it is a duplicate or a distinct ordering task. |
| `ARR-0056` vs `SRT-0008` | **DUPLICATE candidate** | Both sort all input values by increasing absolute distance from a pivot/target and use smaller numeric value first for equal distances; duplicates are preserved. SRT-0008 has the complete contract and concrete tests. Recommend SRT-0008 canonical, subject to human approval. |

ARR-0051–0056 remain generic placeholders; their placeholder examples/tests and pending reference-solution strings are not acceptance-ready material. No records were changed, deleted, merged, accepted, or published.

### Binary-search selection comparators reviewed

The row-wise sorted matrix (`BS-0023`), row-and-column sorted matrix (`BS-0025`), two-sorted-array kth element (`BS-0026`), median of two sorted arrays (`BS-0027`), multiplication-table kth value (`BS-0039`), pair-distance selection (`BS-0040`), pair-sum selection (`BS-0042`), and pair-product selection (`BS-0043`) have distinct input domains or selection objects from ARR-0051–0053. No additional same-contract duplicate was identified in these comparators.

### Next continuation

Continue with parity/sign partition and frequency clusters, starting with ARR-0020/0021 and ARR-0060 against TP-0016 and the Sliding Window parity records; then ARR-0014/0037/0039 and ARR-0054/0055 against Hashing/Heap/Sorting. Do not repeat TP-0019 or the order-statistic comparisons above.


## Duplicate adjudication pass 8 — parity and sign partition (2026-11-25)

### Records compared

Inspected Arrays `CDA-ARR-0020`, `CDA-ARR-0021`, and `CDA-ARR-0060`, Two Pointers `CDA-TP-0016`, and Sliding Window `CDA-SW-0015`, `CDA-SW-0020`, and `CDA-SW-0038`.

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `ARR-0020` vs `TP-0016` | **DISTINCT predicate** | ARR-0020 partitions negative values before non-negative values; TP-0016 partitions even values before odd values. Sign and parity are independent classifications, including for negative even/odd integers. |
| `ARR-0021` vs `TP-0016` | **BLOCKED / likely duplicate** | Both partition one integer array into even values followed by odd values. TP-0016 explicitly allows any relative order within each group and has a complete in-place two-pointer contract. ARR-0021 leaves stability unspecified and otherwise has generic I/O/examples/solutions/tests. If ARR-0021 does not define a materially stronger stable-partition requirement, it is a duplicate candidate; if it requires stable order, content owners must decide whether that is a distinct contract or a stricter variant. |
| `ARR-0060` vs `SW-0015` | **DISTINCT objective** | ARR-0060 asks for the longest contiguous segment whose adjacent values alternate parity. SW-0015 maximizes window length subject to at most K odd values; it does not require adjacent parity alternation. |
| `ARR-0060` vs `SW-0020` / `SW-0038` | **DISTINCT objective/output** | SW-0020 counts all subarrays containing exactly K odd values; SW-0038 counts fixed-width windows containing exactly K odd values. ARR-0060 returns a maximum alternating-parity segment, not a count of windows/subarrays by odd-count threshold. |

No direct same-contract comparator was found for ARR-0020 among the inspected Two Pointers and Sliding Window candidates. ARR-0020, ARR-0021, and ARR-0060 remain generic placeholders; no candidate changes or acceptance decisions were made.

## Duplicate adjudication pass 9 — frequency and ordering clusters (2026-11-25)

### Findings

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `ARR-0014` vs `HSH-0011` | **BLOCKED / possible overlap** | Both concern a value-frequency table. HSH-0011 prints only observed distinct values in ascending numeric order. ARR-0014 says the domain is explicitly bounded, which could require a row for every domain value including zero-frequency values. ARR-0014's input/output and examples are placeholders, so the inclusion of absent domain values cannot be determined. |
| `ARR-0037` vs `HSH-0031` | **BLOCKED / generalization overlap** | ARR-0037 describes values with frequency greater than n/k for a specified fractional threshold; HSH-0031 returns values occurring more than n/3. If ARR-0037's k is a parameter and k=3 is allowed, HSH-0031 is a specialization. The ARR parameter grammar, strict threshold formula, output ordering, and examples remain undefined; finalize these before deciding whether to retain a generalized version or treat it as duplicate. |
| `ARR-0039` vs `HSH-0008` | **DISTINCT objective** | ARR-0039 selects the least-frequent value; HSH-0008 selects the most-frequent value. Opposite optimization objectives are not duplicates. |
| `ARR-0039` vs `HEAP-0023` / `SRT-0012` | **DISTINCT output contract** | HEAP-0023 and SRT-0012 order all values / distinct frequency rows; ARR-0039 selects one least-frequent value. |
| `ARR-0054` vs `HEAP-0012` | **DUPLICATE candidate (reaffirmed)** | Top-K frequent values with smaller numeric value as frequency tie-break; adjudicated in pass 7. No new decision or repeated record inspection is implied here. |
| `ARR-0055` vs `HEAP-0023` / `SRT-0012` | **BLOCKED** | Frequency direction, tie direction, whether output expands duplicates, and whether counts are printed remain unspecified; pass 7 records the full comparison. Do not repeat or infer a disposition. |

### Review boundary

All Arrays records referenced above remain generic/pending in their problem-specific I/O, examples, editorial, complexity, executable solutions, and concrete testcase payloads. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed. No candidates were changed, deleted, merged, accepted, or published.

### Next continuation

Continue with the next unreviewed Arrays clusters, prioritizing run-length encoding/compression (`ARR-0057`–`0059`) against Strings and existing encoding exercises, then inspect `ARR-0061`–`0069` against relevant Arrays, Binary Search, Sorting, and related topic records. Preserve all earlier dispositions and do not repeat passes 1–9.


## Duplicate adjudication pass 10 — run-length encoding and decoding (2026-11-25)

### Records reviewed

Inspected Arrays `CDA-ARR-0057`–`0059` and the relevant Strings records `CDA-STR-0014` and `CDA-STR-0054`.

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `ARR-0057` vs `ARR-0058` | **DUPLICATE candidate** | Both describe the same operation: scan an integer array and encode each maximal contiguous run as a value/count (or value/length) pair. No difference in predicate, run boundaries, or output objective is specified. ARR-0057's “Merge Overlapping Value Runs” title does not establish a distinct merge operation; its actual statement is run-length encoding. Recommend retaining ARR-0058 as the clearer canonical title and treating ARR-0057 as a duplicate candidate, subject to content-owner approval. |
| `ARR-0058` vs `STR-0014` | **CROSS-TOPIC specialization / semantic overlap** | Both perform run-length encoding of consecutive equal symbols. STR-0014 is limited to lowercase English characters and emits compact character-plus-decimal-count text (including count 1); ARR-0058 targets signed integer values and proposes value/count pairs. This is the same core algorithm in different input/output domains, not an identical I/O contract. Flag for curriculum-owner decision on whether a topic-specific string exercise is worth retaining alongside the generalized integer-array version. |
| `ARR-0059` vs `STR-0054` | **RELATED pattern, distinct encoding contract** | Both decode repetition/run-length data, but STR-0054 describes a count-character grammar while ARR-0059 describes validated integer value-count pairs and an output-size limit. The serialized grammar, data domain, malformed-input rules, and output contract differ. Do not merge based on the shared decoding pattern alone; ARR-0059's pair grammar and overflow/expansion limits must first be finalized. |

All three ARR records remain generic placeholders: their I/O grammar, examples, editorial, complexity, starter/reference implementations, and concrete tests are not acceptance-ready. No candidate content was changed.

### Review boundary

No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed. No records were deleted, merged, accepted, or published.

## Duplicate adjudication pass 11 — contiguous segments, local extrema, peaks, and rank compression (2026-11-25)

### ARR-0061–0069 comparisons

| Candidate / comparator | Disposition | Evidence / rationale |
|---|---|---|
| `ARR-0061` vs `ARR-0004` | **DISTINCT** | ARR-0061 seeks a longest contiguous arithmetic-progression segment (equal adjacent differences); ARR-0004 seeks a strictly increasing contiguous run. An arithmetic segment may be constant or decreasing, and an increasing run need not have a constant difference. |
| `ARR-0062` vs `BS-0013` | **DISTINCT objective and input contract** | ARR-0062 asks for the length of a longest strictly rising-then-falling contiguous segment inside an arbitrary array. BS-0013 assumes the entire input is already strictly bitonic and returns its peak index. |
| `ARR-0063` vs `ARR-0004` | **DISTINCT** | Longest strictly decreasing contiguous run versus longest strictly increasing contiguous run; opposite predicates. |
| `ARR-0064` vs `ARR-0065` | **RELATED / BLOCKED overlap** | ARR-0064 counts strict interior valleys. ARR-0065 returns positions of strict local maxima or minima and mentions an endpoint policy. A count of valleys could be derived from the positions only if ARR-0065 includes interior minima under exactly the same strict-neighbour rule; its endpoint and output contract is not finalized. Keep blocked pending those details; the output shapes also differ (count vs index list). |
| `ARR-0064` vs `ARR-0001` | **DISTINCT predicate** | ARR-0001 counts strict interior peaks; ARR-0064 counts strict interior valleys. |
| `ARR-0065` vs `ARR-0001` | **RELATED, not duplicate** | ARR-0065 includes local maxima as well as minima and returns positions; ARR-0001 counts only strict interior peaks. ARR-0001 is a narrower predicate and different output contract. |
| `ARR-0066` vs `BS-0013` | **DISTINCT** | ARR-0066 validates whether an arbitrary array has a non-empty strict rise followed by a strict fall. BS-0013 has a strict-bitonic input guarantee and returns the peak index; it does not validate arbitrary input. |
| `ARR-0067` vs `BS-0013` | **DISTINCT** | ARR-0067 locates both boundaries of an equal-valued maximum plateau under a unimodality guarantee. BS-0013 requires a strictly bitonic array with a single peak index; equal-valued peak plateaus are excluded by its strictness contract. |
| `ARR-0068` vs `SRT-0006` | **DISTINCT ranking semantics** | ARR-0068 proposes one-based dense ranks of sorted distinct values, preserving original positions (equal values share a rank and the next distinct value receives the next integer). SRT-0006 assigns competition ranks to scores (ties share a rank and the next rank skips the size of the tie group). |
| `ARR-0069` vs `ARR-0068` | **RELATED / output-extension overlap** | Both appear to produce dense rank representations. ARR-0069 additionally returns the sorted unique dictionary, while ARR-0068 describes only the per-position rank mapping. The extra dictionary is a meaningful output difference, but both contracts are placeholders; confirm whether the dictionary is required and whether ranks use identical one-based semantics before final adjudication. |
| `ARR-0069` vs `SRT-0006` | **DISTINCT ranking semantics** | Coordinate compression uses dense ranks and a sorted unique dictionary; competition ranking has gaps after ties and operates on scores. |

No additional exact duplicate was established in ARR-0061–0069 from the inspected comparators. These ARR records remain generic placeholders; do not treat them as accepted content.

### Next continuation

Continue with ARR-0070 onward and inspect the next unreviewed Arrays clusters against the relevant topic records. Preserve the pass 1–11 decisions and do not repeat the completed run-length, parity, frequency, order-statistic, or segment/rank comparisons.


## Duplicate adjudication pass 12 — updates, difference transforms, aggregates, products, and fixed windows (2026-11-25)

### ARR-0070–0080 review

| Candidate / comparator | Disposition | Evidence / rationale |
|---|---|---|
| `ARR-0070` vs `HSH-0028` | **DISTINCT** | ARR-0070 applies indexed point assignments to an array and returns the final array. HSH-0028 updates a multiset's value frequencies and supports COUNT/DISTINCT queries; its state and output contract are different. |
| `ARR-0070` vs `ARR-0071` | **DISTINCT operations** | Point assignment replaces one indexed value; ARR-0071 applies offline inclusive range increments. Their update semantics and required processing structures differ. |
| `ARR-0071` vs `ARR-0072` / `ARR-0073` | **DISTINCT transforms** | ARR-0071 applies range-add operations and reconstructs the final values; ARR-0072 reconstructs a sequence from its first value and adjacent differences; ARR-0073 computes adjacent differences from an existing sequence. The latter two are inverse transforms, while ARR-0071 is an offline range-update task. |
| `ARR-0072` vs `ARR-0073` | **INVERSE / RELATED, not duplicate** | One reconstructs values from a starting value and differences; the other computes next-minus-current differences. Their input and output are inverse representations. |
| `ARR-0074` vs `BIT-0019` | **DISTINCT output contract** | ARR-0074 returns every prefix XOR value. BIT-0019 answers requested range-XOR queries; a prefix-XOR array may support that task, but the query processing/output objective is different. |
| `ARR-0074` vs `HSH-0024` / `HSH-0046` | **DISTINCT** | HSH-0024 counts subarrays with a target XOR; HSH-0046 counts index pairs with a target XOR. ARR-0074 emits prefix aggregates rather than counting qualifying ranges or pairs. |
| `ARR-0075` vs `ARR-0076` | **DISTINCT directional aggregates** | ARR-0075 emits suffix minimums (minimum at or after each index); ARR-0076 emits prefix maximums (maximum up to and including each index). They differ in both direction and aggregate. |
| `ARR-0077` vs `ARR-0078` / `ARR-0079` | **DISTINCT** | ARR-0077 returns one product per position, excluding that position's value. ARR-0078 and ARR-0079 optimize the product of a contiguous subarray; their outputs and optimization domains differ. |
| `ARR-0078` vs `ARR-0079` | **DISTINCT opposite objectives** | Maximum contiguous-subarray product versus minimum contiguous-subarray product. |
| `ARR-0080` vs `SW-0001` | **DISTINCT objective** | ARR-0080 asks for the maximum sum among fixed-width contiguous windows; SW-0001 counts fixed-width windows whose sum equals a supplied target. |
| `ARR-0080` vs `SW-0031` | **DISTINCT domain** | ARR-0080 describes ordinary linear windows; SW-0031 explicitly uses circular windows that may wrap around the array. |

No exact duplicate was identified among ARR-0070–0080 in the inspected update, transform, bitwise, hashing, and sliding-window comparators. The ARR candidates remain generic placeholders and are not acceptance-ready.

### Review boundary

No candidate content was changed, deleted, merged, accepted, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

### Next continuation

Continue with the not-yet-adjudicated Arrays records after ARR-0080, skipping clusters already covered in earlier passes (ARR-0082–0087 and ARR-0095–0099). In particular inspect ARR-0081 and ARR-0088–0094, then ARR-0100, against the relevant Hashing, Sliding Window, Sorting, and Two Pointers candidates. Preserve all prior decisions and avoid repeating passes 1–12.


## Duplicate adjudication pass 13 — remaining Arrays candidates (2026-11-25)

### ARR-0081, ARR-0088–0094, ARR-0100

| Candidate / comparator | Disposition | Evidence / rationale |
|---|---|---|
| `ARR-0081` vs `SW-0001` | **DISTINCT objective** | ARR-0081 minimizes the sum of a fixed-width contiguous window; SW-0001 counts windows whose sum equals a supplied target. |
| `ARR-0088` vs `HSH-0039` | **DISTINCT predicate** | ARR-0088 counts subarrays with equal occurrences of two designated values. HSH-0039 counts subarrays in a restricted {0,1,2} array where all three symbol counts are equal. The number of tracked symbols and equality condition differ. |
| `ARR-0089` vs `ARR-0008` | **DISTINCT domain** | ARR-0089 maximizes a non-empty circular subarray sum, allowing wraparound; ARR-0008 is the ordinary non-circular maximum contiguous-subarray-sum problem. |
| `ARR-0090` vs `ARR-0089` | **DISTINCT opposite objectives** | Maximum versus minimum circular contiguous-subarray sum. |
| `ARR-0091` vs `ARR-0008` | **DISTINCT operation allowance** | ARR-0091 permits deleting at most one element from the chosen non-empty segment; ARR-0008 selects an ordinary contiguous segment without deletion. |
| `ARR-0092` vs `ARR-0008` | **DISTINCT selection structure** | ARR-0092 selects two non-empty non-overlapping contiguous segments and maximizes their combined sum; ARR-0008 selects one segment. |
| `ARR-0093` | **BLOCKED — objective unspecified** | The record says to optimize an objective over three non-empty parts but never states what is optimized (for example, sum balance, minimum part sum, or another function). No meaningful duplicate adjudication is possible until the objective, required output, and tie rules are specified. |
| `ARR-0094` vs `SW-0004` | **DISTINCT objective** | ARR-0094 counts every subarray in which positive entries outnumber negative entries, ignoring zeroes. SW-0004 finds the maximum length of a subarray containing at most K negative values. A count over a sign-balance predicate is not a maximum-length bound. |
| `ARR-0094` vs `HSH-0039` | **DISTINCT predicate** | ARR-0094 compares counts of positive and negative values; HSH-0039 requires equal counts of three designated non-negative symbols. |
| `ARR-0100` vs `TP-0015` | **DISTINCT / ARR contract blocked** | TP-0015 sorts a three-value domain (0,1,2) into non-decreasing order. ARR-0100 describes an alternating low/high arrangement and may have a feasibility/tie contract; it does not state the pattern precisely enough to adjudicate more narrowly. Do not infer a wiggle-sort contract from the title alone. |

### Review boundary and completion status

Pass 13 completes the review of the remaining previously unadjudicated Arrays candidates. Earlier reviewed clusters ARR-0082–0087 and ARR-0095–0099 retain their prior pass-3/pass-4 dispositions and were not re-adjudicated here. The Arrays 1–100 inventory has now been traversed across passes 1–13, with blocked items explicitly preserved rather than guessed.

No candidate content was changed, deleted, merged, accepted, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

### Next global-audit continuation

The Arrays inventory is exhausted for this 100-record batch. Continue the global audit by selecting the next unreviewed topic cluster with meaningful cross-topic overlap, using the existing question-bank directory inventory and the adjudication log to avoid repeating prior comparisons. Keep all unresolved content-owner decisions blocked.


## Duplicate adjudication pass 14 — Heap, Sorting, Binary Search, and Two Pointers (2026-11-25)

### Full-contract comparisons

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `SRT-0017` vs `HEAP-0009` | **DUPLICATE candidate** | Both sort a k-nearly-sorted array under the same displacement guarantee, return the fully sorted sequence, and use a min-heap of at most k+1 values. No material difference in input domain, objective, or output. Recommend SRT-0017 canonical because it has the more complete input/output contract, examples, and correctness explanation; retain one implementation strategy with the canonical record. |
| `BS-0025` vs `HEAP-0018` | **DUPLICATE candidate** | Both select the k-th smallest entry, counting duplicates, from a matrix whose rows and columns are non-decreasing. The heap and value-binary-search methods are alternative algorithms for the same input/output contract, not separate questions. Recommend BS-0025 canonical because its contract and complexity analysis are more fully specified; consider documenting the heap method as an alternative solution rather than a second problem. |
| `BS-0040` vs `HEAP-0034` | **DUPLICATE candidate** | Both ask for the k-th smallest absolute difference among all index pairs i<j, counting equal pair distances separately. The records even describe the same sort + binary-search + two-pointer counting method. Recommend BS-0040 canonical; HEAP-0034's heap-topic placement does not create a different problem. |
| `HEAP-0010` vs `HEAP-0030` | **GENERALIZATION / specialization overlap** | HEAP-0010 merges two shortest ropes at each step; HEAP-0030 merges exactly d files at a time and explicitly includes d=2. The latter generalizes the binary-arity case, with extra d-ary padding rules. Content owners should decide whether to retain the binary classic as a foundational specialization or retain only the generalized d-ary problem with a d=2 example. |
| `HEAP-0019` vs `TP-0023` | **RELATED / likely generalization overlap** | Both minimize the value range covering one selected value from each sorted source. HEAP-0019 handles k sorted lists and outputs range endpoints, tie-breaking by smaller left endpoint. TP-0023 is fixed to three arrays and outputs the selected triple, tie-breaking lexicographically. The objective is closely related and one is a k-source generalization, but output and tie contracts are not identical; owner review is required before classifying as duplicate. |
| `HEAP-0028` vs `HEAP-0035` | **RELATED pattern, distinct record contract** | Both perform k-way merging of sorted sources with one current item per source in a min-heap. HEAP-0028 merges sorted value runs; HEAP-0035 merges timestamp/payload events and defines deterministic source/position tie-breaking. This is a shared algorithmic pattern with different record domains and ordering semantics, not an exact duplicate. |

### Review boundary

Other heap/sorting comparisons previously adjudicated (HEAP-0008/ARR-0051, HEAP-0012/ARR-0054, HEAP-0015/SW-0006, HEAP-0023/ARR-0055, SRT-0012/ARR-0055, SRT-0015/ARR-0099, SRT-0016/ARR-0052) were not repeated. No candidate content was changed, deleted, merged, accepted, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

### Next continuation

Continue the global audit with remaining Sorting/Heap/Binary Search clusters not covered above. Keep algorithm-only alternatives under one canonical problem where input/output semantics match; preserve generalizations and topic-specific specializations as blocked owner decisions when their educational value is not yet settled.


## Duplicate adjudication pass 15 — Binary Search internal generalizations and array overlaps (2026-11-25)

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `BS-0001` vs `BS-0016` | **DUPLICATE candidate** | Both accept a fully supplied, strictly increasing integer array and target, and return the same zero-based index or -1. BS-0016 differs only by requiring exponential probing followed by binary search. Because the entire array and its length are already supplied, its stated “unknown interface” motivation is not reflected in the input contract. Recommend BS-0001 canonical and retain exponential search as an alternative method or a future genuinely unknown-bound API task. |
| `BS-0007` / `BS-0008` vs `BS-0030` | **GENERALIZATION overlap** | BS-0030 defines floor p-th root for arbitrary positive p; p=2 and p=3 specialize to the square-root and cube-root records. The generalized contract can cover both, but the simpler records may have foundational teaching value. Content owners should decide whether to retain them as staged specializations or consolidate. |
| `BS-0023` vs `BS-0024` | **GENERALIZATION / specialization overlap** | For an odd total number of entries, the matrix median is exactly rank k=(rows*cols+1)/2 in the same row-wise sorted matrix. BS-0023 accepts any valid k; BS-0024 fixes k to the median rank. The latter is a specialization of the former, not a different selection domain. |
| `BS-0026` vs `BS-0027` | **GENERALIZATION / specialization overlap** | The median of two sorted arrays is obtained from the middle rank (odd total) or the two middle ranks (even total) of the same combined multiset. BS-0026 selects one arbitrary k-th element; BS-0027 fixes the rank(s) to compute the median and averages the two middle values for even length. Closely related, with a meaningful median-specific output contract. |
| `BS-0039` vs `BS-0043` | **GENERALIZATION / specialization overlap** | A multiplication table is the Cartesian product of the sorted positive arrays [1..m] and [1..n]. BS-0043 selects the k-th product from arbitrary positive sorted arrays; BS-0039 is the consecutive-integer special case. |
| `BS-0048` vs `BS-0011` | **GENERALIZATION / specialization overlap** | Both return the minimum of a rotated non-decreasing array. BS-0011 requires distinct values and supports logarithmic search; BS-0048 permits duplicates and explicitly acknowledges O(n) worst case. The duplicate-capable record subsumes the distinct-value domain, but the simpler distinct case may be useful as a staged lesson. |
| `BS-0050` vs `ARR-0031` | **BLOCKED / likely overlap** | Both are titled as finding a repeated value under restricted integer-array guarantees. BS-0050 fully specifies n+1 values in [1,n], exactly one distinct repeated value, no mutation, and O(1) auxiliary space. ARR-0031 has no finalized range/multiplicity contract, I/O, examples, or algorithm. Do not confirm equivalence until ARR-0031 is specified; if it adopts the same guarantee and output, recommend BS-0050 canonical. |
| `BS-0018` vs `ARR-0034` | **RELATED, not duplicate** | ARR-0034 asks for the smallest missing positive in an unsorted array. BS-0018 asks for the k-th missing positive in a strictly increasing array. The sorted input and arbitrary k make BS-0018 a different selection contract; k=1 is a related special case. |
| `BS-0028` vs `ARR-0064` / `ARR-0065` | **RELATED / endpoint-contract difference** | BS-0028 returns any local-minimum index and treats array endpoints as valid by using positive infinity for missing neighbours. ARR-0064 counts only interior strict valleys; ARR-0065's endpoint policy remains unspecified and returns all extrema positions. Do not mark duplicates without matching endpoint, output, and tie contracts. |
| `BS-0029` vs `ARR-0001` / `ARR-0065` | **RELATED / endpoint and output difference** | BS-0029 returns any local-maximum index in an arbitrary array and permits endpoints. ARR-0001 counts strict interior peaks; ARR-0065 proposes all local maxima/minima positions. Their selection/count/list outputs and endpoint policies differ. |
| `BS-0041` vs `BS-0040` | **DISTINCT optimization** | BS-0041 forms p disjoint pairs and minimizes the largest chosen pair difference; BS-0040 selects the k-th smallest distance over all index pairs. Disjointness and minimax objective differ from rank selection. |
| `BS-0046` vs `SRT-0025` | **DISTINCT operation** | SRT-0025 measures the existing maximum adjacent gap after sorting. BS-0046 minimizes the maximum gap by inserting at most K new integer points. |
| `BS-0047` vs `SRT-0030` | **DISTINCT objective** | BS-0047 minimizes the maximum absolute difference in an injective assignment from A into B. SRT-0030 minimizes the sum of absolute differences in a full equal-size pairing. Minimax versus sum objective and different cardinality constraints. |
| `BS-0038` vs `BS-0033` | **RELATED, distinct production model** | Both find a minimum time to reach a target quantity with parallel workers/machines, but BS-0033 machines produce periodically at fixed intervals while BS-0038 workers complete sequential items with increasing per-item time (rank, 2*rank, 3*rank, ...). Their production functions differ. |
| `BS-0049` vs `BS-0044` | **DISTINCT statistic** | BS-0049 maximizes the minimum array value under increments; BS-0044 maximizes the median under increments. These optimize different order statistics. |

### Review boundary

No candidate records were changed, deleted, merged, accepted, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed. Previously adjudicated BS-0025/HEAP-0018 and BS-0040/HEAP-0034 were not repeated.

### Next continuation

Continue with Two Pointers cross-topic overlaps not yet recorded, especially stable zero movement and sorted/unsorted multiset intersections. Preserve prior decisions and avoid re-reviewing the completed Arrays and Heap/Sorting clusters.


## Duplicate adjudication pass 16 — Two Pointers cross-topic overlap (2026-11-25)

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `ARR-0019` vs `TP-0002` | **DUPLICATE candidate** | Both move every zero to the end while preserving the relative order of all non-zero values. TP-0002 explicitly requires in-place rearrangement and O(1) auxiliary space; ARR-0019's statement describes the same stable output but remains a placeholder. Recommend TP-0002 canonical, subject to human approval. |
| `ARR-0041` vs `HSH-0026` | **DUPLICATE candidate / ARR blocked** | Both describe multiset intersection of two integer arrays with multiplicity equal to the minimum frequency. HSH-0026 fully specifies ascending output; ARR-0041 is an unfinished placeholder. Recommend HSH-0026 canonical if ARR-0041 does not add a distinct contract. |
| `TP-0007` vs `HSH-0026` | **SPECIALIZATION / duplicate candidate** | Both compute the same two-array multiset intersection and output sorted common values with minimum multiplicities. TP-0007 requires both arrays already sorted and uses a linear two-pointer scan; HSH-0026 accepts arbitrary arrays and sorts the result. Sorted input is a restricted domain of HSH-0026; the two-pointer approach can be retained as an alternative solution or a deliberate topic-specific specialization, but algorithm choice alone does not establish a different problem. |
| `TP-0030` vs `TP-0007` / `HSH-0026` | **DISTINCT extension** | TP-0030 computes multiset intersection across three sorted arrays, taking the minimum of three frequencies. The number of input collections and multiplicity condition differ from the two-array tasks. |
| `TP-0024` vs `ARR-0045` / `SRT-0007` | **DISTINCT domain** | TP-0024 chooses one value from each of two sorted arrays to minimize cross-array absolute difference. ARR-0045/SRT-0007 choose two values from a single array. |
| `TP-0029` vs `HSH-0022` | **DISTINCT input/output contract** | TP-0029 returns YES/NO for existence of a target-sum pair in a sorted rotated array. HSH-0022 counts all target-sum index pairs in an arbitrary array. Existence versus count and rotated-sorted versus unrestricted input differ. |
| `TP-0018` vs `HSH-0020` | **DISTINCT predicate** | TP-0018 counts pairs with absolute difference at most K in a sorted array; HSH-0020 counts pairs with absolute difference exactly K in an arbitrary array. Inequality versus equality changes the set being counted. |

### Review boundary

Earlier Two Pointers comparisons (TP-0016/ARR-0021, TP-0019/ARR-0045, TP-0023/HEAP-0019) were not repeated. No candidate records were changed, deleted, merged, accepted, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

### Next continuation

Continue the remaining Two Pointers clusters and compare them with Sliding Window, Hashing, and Sorting records where the objective/output contracts are genuinely close. Preserve all earlier decisions.


## Duplicate adjudication pass 17 — Two Pointers and Strings / Arrays overlap (2026-11-25)

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `ARR-0062` vs `TP-0033` | **DUPLICATE candidate** | Both find the length of the longest contiguous strict mountain: a segment of at least three values that strictly increases to one peak and then strictly decreases. TP-0033 states the minimum length and no-result output explicitly and supplies concrete examples; ARR-0062's generic wording describes the same predicate but leaves its contract unfinished. Recommend TP-0033 canonical. |
| `TP-0031` vs `STR-0042` | **DUPLICATE candidate / Strings blocked** | Both reverse word order while preserving each word's characters. TP-0031 specifies exactly one space between words and no leading/trailing spaces, with concrete I/O and examples. STR-0042 describes the same transformation but has no finalized whitespace/character contract or concrete examples. Recommend TP-0031 canonical if STR-0042 does not introduce a materially different whitespace policy. |
| `TP-0032` vs `STR-0043` | **DUPLICATE candidate / Strings blocked** | Both reverse the characters inside every word while retaining word order. TP-0032 specifies a single-space sentence contract and concrete examples; STR-0043 describes the same operation but leaves separator and character semantics unfinished. Recommend TP-0032 canonical unless STR-0043 is intentionally designed with a distinct separator/Unicode contract. |
| `TP-0040` vs `BS-0047` | **GENERALIZATION / specialization overlap** | Both minimize the maximum absolute difference in a one-to-one matching. TP-0040 requires equal-length arrays and pairs every element; BS-0047 allows |A|<=|B| and matches every A element to a distinct B element, so it generalizes the equal-size case. The equal-length specialization may be useful as a two-pointer lesson, but the objective is shared. |
| `TP-0034` vs `ARR-0047` | **DISTINCT objective** | TP-0034 maximizes the index gap j-i subject to A[i]<=A[j]. ARR-0047 maximizes the value difference A[j]-A[i] with i<j. Maximizing positional distance and maximizing numeric gain are different objectives. |

### Review boundary

Previously logged TP-0002/ARR-0019, TP-0007/HSH-0026, TP-0016/ARR-0021, TP-0023/HEAP-0019, TP-0024/ARR-0045, TP-0029/HSH-0022, and TP-0018/HSH-0020 were not repeated. No candidate records were changed, deleted, merged, accepted, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

### Next continuation

Continue any remaining Two Pointers overlaps against the Strings, Sliding Window, Hashing, and Sorting inventories, then proceed to another topic cluster. Preserve all earlier dispositions.


## Duplicate adjudication pass 18 — Sliding Window and Strings / Hashing overlap (2026-11-25)

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `SW-0011` vs `STR-0022` | **DUPLICATE candidate** | Both maximize the length of a contiguous string segment that can be made uniform using at most K replacements. SW-0011 uses uppercase English letters; STR-0022 uses lowercase English letters. The character-case restriction does not change the core task. Recommend retaining one canonical record and using a single explicit character model. |
| `SW-0016` vs `STR-0019` | **DUPLICATE candidate** | Both return the shortest substring containing every pattern character with required multiplicity, choosing the leftmost among equal-length windows and returning -1 if impossible. The source/pattern names and topic placement differ, but the contracts are semantically the same. Recommend STR-0019 canonical due its complete pattern-focused statement and concrete examples; SW-0016 can be an alternate topic placement/solution if approved. |
| `SW-0017` vs `STR-0012` | **RELATED output variant** | Both identify all fixed-length windows that are anagrams of a pattern. SW-0017 returns every matching start index; STR-0012 returns only the count. The count is derivable from the index list, but the output contract differs. Decide whether to keep both as index-reporting versus counting variants. |
| `SW-0018` vs `STR-0012` | **RELATED boolean specialization** | SW-0018 asks only whether at least one anagram window exists; STR-0012 counts all matching windows. YES/NO is derivable from whether the count is positive, so this is a narrower output variant rather than a distinct matching predicate. |
| `SW-0025` vs `HSH-0016` | **SPECIALIZATION / likely duplicate overlap** | Both count non-empty contiguous subarrays with a specified exact sum. SW-0025 restricts values to {0,1} and non-negative target; HSH-0016 supports arbitrary signed values. The binary case is a strict input-domain specialization and enables a sliding-window method, while the general task uses prefix-sum frequency counting. Owner decision: retain as a technique-specific specialization or consolidate as one problem with multiple solution approaches. |
| `SW-0023` vs `SW-0040` | **GENERALIZATION / specialization overlap** | Both minimize arbitrary swaps to group a predicate-defined set into one contiguous block. SW-0023 groups values <=K; SW-0040 groups values in [L,R]. For a given array, the <=K predicate is the [min(array),K] special case of the range predicate. Recommend SW-0040 as the more general contract if a single record is preferred; preserve SW-0023 only if the simpler threshold exercise is intentionally staged. |
| `SW-0032` vs `SW-0040` | **SPECIALIZATION overlap** | Grouping all ones in a binary array is the [1,1] value-range special case of grouping all values in an inclusive range. SW-0040 generalizes the predicate; SW-0032 may be retained as a simpler binary-array lesson. |
| `SW-0034` vs `SW-0035` | **GENERALIZATION / specialization overlap** | SW-0034 counts non-negative-array subarrays with sum <=K. SW-0035 counts sums in [L,R]. For non-negative values and L=0, SW-0035 reduces to SW-0034; more generally the range count can be expressed as F(R)-F(L-1). Recommend SW-0035 as the generalized contract if consolidation is desired. |
| `SW-0021` vs `SW-0039` | **DISTINCT complementary predicates** | One counts positive-product subarrays with product <K; the other counts those with product >=K. These complementary partitions have different output predicates and threshold boundary semantics; do not call them duplicates. |
| `SW-0020` vs `SW-0038` | **DISTINCT window domain** | SW-0020 counts all non-empty subarrays with exactly K odd values; SW-0038 counts only windows of one fixed width. |
| `SW-0019` vs `STR-0021` | **RELATED domain specialization** | Both maximize a contiguous sequence with at most two/K distinct symbols. SW-0019 uses integer-array values and fixes K=2; STR-0021 uses lowercase characters and takes K as input. Related sliding-window pattern, but array/string domains and parameter/output contexts differ. |

### Review boundary

Previously adjudicated SW-0005/0006/0007 and ARR-0095/0096/0097, SW-0015/ARR-0060, SW-0020/ARR-related odd-count records, and SW-0031/ARR-0080 were not repeated. No candidate records were changed, deleted, merged, accepted, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

### Next continuation

Continue the remaining Sliding Window candidates against Arrays, Strings, Hashing, and Two Pointers, prioritizing SW-0024, SW-0026–0030, and SW-0036–0037 where no exact comparison has yet been logged. Preserve prior decisions.


## Duplicate adjudication pass 19 — remaining Sliding Window clusters (2026-11-25)

| Candidate / comparator | Disposition | Evidence / rationale |
|---|---|---|
| `SW-0024` | **No direct duplicate found in inspected TP/Arrays candidates** | Maximum score by taking a fixed number of values from either end is a prefix/suffix selection problem. The reviewed two-pointer pair, interval, and contiguous-window objectives do not select from opposite array ends under the same contract. |
| `SW-0026` vs `SW-0034` | **DISTINCT output objective** | SW-0026 finds the maximum length of one positive-array window whose sum is <=K. SW-0034 counts every non-empty subarray of a non-negative array whose sum is <=K. Same monotone-window predicate family, but optimization of one longest window versus counting all qualifying windows. |
| `SW-0027` vs `HSH-0017` / `ARR-0084` | **SPECIALIZATION / likely duplicate overlap** | All seek the maximum length of a contiguous subarray with exact sum K. SW-0027 restricts values to strictly positive integers; HSH-0017 and ARR-0084 describe signed/general arrays. The positive-only record is a narrower domain and admits a sliding-window solution, while the general case needs prefix-sum indexing. Recommend one generalized canonical problem with positive-only as a technique-specific variant if the curriculum needs both methods. |
| `SW-0028` vs `SW-0013` / `SW-0014` | **DISTINCT objective** | SW-0028 returns the minimum length of one window containing at least K distinct values. SW-0013 and SW-0014 count all subarrays with at most/exactly K distinct values. The distinct-count predicate is related, but shortest-window optimization is not the same output task. |
| `SW-0029` vs `SW-0030` | **DISTINCT constraints** | SW-0029 limits occurrences of one designated letter in a string; SW-0030 limits the frequency of every distinct integer value in an array window. The symbol domain and universal-versus-single-target constraint differ. |
| `SW-0036` vs `STR-0010` | **DISTINCT objective** | SW-0036 maximizes the number of vowels in any fixed-length substring. STR-0010 finds the shortest substring containing all five vowels. Fixed-width maximization and all-vowel coverage are different predicates. |
| `SW-0037` | **No exact comparator identified** | It finds the shortest array window containing at least K occurrences of one target value. The inspected fixed-window, distinct-count, and global-frequency tasks have different output or scope; no same-contract duplicate was established. |

### Additional evidence note

HSH-0017's first example input is `8 5 / 1 -1 5 -2 3 0 -3 2`. Its explanation says the first six elements sum to 6, which is arithmetically true but does not explain the target-5 result. The final six elements `[5,-2,3,0,-3,2]` sum to 5 and have length six. This is a documentation/example-explanation inconsistency only; no test was executed and no record was edited. Keep it in the content QA queue for a separate approved correction.

### Review boundary

Earlier SW comparisons recorded in passes 3, 4, and 18 were not repeated. No candidate records were changed, deleted, merged, accepted, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

### Next continuation

The listed unreviewed Sliding Window candidates have now been inspected. Continue with remaining Hashing cross-topic clusters, especially pair/subarray frequency problems versus Two Pointers and Binary Search, while preserving earlier adjudications.


## Duplicate adjudication pass 20 — Hashing cross-topic clusters (2026-11-25)

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `HSH-0005` vs `ARR-0044` | **DUPLICATE candidate** | Both decide whether two integer arrays have identical value multiplicities, ignoring order. HSH-0005 has a complete frequency-equality contract; ARR-0044 is a generic placeholder. Recommend HSH-0005 canonical. |
| `HSH-0006` vs `ARR-0040` | **RELATED output variant** | Both concern distinct values common to two arrays. HSH-0006 returns only the number of common distinct values; ARR-0040 proposes returning the values themselves. Count is derivable from the set/list, but output contracts differ. |
| `HSH-0008` vs `ARR-0038` | **BLOCKED / likely duplicate** | Both select a most-frequent value with deterministic tie-breaking. HSH-0008 specifies smallest numeric value on ties and NONE for empty input; ARR-0038 has no finalized tie or empty-array contract. If ARR adopts the same rule, recommend HSH-0008 canonical. |
| `HSH-0012` vs `ARR-0035` | **DUPLICATE candidate** | Both return a value occurring strictly more than floor(n/2), or NONE. HSH-0012 has a complete majority definition and output; ARR-0035 is a placeholder. Recommend HSH-0012 canonical. |
| `HSH-0019` vs `HSH-0017` | **SPECIALIZATION overlap** | HSH-0019 is the target-sum longest-subarray problem with K fixed to zero; HSH-0017 accepts arbitrary K. The zero-sum record may be retained as a foundational special case, but the objective is the same generalized family. |
| `HSH-0030` vs `ARR-0033` | **DUPLICATE candidate** | Both find the smallest missing non-negative integer in an unsorted array. HSH-0030 has a complete contract; ARR-0033 is a placeholder. Recommend HSH-0030 canonical. |
| `HSH-0032` vs `STR-0011` | **CROSS-DOMAIN generalization overlap** | Both test whether two equal-length sequences admit a consistent one-to-one mapping preserving every position. HSH-0032 uses arbitrary integer sequences; STR-0011 uses lowercase strings. The string task is a character-domain specialization of the same isomorphism predicate; owner decision on whether both are needed for topic-specific instruction. |
| `HSH-0043` vs `HSH-0007` | **GENERALIZATION / specialization overlap** | HSH-0043 returns the value whose running frequency first reaches K; HSH-0007 fixes the threshold at the second occurrence (K=2). HSH-0043 generalizes the running-count event. However, HSH-0043's first public example is invalid (input contains no 3, yet output says 3); keep a separate content-QA item. |
| `HSH-0044` vs `ARR-0003` | **DISTINCT predicate** | HSH-0044 seeks a split where prefix and suffix have equal numbers of distinct values. ARR-0003 seeks a split where prefix and suffix sums are equal. |
| `HSH-0046` vs `BIT-0018` | **BLOCKED / likely duplicate** | Both are named as counting index pairs with target XOR. HSH-0046 specifies non-negative values, target K, and counts i<j. BIT-0018 is still an unfinished bit-manipulation placeholder with no finalized width, signedness, input domain, or output contract. If it adopts the same pair-count predicate and compatible integer domain, recommend HSH-0046 canonical or keep BIT-0018 as an alternative bitwise solution. |
| `HSH-0048` vs `HSH-0050` | **RELATED output variant** | Both select distinct values whose total frequency equals K. HSH-0048 returns only the number of qualifying values; HSH-0050 lists them in ascending order. One output is derivable from the other, but the list task provides additional witness data. |
| `HSH-0049` vs `ARR-0042` | **RELATED output variant** | Both concern the distinct union of two arrays. HSH-0049 returns the number of distinct union values; ARR-0042 proposes returning the values. Count versus collection output differs. |
| `HSH-0035` vs `TP-0009` | **DISTINCT counting semantics** | HSH-0035 counts all index triples i<j<k with sum zero, including different index triples that share the same values. TP-0009 returns unique value triplets once, lexicographically ordered. |
| `HSH-0037` vs `TP-0017` | **DISTINCT sum predicate** | HSH-0037 counts pair sums in a closed interval [L,R]; TP-0017 counts pair sums strictly below a target. The range endpoints and strict threshold predicate differ. |

### Additional content-QA observations (not duplicate decisions)

- HSH-0031's first example explanation says both 1 and 2 exceed floor(8/3), but the input has two occurrences of 1 and four of 2; only 2 qualifies, consistent with the printed output.
- HSH-0043's first example uses K=3 and values `4 2 4 2 4 2 9`, but prints `3` even though 3 does not occur; the explanation is unrelated to the input. This example needs owner review.
- HSH-0017's first example explanation mismatch was recorded in pass 19.

These are manual source-level observations only. No tests or validators were run and no problem record was edited.

### Review boundary

Earlier HSH comparisons from passes 3, 7, 9, 16, 18, and 19 were not repeated. No candidate records were changed, deleted, merged, accepted, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

### Next continuation

Continue the remaining Hashing clusters against Arrays, Two Pointers, Strings, and Bit Manipulation, especially distinctness/union/intersection, pair counting, and frequency-threshold variants. Preserve all prior adjudications.


## Duplicate adjudication pass 21 — remaining Hashing distinctness, frequency, and pair-count clusters (2026-11-25)

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `HSH-0001` vs `HSH-0049` | **RELATED single-array specialization / two-array generalization** | HSH-0001 counts distinct values in one array. HSH-0049 counts distinct values in the union of two arrays, counting shared values once. A one-array union is a special case, but the second independent input and union semantics make HSH-0049 a broader contract rather than an exact duplicate. |
| `HSH-0002` vs `BS-0050` / `ARR-0031` | **RELATED boolean vs witness output; ARR comparison blocked** | HSH-0002 reports whether any duplicate exists for unrestricted signed integer values and arbitrary multiplicities. BS-0050 returns the repeated value under the much narrower n+1 values-in-[1,n], exactly-one-distinct-duplicate promise. A returned BS-0050 witness implies YES, but its constraints do not cover the general HSH task. ARR-0031 remains an unfinished placeholder, so no final duplicate decision is possible there. |
| `HSH-0003` vs `HSH-0027` / `STR-0046` | **RELATED count vs selected witness; cross-domain distinction** | HSH-0003 counts all distinct integer values with total frequency exactly one. HSH-0027 returns only the first such integer in input order (or NONE). STR-0046 returns the last non-repeating character, with a different domain and selection rule. The count can be derived from a complete singleton list, but neither witness output is the same task. |
| `HSH-0004` vs `HSH-0028` | **DISTINCT static vs dynamic contract** | HSH-0004 answers independent frequency queries against one immutable original array; repeated query keys do not change state. HSH-0028 processes ADD/REMOVE/COUNT/DISTINCT operations against a mutable multiset. Static lookups and stateful updates/query processing are different problem contracts. |
| `HSH-0009` vs `HSH-0029` | **DISTINCT index-combination cardinality** | HSH-0009 counts equal-value index pairs; HSH-0029 counts equal-value index triplets. Both use positional combinations, but choose 2 versus choose 3 positions, so the output counts and frequency combinatorics differ. |
| `HSH-0010` vs `HSH-0041` / `HSH-0048` / `HSH-0038` | **DISTINCT frequency predicates** | HSH-0010 counts values with frequency at least K; HSH-0041 counts frequencies divisible by K; HSH-0048 counts values with frequency exactly K; HSH-0038 counts values with prime frequency. These predicates are not interchangeable (e.g. a frequency can exceed K without being divisible by K, or be composite rather than prime). |
| `HSH-0010` vs `ARR-0037` / `HSH-0031` | **DISTINCT threshold definition** | ARR-0037/HSH-0031 concern frequencies strictly greater than floor(n/K), a fractional threshold tied to array length. HSH-0010 uses an absolute inclusive threshold frequency >=K. Parameter K has a different meaning and boundary. |
| `HSH-0013` vs `HSH-0045` | **RELATED derived boolean/count outputs** | HSH-0013 asks whether all distinct values have pairwise different frequencies. HSH-0045 counts unordered pairs of distinct values sharing a frequency. The boolean is YES exactly when HSH-0045's count is zero, so the predicates are equivalent under the same frequency model, but the count task returns the full collision count. Consider retaining both only if the boolean validation exercise is intentionally foundational. |
| `HSH-0014` vs `HSH-0013` | **DISTINCT frequency properties** | HSH-0014 requires every value's frequency to be even. HSH-0013 requires frequencies of different values to be pairwise distinct. Even frequencies can repeat, and distinct frequencies can be odd; neither condition implies the other. |
| `HSH-0015` | **No exact duplicate identified in inspected Arrays / Hashing / TP inventory** | HSH-0015 measures the longest consecutive run in the set of values present, independent of their input positions and ignoring duplicates. The inspected array segment/run problems measure adjacency in the original sequence or other segment predicates; no same-contract duplicate was established. |
| `HSH-0021` vs `SW-0013` / `SW-0014` | **DISTINCT fixed-window report vs all-subarray count** | HSH-0021 emits the number of distinct values separately for every contiguous window of exactly K elements. SW-0013/SW-0014 count all subarrays satisfying at-most/exactly-K distinct-value predicates. Fixed-width per-window reporting and variable-width aggregate counting are different outputs and domains. |
| `HSH-0024` vs `BIT-0027` / `ARR-0074` | **DISTINCT XOR predicates / BIT contract blocked** | HSH-0024 counts non-empty contiguous subarrays with XOR exactly K. BIT-0027 is only a placeholder for counting subarrays with XOR below a bound, which is a strict inequality predicate and still lacks a fixed-width/domain contract. ARR-0074 emits prefix XOR values rather than counting matching subarrays. Do not merge these based on the shared XOR technique. |
| `HSH-0025` vs `ARR-0087` | **RELATED prefix-balance reduction, distinct input predicate** | HSH-0025 finds the longest range where sums of two aligned binary arrays are equal; equivalently, the range sum of A[i]-B[i] is zero, with differences in {-1,0,1}. ARR-0087 finds a range in one binary array with equal counts of zeroes and ones, equivalent to a zero-sum range after a binary-to-sign mapping. Both use prefix-balance ideas, but the source data and per-position balance contribution differ. |
| `HSH-0027` vs `HSH-0003` | **RELATED first-witness vs aggregate** | HSH-0027's first singleton in input order is one selected member of the set counted by HSH-0003. Knowing the count alone does not identify that first member; preserve as distinct output tasks unless the curriculum intentionally combines aggregation and selection. |
| `HSH-0033` vs `HSH-0047` | **DISTINCT remainder relation** | HSH-0033 counts pairs whose normalized remainders are equal (equivalently, whose difference is divisible by K). HSH-0047 counts pairs whose normalized remainders sum to zero modulo K. Equal-remainder pairs and complementary-remainder pairs are different relations, with overlap only for special remainder classes. |
| `HSH-0034` vs `BS-0043` | **DISTINCT exact-product count vs order statistic** | HSH-0034 counts all index pairs whose product equals one target K, including zero and signed values. BS-0043 selects the k-th smallest product across two strictly positive sorted arrays, counting index pairs. Exact-target counting and rank selection have different objectives and input constraints. |
| `HSH-0036` vs `TP-0020` | **DISTINCT input composition and output semantics** | HSH-0036 counts index quadruples formed by selecting one element from each of four arrays whose total is zero. TP-0020 lists unique value quadruplets selected from four positions in one array for a target sum. Four independent sources vs one source, index-count vs deduplicated value-list output, and fixed zero vs parameterized target all differ. |
| `HSH-0038` vs `HSH-0041` / `HSH-0010` | **DISTINCT frequency classification** | Prime frequency, frequency divisible by K, and frequency at least K are three different classifications. For example, frequency 4 is composite, divisible by 2, and at least 2; frequency 5 is prime but not divisible by 2. |
| `HSH-0040` vs `HSH-0007` | **DISTINCT repeated-value selection rule** | HSH-0007 selects the value whose second occurrence is encountered earliest during a left-to-right scan. HSH-0040 minimizes the index gap between consecutive occurrences anywhere in the array, then breaks ties by numeric value. A value repeated tightly later can win HSH-0040 even when another value repeats earlier. |
| `HSH-0042` vs `TP-0005` / `TP-0017` | **DISTINCT pair-sum predicate** | HSH-0042 counts pairs whose sum is any positive power of two. TP-0005 counts cross-array pairs equal to one fixed target; TP-0017 counts sorted-array pairs strictly below one threshold. A set of power-of-two targets is not the same as equality to one target or a below-threshold range. |
| `HSH-0045` vs `HSH-0013` | **See derived boolean/count relationship above** | This pair is recorded once: HSH-0045 provides the collision count from which HSH-0013's all-distinct-frequency boolean is derived. |
| `HSH-0047` vs `TP-0017` | **DISTINCT modular vs ordered-threshold predicate** | HSH-0047 counts pairs whose sum is divisible by K. TP-0017 counts pairs whose sum is strictly less than K in a sorted array. Divisibility is a modular equality condition, not a magnitude threshold. |
| `HSH-0049` vs `ARR-0042` / `HSH-0001` | **RELATED union count/list and one-array specialization** | Pass 20 already recorded HSH-0049/ARR-0042 as count-versus-list output. HSH-0049 counts distinct values across two arrays; HSH-0001 counts distinct values in one array, a single-source specialization. No new exact duplicate decision is added here. |

### Additional manual content-QA note

- HSH-0013's first example explanation contains an editorial self-correction (“wait” followed by the corrected reasoning). Its input and output agree, but the explanation should be polished in a separate approved content-edit pass. This is not a duplicate decision and no edit was made.
- HSH-0047's first explanation includes a confusing sentence about values divisible by three even though only one input value is divisible by three; the stated output of four is consistent with the two remainder-1 and two remainder-2 values. Flag the explanation for editorial clarification, not an automatic output change.

### Review boundary

Pass 21 covered the previously unreviewed Hashing distinctness, static/dynamic frequency, equal-value combination, modular pair, XOR-subarray, and multi-array sum clusters. Passes 3, 7, 9, 16, 18, 19, and 20 were consulted but their completed comparisons were not repeated. No candidate records were changed, deleted, merged, accepted, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

### Next continuation

Continue with the remaining unreviewed Hashing candidates (if any) and cross-topic frequency/pair-count variants, then move to another unreviewed topic cluster. Preserve all prior dispositions and keep BIT placeholders blocked until their bit-width/domain contracts are authored.


## Duplicate adjudication pass 22 — Hashing closeout: frequency rows and exact-sum pair counts (2026-11-25)

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `HSH-0011` vs `STR-0049` | **DISTINCT domain/output ordering; STR contract unfinished** | HSH-0011 emits every observed integer key and its frequency, ordered by ascending numeric key, with a complete input/output contract and examples. STR-0049 sorts characters by descending frequency, but its character model, tie-breaking, parsing, output, examples, and editorial remain placeholders. Even after completion, character-frequency ordering is a different domain and ordering objective; no duplicate is established. |
| `HSH-0011` vs `ARR-0014` | **BLOCKED / possible overlap retained from earlier pass** | HSH-0011 emits only observed keys. ARR-0014 is described as a bounded-domain frequency table and may require rows for zero-frequency domain values. ARR-0014 remains a generic placeholder, so whether absent domain values are emitted cannot be decided. Do not merge until ARR-0014's domain bounds and output rows are finalized. |
| `HSH-0022` vs `TP-0005` | **DISTINCT source composition** | HSH-0022 counts index pairs from one arbitrary array whose values sum to K. TP-0005 counts cross-array pairs, selecting one position from each of two sorted arrays. A single-array pair must satisfy i<j; a cross-array pair has one index from each source and can use all cross combinations. |
| `HSH-0022` vs `TP-0017` | **DISTINCT sum predicate** | HSH-0022 counts pairs whose sum equals one target K. TP-0017 counts pairs whose sum is strictly less than K, with sorted input. Exact equality and a strict threshold are different predicates. |
| `HSH-0022` vs `TP-0021` | **DISTINCT combination cardinality** | HSH-0022 counts two-index combinations with an exact target sum. TP-0021 counts three-index combinations with an exact target sum. The number of selected positions and output count differ. |
| `HSH-0022` vs `TP-0029` | **DISTINCT existence vs count** | As recorded in the earlier TP pass, TP-0029 returns YES/NO for existence of a target-sum pair in a rotated non-decreasing array with duplicates; HSH-0022 counts all qualifying index pairs in an arbitrary array. |
| `HSH-0016` / `HSH-0018` / `HSH-0023` | **Previously adjudicated duplicate candidates retained; no re-adjudication** | Earlier records already identify HSH-0016 as the complete canonical candidate against ARR-0082 (and a binary-domain specialization overlap with SW-0025), HSH-0018 as the complete candidate against ARR-0086, and HSH-0023 as the complete candidate against ARR-0087. This pass does not repeat those decisions. Human content-owner approval remains required before consolidation. |
| `HSH-0026`, `HSH-0035`, `HSH-0037`, `HSH-0039`, `HSH-0043`, `HSH-0044`, `HSH-0046`, `HSH-0048`, `HSH-0050` | **Previously adjudicated; no re-adjudication** | Prior passes already recorded the multiset-intersection specialization (HSH-0026), index-triplet vs unique-value-triplet distinction (HSH-0035), closed-range vs strict-below pair predicate (HSH-0037), three-symbol balance distinction (HSH-0039), running-frequency generalization and invalid example (HSH-0043), equal-distinct-count vs equal-sum split (HSH-0044), blocked BIT-0018 comparison (HSH-0046), and count-vs-list output variant (HSH-0048/HSH-0050). No decisions changed. |

### Hashing inventory closeout

All 50 Hashing records (HSH-0001 through HSH-0050) have now been inspected in the global duplicate audit, with prior decisions preserved rather than replayed. Remaining unresolved comparisons are explicitly contract-blocked: ARR-0014 vs HSH-0011 (bounded-domain zero-frequency behavior), ARR-0031 vs HSH-0002 (unfinished duplicate-value contract), and BIT-0018 vs HSH-0046 (unfinished bit-width/signedness/domain contract). Related output variants and technique-specific specializations remain owner decisions, not automatic merges.

### Review boundary

This pass inspected the complete HSH-0011 and HSH-0022 contracts and the relevant Strings and Two Pointers comparators. No candidate records were changed, deleted, merged, accepted, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

### Next continuation

Move to the next unreviewed DSA topic cluster using the audit progress ledger. Preserve all Hashing dispositions and do not revisit these records unless a blocked placeholder receives a finalized contract or an owner changes a decision.


## Duplicate adjudication pass 23 — Recursion and Backtracking topic review (2026-11-25)

### Scope

Reviewed all 60 records CDA-RB-0001 through CDA-RB-0060 across the six Recursion and Backtracking packs. Compared their stated objectives and available I/O contracts against the previously reviewed Arrays, Strings, Hashing, Sliding Window, Two Pointers, Binary Search, Sorting, Heap, and Math candidates, and against the relevant Dynamic Programming candidates. Existing pass decisions were preserved; no earlier pair was replayed as a new decision.

### Duplicate candidates and high-confidence overlaps

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-RB-0037` vs `CDA-RB-0056` | **DUPLICATE CANDIDATE — recommend RB-0056 canonical** | Both count one-to-one assignments of n rows to n columns under a binary compatibility matrix: RB-0037 calls rows/columns a board and uses `.`/`#` cells for allowed/forbidden rook positions; RB-0056 calls them workers/jobs and uses 1/0 compatibility cells. Both require exactly one selected cell per row and column and count all valid placements/assignments. This is the same bipartite perfect-matching count with only domain vocabulary/encoding changed. Preserve as one problem unless the owner explicitly wants a chessboard-themed presentation as an intentional variant. |
| `CDA-RB-0049` vs `CDA-STR-0065` | **DUPLICATE CANDIDATE — recommend RB-0049 canonical pending STR completion** | Both remove the minimum number of parentheses to make a parenthesis sequence valid and emit all distinct minimum-removal results. RB-0049 has a complete lowercase-plus-parentheses grammar and lexicographic output contract; STR-0065 is currently a placeholder whose character model, output tie policy, and full contract remain unfinished. Do not consolidate until STR-0065 is finalized, but the shared objective is already strong. |
| `CDA-RB-0016` vs `CDA-MATH-0008` | **BLOCKED / likely same modular-exponentiation objective** | RB-0016 fully specifies non-negative a/e/m, recursive exponentiation by squaring, and least non-negative residue. MATH-0008 is an unfinished “Evaluate a Modular Power” placeholder with modulus conditions/examples pending. If MATH-0008 is finalized as ordinary a^e mod m, it duplicates RB-0016; a distinct inverse/negative-exponent or generalized modular-power contract would need to be explicit. |
| `CDA-RB-0020` vs `CDA-DP-0001` | **BLOCKED / likely duplicate candidate** | RB-0020 counts staircase routes using one- or two-step moves. DP-0001 is titled “Climbing Stairs with One or Two Steps” and its current statement is a generic DP authoring instruction rather than a finalized contract. Same named recurrence/objective is strongly indicated; wait for DP-0001's actual input/output and edge-case contract before deciding. DP-0002 permits steps 1, 2, or 3 and is not the same contract. |
| `CDA-RB-0053` vs `CDA-DP-0026` | **BLOCKED / likely duplicate candidate** | Both are target-sign assignment counts: each array position receives + or − and the number of assignments reaching a target is counted. RB-0053 has a complete non-negative-value contract and position-distinct multiplicity semantics; DP-0026 is still a generic take/skip prompt. Finalize DP-0026 before consolidation. |
| `CDA-RB-0052` vs `CDA-DP-0095` | **BLOCKED / likely duplicate candidate** | Both describe assigning every job to K workers while minimizing the maximum worker workload. RB-0052 has positive processing times, identical workers, unrestricted job assignment order, and a minimax output. DP-0095 is an unfinished “Partition Jobs among K Workers” placeholder. Determine whether DP-0095 adds constraints (e.g. contiguous job blocks, worker ordering, or assignment restrictions) before retaining both. |
| `CDA-RB-0058` vs `CDA-DP-0064` | **BLOCKED / likely duplicate candidate** | Both count full parenthesizations of a Boolean expression that evaluate to true. RB-0058 specifies T/F operands, &, |, ^ operators, preserved order, and modulo 1,000,000,007. DP-0064 is an unfinished “Boolean Expression Parenthesization” placeholder. If its operator grammar and count semantics match, this is a duplicate; finalize DP-0064 first. |
| `CDA-RB-0060` vs `CDA-DP-0082` | **BLOCKED / likely duplicate candidate** | Both count directed paths from s to t in a DAG. RB-0060 specifies recursive DFS with memoization, no parallel edges, and modulo 1,000,000,007. DP-0082 is an unfinished “Count Paths in a Directed Acyclic Graph” placeholder. A different path definition, edge multiplicity, or endpoint convention would need to be stated to justify both. |

### Related but distinct contracts

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-RB-0002` vs `CDA-MATH-0001` | **RELATED specialization / generalization** | RB-0002 computes gcd of exactly two non-negative integers recursively; MATH-0001 is a planned GCD-of-many-values task. The multi-value fold generalizes the pair operation; keep both only if the foundational recursive two-input lesson is intentional and the many-value task has a distinct contract. |
| `CDA-RB-0017` vs `CDA-MATH-0017` | **DISTINCT arithmetic contract** | RB-0017 returns the exact binomial coefficient C(n,k) using Pascal recursion; MATH-0017 is a modular binomial-coefficient task under a prime modulus. Numeric range, modulus, and arithmetic requirements differ. |
| `CDA-RB-0009` vs `CDA-BS-0001` | **DISTINCT input guarantee / algorithm lesson** | RB-0009 accepts a non-decreasing array with duplicates and returns the first matching index using recursive binary search. BS-0001 requires a strictly increasing array and returns the unique matching index. Duplicate handling and first-occurrence semantics make RB-0009 a stronger contract, not an exact duplicate of BS-0001. |
| `CDA-RB-0032` vs `CDA-DP-0011` / `CDA-MATH-0021` | **DISTINCT enumeration vs counting** | RB-0032 enumerates every legal right/down path through a blocked grid. DP-0011 and MATH-0021 are path-counting/DP candidates, not all-path output. RB's exact movement and output enumeration contract differs. |
| `CDA-RB-0036` vs `CDA-DP-0093` | **DISTINCT witness vs count** | RB-0036 returns one Hamiltonian path for fixed start/end vertices; DP-0093 is titled as counting Hamiltonian paths. Existence/witness and total-count outputs are different tasks. |
| `CDA-RB-0039` vs `CDA-DP-0094` | **DISTINCT count vs optimization** | RB-0039 counts undirected Hamiltonian cycles with reverse orientations identified; DP-0094 minimizes a traveling-salesperson tour cost. Counting and weighted optimization differ. |
| `CDA-RB-0041` / `CDA-RB-0042` vs `CDA-DP-0050` | **DISTINCT enumeration / exact-K feasibility vs minimum cuts** | RB-0041 enumerates every palindromic partition; RB-0042 asks whether exactly K palindrome pieces exist and returns a first witness. DP-0050 is minimum-cut optimization. They share palindrome partition structure but not output objective. |
| `CDA-RB-0043` vs `CDA-DP-0051`–`0053` | **DISTINCT all-sentence enumeration vs feasibility/count/optimization** | RB-0043 prints every dictionary segmentation and permits word reuse. The DP titles indicate feasibility, minimum word count, and number of segmentations. The output objective differs; retain only if the finalized DP contracts do not simply duplicate the full enumeration task. |
| `CDA-RB-0050` vs `CDA-DP-0051`–`0054` | **DISTINCT reuse constraint / output objective** | RB-0050 enumerates segmentations with each dictionary word usable at most once. The DP word-break family is currently generic and appears to model ordinary segmentation. Word reuse and all-segmentation output must remain explicit. |
| `CDA-RB-0051` vs `CDA-DP-0023` | **RELATED, not established duplicate** | RB-0051 partitions all positions into K non-empty equal-sum subsets. DP-0023 “Equal-Sum Partition” commonly denotes a two-subset feasibility split; its placeholder does not settle whether K is variable. Finalize DP-0023 before making a stronger decision. |
| `CDA-RB-0056` vs `CDA-DP-0091` | **DISTINCT objective** | RB-0056 counts all perfect assignments under a compatibility matrix; DP-0091 minimizes assignment cost. Feasibility constraints may be similar, but count versus minimum-cost assignment is distinct. |
| `CDA-RB-0047` vs `CDA-STR-0066` | **RELATED arithmetic parser, different operator grammar** | RB-0047 supports non-negative integers and +, −, * with parentheses and no unary operator; STR-0066 proposes +, −, *, / with precedence/division rules. The latter is a broader grammar and may subsume the former. Keep separate only as a deliberate recursion/parser foundation specialization; STR-0066 is unfinished. |
| `CDA-RB-0046` vs `CDA-STR-0054` | **DISTINCT encoding grammar / STR contract pending** | RB-0046 uses nested k[substring] repetition with lowercase literals and positive integer counts. STR-0054 is a “simple repetition” count-character grammar placeholder. The grammar and nesting/malformed-input rules must be finalized before any overlap decision. |
| `CDA-RB-0048` vs `CDA-DP-0068` | **BLOCKED / likely related, not enough contract to decide** | RB-0048 enumerates numeric results for every full parenthesization of +, −, * and preserves duplicate result values. DP-0068 is a placeholder for counting ways to parenthesize products. Its operand/operator domain and requested count are unspecified; do not merge based on the parenthesization technique alone. |

### Other reviewed records

The remaining RB records were inspected and no same-contract duplicate was established in the reviewed topic inventory: RB-0001, 0003–0008, 0010–0015, 0018–0019, 0021–0031, 0033–0035, 0037–0040, 0044–0045, 0054–0055, 0057, and 0059. This is a scoped result against the available candidate packs, not a claim that no overlap exists in unreviewed Graphs, Greedy, Heaps, or legacy exercise content.

### Manual content-QA note

- RB-0051's first example explanation contains an editorial self-correction (“correction:”) inside the final explanation. The listed grouping is valid for the sample, but the explanation should be rewritten in a separate approved editorial pass. No change was made.

### Review boundary and next continuation

All 60 Recursion and Backtracking records were inspected. The most concrete internal duplicate candidate is RB-0037/RB-0056. RB-0049/STR-0065 and the RB/DP pairs above remain candidates or blocked comparisons because the corresponding Strings/DP contracts are placeholders. No problem records were changed, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: proceed to the next unreviewed topic cluster in the tracker (Linked Lists), comparing all 45 Linked Lists drafts against the completed Arrays / Strings / Hashing / Two Pointers / Sliding Window / Binary Search / Sorting / Heap / Recursion and Backtracking decisions. Do not repeat any completed pair. Preserve blocked comparisons until their counterpart contracts are finalized.


## Duplicate adjudication pass 24 — Linked Lists topic review (2026-11-25)

### Scope

Reviewed all 45 Linked Lists records CDA-LL-0001 through CDA-LL-0045 across seven packs. Compared their stated data-structure operations and contracts with the completed Arrays, Strings, Hashing, Two Pointers, Sliding Window, Binary Search, Sorting, Heap, and Recursion/Backtracking reviews. This pass records within-topic generalizations and cross-topic specializations without treating a shared pointer technique or operation name as proof of duplication.

### Related variants and specialization clusters

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-LL-0005` / `LL-0006` vs `LL-0007` | **RELATED endpoint specializations of positional insertion** | LL-0007 inserts at any valid position 0..n; position 0 is head insertion (LL-0005) and position n is tail append (LL-0006). The generalized operation subsumes both endpoint cases. Keep endpoint exercises only if they are deliberate FOUNDATION pointer-manipulation lessons; otherwise one positional-insertion problem can teach both. |
| `CDA-LL-0008` / `LL-0009` vs `LL-0014` | **RELATED endpoint specializations of positional deletion** | LL-0014 deletes a node at any valid zero-based position. Deleting position 0 is LL-0008; deleting n−1 is LL-0009. Same node-removal effect with narrower endpoint inputs; curriculum-owner decision required. |
| `CDA-LL-0015` vs `CDA-RB-0008` | **RELATED same counting predicate, different underlying structure** | Both recursively count occurrences of a target value, but RB-0008 traverses an array by index while LL-0015 traverses next references. This is a clear data-structure/recursion specialization, not a different counting objective. Retain both only if the linked-list traversal lesson is intentional. |
| `CDA-LL-0016` vs `CDA-RB-0005` | **RELATED reverse-output pattern, distinct input model** | Both produce reverse order recursively without needing to mutate the source sequence; LL-0016 emits linked-list values tail-to-head, while RB-0005 reverses a printable-ASCII string. Similar recursion pattern, but different data representation and output unit. |
| `CDA-LL-0019` vs `LL-0020` | **RELATED middle-node specialization** | LL-0019 returns the second middle node for even-length lists. LL-0020 returns the k-th node from the end. For a computed k based on length, the middle node can be expressed as a special k-from-end query; the contracts teach different fast/slow and two-pointer use cases, so retain only with deliberate pedagogical distinction. |
| `CDA-LL-0021` vs `LL-0014` | **RELATED index-direction variant** | Both remove exactly one node. LL-0014 receives a zero-based index from the head; LL-0021 receives a positive rank from the tail and uses the n-th-from-end convention. The latter is a useful two-pointer specialization, but not a new removal objective. |
| `CDA-LL-0022` vs `LL-0023` | **RELATED cycle-analysis outputs, not duplicates** | LL-0022 identifies the cycle-entry node/index; LL-0023 returns the cycle length. Both can use Floyd's tortoise-and-hare technique, but the required result is different and neither is derivable from the other without additional traversal. |
| `CDA-LL-0029` vs `LL-0030` | **RELATED segment-reversal generalization** | LL-0029 reverses one caller-specified inclusive interval; LL-0030 reverses complete consecutive groups of size k and leaves an undersized final group unchanged. The latter repeatedly applies a fixed-size block policy; preserve both only as distinct interval vs repeated-group contracts. |
| `CDA-LL-0035` vs `LL-0036` | **DISTINCT digit representation** | LL-0035 stores least-significant digit first and supports carry propagation in forward traversal; LL-0036 stores most-significant digit first and requires a different carry strategy (e.g. recursion/stack). They represent the same arithmetic operation but have materially different list order and algorithmic constraints. |
| `CDA-LL-0039` vs `LL-0042` | **DISTINCT sorted-list structures** | LL-0039 inserts into a sorted doubly linked list with prev/next links. LL-0042 inserts into a sorted circular singly linked list and defines the printed head as the minimum. Boundary and traversal invariants differ. |
| `CDA-LL-0043` vs `LL-0044` | **DISTINCT polynomial operations** | Both use linked-list term representations, but LL-0043 adds two polynomials and merges matching exponents, while LL-0044 multiplies terms pairwise and aggregates resulting exponents. Different arithmetic objectives and complexity. |

### Cross-topic comparisons — distinct contracts

- LL-0003 (first matching node) and LL-0004 (read at index) are linked-list traversals, not duplicates of array search/index access: pointer-based node traversal and empty/out-of-range handling are central to the lessons.
- LL-0007/0014 (positional insertion/deletion) are linked-list rewiring tasks, not exact duplicates of array insertion/deletion because arrays shift contiguous elements rather than relink nodes.
- LL-0017 (structural sequence equality) is distinct from multiset equality and array-set intersection; order and length both matter.
- LL-0018 (split nodes by original even/odd positions, reusing nodes) differs from parity-value partition and stable array partition tasks.
- LL-0024 defines intersection by shared node identity, not equal values; it is not a value-set intersection or common-suffix-by-value task.
- LL-0025 merges two sorted linked lists by reusing nodes. It shares the merge pattern with sorting/array tasks but has different node ownership and relinking constraints.
- LL-0026 tests palindrome order in a linked list and requires restoration of the original links; it is not the string-palindrome or one-deletion-palindrome contract.
- LL-0027 rotates node links to the right; array rotation changes positions in contiguous storage and is not an exact data-structure duplicate.
- LL-0028 swaps node links in adjacent pairs; it is not the same as swapping array values or moving zeroes.
- LL-0031 interleaves first/last nodes in one list; it is not the same as a stable low/high or parity partition.
- LL-0032 is a stable value-pivot partition of nodes; the previously reviewed array sign/parity partitions use different predicates and storage semantics.
- LL-0033 removes repeated values from an already sorted list while preserving the first node; it shares a deduplication goal with array/string tasks but has distinct linked-node mutation constraints.
- LL-0034 sorts a linked list by merge sort and relinks nodes rather than copying values into an array. Same named algorithm family as array merge sort, but not the same input/implementation contract.
- LL-0037 clones next/random pointer object relationships and requires distinct copied nodes; no same-contract candidate was identified in the reviewed packs.
- LL-0038 reverses a doubly linked list by swapping next/prev; it is structurally distinct from singly linked-list reversal and from string reversal.
- LL-0040 deletes by index in a doubly linked list and can traverse from the nearer end; the prev-link capability distinguishes it from LL-0014's singly linked list.
- LL-0041 splits a circular list into two circular halves, preserving circularity and an extra node in the first half when odd; it differs from LL-0018's alternating-position split into linear lists.
- LL-0045 splits into k consecutive size-balanced parts and includes empty parts when k exceeds n; it is not an alternating split or equal-sum subset partition.

### Internal review boundary

All 45 Linked Lists records were inspected. No exact duplicate pair was established within this topic or against the previously reviewed topic packs. The endpoint insertion/deletion variants and recursive target-count/reverse-output pairs are related curriculum specializations; they require owner decisions if the question bank intends to minimize repeated logical objectives. This scoped pass does not certify uniqueness against unreviewed legacy exercises, unpublished judge candidates, or future Graphs/Greedy content.

No problem records were changed, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: proceed to Stacks and Queues (45 records), compare against linked-list, string parsing, recursion, and prior sliding-window/hash/heap material, and avoid repeating completed pair decisions.


## Duplicate adjudication pass 25 — Stacks and Queues topic review (2026-11-25)

### Scope

Reviewed all 45 Stacks and Queues records CDA-SQ-0001 through CDA-SQ-0045 across five packs. Compared against the previously audited Sliding Window, Strings, Recursion/Backtracking, Linked Lists, Hashing, Arrays, and related records. Full statements and selected examples were inspected for the high-confidence overlap clusters.

### Duplicate candidates / same logical task with technique variants

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-SQ-0017` vs `CDA-SW-0003` | **DUPLICATE CANDIDATE — recommend SW-0003 canonical** | Both report the first negative value in every fixed-width array window, in left-to-right order, using 0 when none exists. Same predicate, window width, and output sequence. SQ-0017 is a queue/monotonic-queue technique presentation; SW-0003 already supplies the complete canonical contract. SQ-0017's first sample is also wrong: its final window [30,16,28] has no negative value but the sample prints -1; SW-0003 correctly prints 0. |
| `CDA-SQ-0027` vs `CDA-SW-0006` | **DUPLICATE CANDIDATE — recommend SW-0006 canonical** | Both output the maximum of every contiguous fixed-width window in the same order. The example input and output are identical (including [1,3,-1,-3,5,3,6,7], k=3 → 3 3 5 5 6 7). Deque implementation is an algorithmic method, not a distinct problem contract. |
| `CDA-SQ-0013` vs `CDA-STR-0040` | **DUPLICATE CANDIDATE — recommend STR-0040 canonical** | Both repeatedly remove adjacent equal character pairs until no such pair remains and return the final string. STR-0040 has a complete lowercase domain and explicit EMPTY output when all characters disappear. SQ-0013 is the same stack-based technique variant. |
| `CDA-SQ-0023` vs `CDA-RB-0046` | **DUPLICATE CANDIDATE — recommend RB-0046 canonical** | Both decode nested positive-integer repetition groups using the exact k[substring] grammar. Both use the sample 3[a2[c]] → accaccacc. The recursive vs explicit-stack implementation is an algorithm choice, not a different input/output task. |
| `CDA-SQ-0003` vs `CDA-SQ-0039` | **DUPLICATE CANDIDATE — consolidate as one queue-reversal problem with method variants** | Both reverse the complete FIFO sequence. SQ-0003 explicitly uses a stack; SQ-0039 requires recursion and forbids an explicit auxiliary stack or array. Same input/output objective; retain the two approaches as editorial methods or separately labeled technique variants, not separate logical questions. |
| `CDA-SQ-0007` vs `CDA-RB-0005` | **RELATED / likely same reversal objective** | Both reverse a string. RB-0005 accepts a non-empty printable-ASCII token and specifies recursion; SQ-0007 accepts a complete input line and preserves spaces/punctuation while specifying a stack. The latter's input domain is broader, but the output transformation is identical. Consider one canonical reversal prompt with separate stack/recursion methods and an explicit line/token contract. |
| `CDA-SQ-0002` vs `CDA-STR-0029` | **RELATED / possible generalized duplicate** | Both validate correctly nested (), [], {} using LIFO matching. SQ-0002 ignores all non-bracket characters; STR-0029 requires the input to consist only of the six bracket characters. SQ-0002 generalizes the accepted input alphabet while preserving the same bracket-validity predicate. Consider one generalized canonical task or retain the pure-token version as a foundation specialization. |
| `CDA-SQ-0021` vs `CDA-STR-0066` / `CDA-RB-0047` | **BLOCKED / likely overlap** | SQ-0021 evaluates infix expressions with non-negative integers, parentheses, and +, −, *, / under standard precedence and left associativity. STR-0066 proposes the same four operators but remains a placeholder for parsing/division details. RB-0047 is a narrower +, −, * expression grammar with no unary operator. Finalize STR-0066's division, whitespace, malformed-input, and numeric rules before consolidating; RB-0047 may be retained only as an intentional restricted grammar/recursion lesson. |

### Related but distinct contracts

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-SQ-0009` vs `CDA-SQ-0040` | **RELATED implementation variants** | Both implement the same LIFO stack API using FIFO queue storage. SQ-0009 uses two queues; SQ-0040 requires exactly one queue. This is a meaningful resource/algorithm comparison but not a distinct abstract stack problem. Prefer one problem with two implementation variants if the curriculum goal is ADT simulation. |
| `CDA-SQ-0004` vs `CDA-SQ-0005` | **RELATED generic queue vs fixed-capacity circular implementation** | SQ-0004 processes ordinary FIFO operations; SQ-0005 imposes a fixed-capacity ring buffer and must define full/empty behavior. Retain the circular queue as an implementation-focused extension, not a second generic queue command exercise. |
| `CDA-SQ-0010` vs `CDA-SQ-0011` / `SQ-0019` | **DISTINCT monotonic-stack queries** | Next-greater-to-right, stock-span count of consecutive prior prices <= current, and previous-strictly-smaller-to-left use related monotonic-stack machinery but have different direction, comparator, and output semantics. |
| `CDA-SQ-0020` vs `CDA-SQ-0030` | **DISTINCT monotonic-stack objectives** | Largest histogram rectangle maximizes one contiguous rectangle over bar heights; sum of subarray minimums aggregates the minimum of every subarray. Shared boundary-contribution technique does not make them duplicates. |
| `CDA-SQ-0012` vs `SQ-0021` / `RB-0047` | **DISTINCT expression notation** | Postfix evaluation consumes an already ordered postfix token stream; infix evaluation must parse precedence and parentheses. They are different parsing/evaluation contracts. |
| `CDA-SQ-0042` vs `CDA-RB-0018` | **RELATED Josephus output variants** | SQ-0042 prints the full elimination order; RB-0018 returns only the final survivor. The survivor is the final member of the order, but the output requirements and algorithmic focus differ. Retain both only as a deliberate full-sequence vs recurrence specialization. |
| `CDA-SQ-0045` vs `CDA-LL-0030` | **RELATED group-reversal operation, different structures** | Both reverse complete consecutive groups of k and leave an undersized final group unchanged. SQ-0045 operates on a FIFO queue; LL-0030 relinks singly linked nodes and explicitly swaps links rather than values. Consider a cross-structure lesson pair, not duplicate publication without a stated data-structure objective. |
| `CDA-SQ-0041` vs `CDA-RB-0049` / `STR-0065` | **DISTINCT repair operation** | SQ-0041 inserts the minimum number of parentheses to balance an input consisting of parentheses. RB-0049/STR-0065 remove a minimum number of existing parentheses and enumerate all valid results. Insertion vs deletion and count vs all-string output differ. |
| `CDA-SQ-0031` vs `CDA-STR-0064` | **DISTINCT interval objective** | SQ-0031 finds the longest contiguous substring that is a valid parentheses sequence. STR-0064 finds the longest prefix that is a valid complete bracket sequence. Arbitrary substring vs prefix and parentheses-only vs bracket-type scope differ. |
| `CDA-SQ-0034` vs `CDA-SW-0006` | **DISTINCT window scope** | SQ-0034 reports the maximum among all values currently in a growing queue after ENQ/MAX operations. SW-0006 reports maxima for fixed-width windows that advance one position at a time. The maintained set of active elements differs. |
| `CDA-SQ-0038` vs fixed-window aggregates | **RELATED streaming/window pattern** | SQ-0038 maintains the average of the most recent at most k values as values arrive. Fixed-width window aggregate tasks emit one result per complete window and may have different warm-up/stream semantics; do not treat them as exact duplicates without matching the full I/O contract. |

### Manual content-QA findings

- SQ-0002, SQ-0003, SQ-0007, SQ-0013, SQ-0017, SQ-0021, SQ-0023, SQ-0027, SQ-0039, SQ-0040, SQ-0042, and SQ-0045 each have a second public example that exactly repeats the first example's input and output. This is a systematic editorial defect in the inspected packs; replace with distinct edge/boundary examples in a separately approved content-edit pass.
- SQ-0017's first example has an incorrect final output, as noted above: the final window contains no negative value and should produce 0, not -1.
- No example or problem record was edited during this audit.

### Review boundary and next continuation

All 45 Stacks and Queues records were inspected. Duplicate candidates are SQ-0017/SW-0003, SQ-0027/SW-0006, SQ-0013/STR-0040, SQ-0023/RB-0046, and SQ-0003/SQ-0039. Related implementation variants include SQ-0007/RB-0005, SQ-0002/STR-0029, SQ-0009/SQ-0040, SQ-0042/RB-0018, and SQ-0045/LL-0030. Human owner decisions are required before consolidation. No records changed, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: Trees and Binary Trees (90 records), comparing traversals, path/ancestor queries, serialization, construction, and tree-DP patterns against the completed recursion, linked-list, stack/queue, binary-search, and dynamic-programming inventories. Do not repeat completed decisions.


## Duplicate adjudication pass 26 — Trees and Binary Trees topic review (2026-11-25)

### Scope

Reviewed all 90 Trees and Binary Trees records CDA-TB-0001 through CDA-TB-0090 across nine packs. Compared their contracts within the topic and against the completed Recursion/Backtracking, Linked Lists, Stacks/Queues, Binary Search, Sorting, Arrays, and Dynamic Programming inventories. The review distinguishes same-result traversal variants from different tree properties, path definitions, and aggregate objectives.

### Duplicate candidates / same logical traversal objective

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-TB-0002` vs `CDA-TB-0048` | **DUPLICATE CANDIDATE — same inorder output, recursive vs iterative method** | Both return the inorder traversal of a general binary tree in left-node-right order. TB-0048 adds an explicit-stack/no-recursion implementation constraint, while TB-0002 does not specify a method. Unless the curriculum explicitly requires an iterative-stack variant as a separate assessment, treat these as one problem with alternative solution methods. |
| `CDA-TB-0003` vs `CDA-TB-0050` | **DUPLICATE CANDIDATE — same postorder output, recursive vs iterative method** | Both return left-right-node postorder. TB-0050 adds a one-stack/no-recursion constraint; the logical traversal output is unchanged. Consolidate as one postorder task with recursive and iterative method variants unless a technique-specific exercise is deliberately retained. |

### Related variants and generalizations

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-TB-0001` / `0002` / `0003` vs `TB-0047` | **RELATED aggregate vs individual traversal outputs** | TB-0047 returns preorder, inorder, and postorder together without recursion; the first three records ask for one traversal each. The aggregate task includes all three results but adds the iterative constraint. Retain individual foundation exercises only if staged traversal learning is intentional. |
| `CDA-TB-0027` vs `TB-0079` | **RELATED scalar vs witness output for the same optimization** | Both maximize the sum on a root-to-leaf path. TB-0027 returns only the maximum sum; TB-0079 returns one maximum-sum path with a deterministic left-first tie-break. The witness contains the scalar objective but adds reconstruction/tie semantics. |
| `CDA-TB-0021` vs `TB-0060` | **RELATED vertical grouping vs column aggregation** | TB-0021 emits nodes grouped by horizontal-distance column in BFS order; TB-0060 emits the sum of values per column. The latter is an aggregate over the same column partition, not the same output contract. |
| `CDA-TB-0012` vs `TB-0036` | **RELATED all-leaf vs left-leaf specialization** | TB-0036 sums only leaves that are left children; these are a subset of all leaves summed by TB-0012. Preserve both only if the left-child predicate is an intentional foundation exercise. |
| `CDA-TB-0016` vs `TB-0038` / `TB-0080` | **RELATED all-level report vs selected-level aggregate** | TB-0016 returns sums for every depth; TB-0038 selects the maximum-sum level (with a tie rule); TB-0080 returns the sum for one requested depth. The latter outputs can be derived from the all-level vector, but the query objectives differ. |
| `CDA-TB-0028` vs `TB-0052` | **RELATED root-to-leaf vs any-start downward path counting** | TB-0028 counts target-sum paths that start at the root and end at a leaf. TB-0052 counts downward ancestor-to-descendant paths starting at any node. TB-0052 generalizes start/end placement and is not an exact duplicate. |
| `CDA-TB-0027` vs `TB-0053` / `TB-0054` | **DISTINCT path endpoint constraints** | TB-0027 requires root-to-leaf endpoints; TB-0053 permits any two nodes; TB-0054 requires two distinct leaves. The maximum-path-sum family shares a recurrence pattern, but the legal path sets differ. |
| `CDA-TB-0056` vs `TB-0013` | **DISTINCT width definitions** | TB-0013 counts real nodes on each level and takes the maximum. TB-0056 uses complete-tree positional indices and counts the span between the first and last real node, including missing positions. Sparse levels can produce very different answers. |
| `CDA-TB-0057` vs `TB-0040` | **RELATED complete vs perfect property** | Every perfect binary tree is complete, but a complete tree may have a partially filled final level and is not perfect. The predicates are not interchangeable. |
| `CDA-TB-0058` vs `TB-0018` | **RELATED subtree containment vs whole-tree equality** | TB-0018 compares two complete trees; TB-0058 asks whether B occurs as a subtree rooted anywhere in A. Equality is the local matching predicate, but the search scope differs. |
| `CDA-TB-0060` vs `TB-0021` | **RELATED column sum vs ordered column listing** | See vertical grouping above; value aggregation loses node order and multiplicity detail, so it is not a duplicate output. |
| `CDA-TB-0063` vs `TB-0017` / `TB-0019` | **DISTINCT structure-only foldability vs value-sensitive mirror equality** | Foldability compares left/right subtree shape while ignoring values. Symmetry/mirror comparison requires corresponding values and missing-child positions to match. |
| `CDA-TB-0064` vs `TB-0070` | **RELATED ancestor constraints, different objective** | TB-0064 maximizes ancestor.value − descendant.value over all proper pairs. TB-0070 counts nodes whose value is at least every ancestor value. Pairwise maximum difference and prefix-maximum qualification are different computations. |
| `CDA-TB-0071` vs `TB-0073` | **RELATED graph duality, weighted vs unweighted objective** | TB-0071 computes a minimum vertex cover on parent-child edges. TB-0073 computes a maximum-weight independent set using node values. In an unweighted graph the complement duality relates these problems, but arbitrary node weights and the distinct requested objective prevent treating them as duplicates. |
| `CDA-TB-0073` vs `CDA-DP-0004` | **DISTINCT adjacency model** | DP-0004 is maximum non-adjacent sum on a linear array, where only consecutive indices conflict. TB-0073 uses tree parent-child adjacency; the topology and recurrence differ. |
| `CDA-TB-0075` vs `TB-0059` | **DISTINCT target-distance query** | TB-0075 lists all nodes exactly k edges from a target in BFS order; TB-0059 returns the closest leaf to a target. One is a fixed-radius set query, the other a nearest-leaf optimization. |
| `CDA-TB-0076` vs `TB-0008` | **DISTINCT minimum vs maximum root-leaf depth** | Height is the maximum node count on a root-to-leaf path; minimum depth selects the shortest root-to-leaf path. The objectives are opposite. |
| `CDA-TB-0078` vs `TB-0013` / `TB-0016` / `TB-0080` | **RELATED one-level count vs level-wide aggregates** | TB-0078 counts nodes at a specified depth; TB-0013 selects the maximum count over all depths; TB-0016/0080 aggregate values rather than node counts. Query and aggregate outputs differ. |
| `CDA-TB-0080` vs `TB-0016` | **RELATED one-depth query vs all-depth vector** | TB-0080 returns the sum at one given depth; TB-0016 returns sums for all levels. One can be answered from the other, but they have different input and output contracts. |
| `CDA-TB-0081` vs `TB-0019` | **DISTINCT arbitrary local flips vs global mirror relation** | Flip-equivalence allows independently swapping children at any number of nodes; mirror comparison requires a fixed left/right reflection. A pair can be flip-equivalent without being mirror images. |
| `CDA-TB-0083` vs `CDA-LL-0038` | **DISTINCT conversion vs reversal** | TB-0083 converts a binary tree to a linear inorder doubly linked list by reusing left/right pointers. LL-0038 reverses an already-formed doubly linked list. Different source structure and operation. |
| `CDA-TB-0088` vs `CDA-BST-0017` | **DISTINCT order-statistic outputs and guarantees** | TB-0088 selects the k-th inorder value from an arbitrary binary tree by traversal order; BST-0017 counts keys strictly smaller than x using correct subtree sizes in a strict BST. General-tree selection vs BST rank query are different contracts. |
| `CDA-TB-0043` vs `TB-0089` | **INVERSE serialization operations, not duplicates** | TB-0043 serializes a tree to preorder with null markers; TB-0089 deserializes that encoding. They are complementary encode/decode operations and should remain paired, not merged. |

### BST cross-topic distinctions

- TB-0031 is lowest common ancestor in an arbitrary binary tree with distinct values; BST-0006 uses the strict BST ordering property. The result concept is related, but the search/pruning contract differs. Keep both only if the general-tree vs BST-specific technique distinction is intentional.
- TB-0002/TB-0048 inorder traversal is not the same as BST-0012's stateful iterator API, nor BST-0017's rank query.
- TB-0041/0042 reconstruct arbitrary binary trees from traversal pairs; BST-0019/0020 reconstruct a strict BST from one traversal by using its ordering invariant. Different guarantees and reconstruction information.
- TB-0058 subtree matching is not BST-0018 same-key-set comparison: one asks for structural/value subtree containment; the other ignores shape and compares whole-tree key sets.
- TB-0088 k-th inorder selection in a general binary tree differs from BST-0017 rank-by-subtree-size; neither can be assumed to provide the other's input guarantee or output.

### Other reviewed records

The remaining records were reviewed without establishing an exact duplicate in the inspected packs: TB-0004–0011 (except the separately noted aggregates), TB-0014–0015, TB-0017–0026, TB-0029–0030, TB-0032–0035, TB-0037–0039, TB-0041–0046, TB-0049–0055, TB-0057, TB-0059, TB-0061–0062, TB-0065–0070, TB-0072, TB-0074, TB-0077, TB-0079, TB-0082, TB-0084–0087, TB-0089–0090. These have distinct traversal order, property, endpoint, transformation, path, or optimization contracts at the level inspected.

### Review boundary and next continuation

All 90 Trees and Binary Trees records were inspected. Two same-output traversal duplicates are candidates (TB-0002/TB-0048 and TB-0003/TB-0050); several aggregate/witness/specialization relationships need curriculum-owner decisions. No problem records were changed, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: review the 35 Binary Search Trees records as a separate cluster, comparing their strict-ordering operations against the 90 general-tree records and existing Binary Search/Sorting/Arrays tasks. Do not repeat completed general-tree comparisons.


## Duplicate adjudication pass 27 — Binary Search Trees topic review (2026-11-25)

### Scope

Reviewed all 35 Binary Search Trees records CDA-BST-0001 through CDA-BST-0035 across four packs. Compared internal range-query, order-statistic, traversal, construction, balancing, and two-tree operations against the 90 general Trees/Binary Trees records and the previously reviewed Binary Search, Sorting, Arrays, Hashing, Linked Lists, and Two Pointers candidates.

### Related clusters and possible consolidation

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-BST-0007` / `BST-0008` / `BST-0015` | **RELATED range-query output family** | All query the inclusive key interval [low, high] using BST pruning. They return respectively the sum, count, or sorted list of qualifying keys. These are different output objectives over the same traversal predicate; consider one range-query lesson with sum/count/list variants if reducing near-duplicate content is a priority. |
| `CDA-BST-0022` / `BST-0023` / `BST-0027` | **RELATED balanced-BST construction family** | All build a height-balanced strict BST with the lower-middle choice for even-sized ranges. Inputs differ: a sorted array, an existing BST whose keys are first extracted in inorder, or a sorted singly linked list consumed in inorder without array copying. The resulting shape can be identical for the same keys, but source representation and allowed memory strategy differ. Keep only as deliberate data-source/technique variants. |
| `CDA-BST-0009` vs `BST-0034` | **RELATED k=1 specialization** | BST-0009 returns the single closest key to a real target, with smaller-key tie-break. BST-0034 returns k closest keys under the same distance/tie ordering. The latter generalizes the former; preserve both only if the one-nearest foundation task is pedagogically intentional. |
| `CDA-BST-0018` vs `BST-0035` | **RELATED set comparison vs intersection output** | BST-0018 asks whether two strict BSTs contain the same distinct key set; BST-0035 returns the sorted common-key set. The boolean can be derived by checking whether the intersection contains all keys of both trees, but the outputs and question objectives differ. |
| `CDA-BST-0028` vs `BST-0029` | **RELATED count vs enumeration** | Both concern all structurally unique strict BSTs over keys 1..n. BST-0028 returns the Catalan count; BST-0029 constructs and serializes every tree. Keep both only if count-before-generation is an intentional staged lesson. |
| `CDA-BST-0016` vs `CDA-SRT-0007` | **RELATED same minimum-gap objective, structure/output specialization** | Both minimize the absolute difference between two distinct stored values. SRT-0007 accepts an arbitrary array (including duplicates) and returns the lexicographically smallest minimizing pair; BST-0016 accepts strict distinct keys and returns only the minimum gap. The inorder sequence reduces the BST task to the same adjacent-sorted-value property. Strong logical overlap; retain BST-0016 only as an intentional BST-specific application or change its output/constraint to add a distinct objective. |
| `CDA-BST-0013` vs sorted-array pair-sum tasks | **RELATED data-structure specialization** | Both determine whether two distinct values sum to a target. BST-0013 searches one strict BST; Two Pointers tasks operate on one or more sorted arrays and have their own index/source composition. The sum predicate is shared, but BST ordering and traversal methods make this a structure-specific variant. |
| `CDA-BST-0033` vs cross-array pair-sum tasks | **RELATED source-structure specialization** | BST-0033 requires one key from each of two BSTs; TP cross-array pair tasks require one element from each sorted array. The source composition and tree traversal constraints differ, though the pair-sum predicate is common. |
| `CDA-BST-0032` vs `BST-0035` | **DISTINCT union/multiset merge vs set intersection** | BST-0032 merges all keys from both trees in ascending order and preserves duplicates across sources; BST-0035 returns only common keys, once each. These are complementary union and intersection operations. |
| `CDA-BST-0030` vs `BST-0031` | **RELATED split vs join operations** | BST-0030 splits one tree by pivot x into <=x and >x trees; BST-0031 joins two trees under a disjoint ordered-range guarantee. They are complementary structural operations, not duplicates. |

### General binary-tree comparisons

- BST-0006 is LCA in a strict BST and uses key ordering to identify the split point; TB-0031 is LCA in an arbitrary binary tree with no BST-ordering guarantee. Same abstract ancestor query, but distinct algorithmic/input contracts.
- BST-0019/0020 reconstruct a strict BST from one traversal by relying on its ordering invariant. TB-0041/0042 reconstruct arbitrary binary trees from paired traversals (preorder+inorder or inorder+postorder); distinct guarantees and information requirements.
- BST-0012's stateful NEXT/HAS_NEXT iterator is not the same as a one-shot inorder traversal (TB-0002/TB-0048).
- BST-0017 returns the count of keys strictly smaller than x using correct subtree sizes; TB-0088 selects the k-th inorder value in a general tree. Rank vs selection and augmented-BST vs arbitrary-tree contracts differ.
- BST-0018 compares whole-tree key sets irrespective of shape; TB-0018 compares structure and corresponding values, while TB-0058 checks structural subtree containment. These are not duplicates.
- BST-0027 consumes a sorted linked list to build a BST; LL operations are not themselves tree construction tasks.

### Boundary and objective distinctions

- BST-0004 floor/ceiling use inclusive <= and >= boundaries; BST-0005 predecessor/successor are strictly less/greater. Exact-target presence therefore changes the results.
- BST-0003 min/max and BST-0011 second-largest are different order statistics.
- BST-0014 asks whether an exact positive absolute difference exists; BST-0016 minimizes the difference over all distinct pairs.
- BST-0024 trims all keys outside an inclusive interval; BST-0030 splits by one pivot into two output trees. Retention vs partition outputs differ.
- BST-0025 repairs exactly two swapped keys while preserving structure; BST-0021 validates a preorder sequence without constructing or repairing a tree.
- BST-0026 transforms each key to the sum of original keys >= it; TB-0062's sum-tree transformation uses all values in descendant subtrees, a different relation.
- BST-0028 count and BST-0029 generate all unique BSTs; no exact same-output duplicate was found in the reviewed DP/tree packs.

### Review boundary and next continuation

All 35 Binary Search Trees records were inspected. No unconditional exact duplicate was established. The strongest overlap is BST-0016/SRT-0007 (same minimum pair-gap objective with BST-specific input/output restrictions); the range-query family and balanced-construction family contain related output/source variants. Human owner decisions are required before consolidation. No records changed, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: review Heaps and Priority Queues (35 records) as a complete topic cluster, using the previously logged Heap comparisons as established decisions rather than repeating them.


## Duplicate adjudication pass 28 — Heaps and Priority Queues topic review (2026-11-25)

### Scope

Reviewed all 35 Heap/Priority Queue records CDA-HEAP-0001 through CDA-HEAP-0035 across four packs. Consulted prior Heap decisions from passes 7 and 14 and compared the remaining contracts against Sliding Window, Sorting, Binary Search, Two Pointers, Hashing, Greedy, and Dynamic Programming candidates. Previously logged pairs are retained without replaying their decisions.

### New duplicate / blocked candidates

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-HEAP-0031` vs `CDA-GRD-0018` | **DUPLICATE CANDIDATE — recommend GRD-0018 canonical** | Both choose a feasible subset of unit-time jobs with integer deadlines to maximize total score/profit, with at most one job per slot. HEAP-0031 calls the objective score; GRD-0018 calls it non-negative profit. No distinct constraint or output objective is stated. Retain one logical scheduling problem unless HEAP adds a genuinely different job model. |
| `CDA-HEAP-0024` vs `CDA-DP-0100` | **BLOCKED / likely duplicate candidate** | Both are titled as minimum refueling stops. HEAP-0024 fully describes a vehicle starting with fuel F, station positions/fuel amounts, and minimizing stops to reach T. DP-0100 is a generic placeholder titled “Minimum Number of Refueling Stops via DP.” Finalize DP-0100's station model, fuel capacity, starting-fuel, and reachability contract before deciding whether it is the same classic minimum-refuel-stops problem or a distinct variant. |

### Prior decisions preserved (not re-adjudicated)

- HEAP-0008 / ARR-0051 remains blocked pending ARR-0051's rank/duplicate contract.
- HEAP-0009 / SRT-0017 remains a duplicate candidate for k-nearly-sorted array sorting; recommend SRT-0017.
- HEAP-0012 / ARR-0054 remains a duplicate candidate for Top-K frequent values with the same smaller-value tie-break; recommend the complete canonical contract already recorded in pass 7.
- HEAP-0015 / SW-0006 remains a duplicate candidate for fixed-window maximum; the heap-specific implementation does not change the logical task.
- HEAP-0018 / BS-0025 remains a duplicate candidate for k-th smallest in a row-and-column sorted matrix; recommend BS-0025.
- HEAP-0034 / BS-0040 remains a duplicate candidate for k-th smallest pair distance; recommend BS-0040.
- HEAP-0010 / HEAP-0030 remains binary vs d-ary merge-cost generalization; owner decision required.
- HEAP-0019 / TP-0023 remains related smallest-range coverage with different k-source/three-source and output contracts.
- HEAP-0028 / HEAP-0035 remain related k-way merge patterns with distinct numeric-run vs timestamp/payload event contracts.

### Other reviewed clusters — distinct objectives or state models

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-HEAP-0016` vs `HEAP-0029` | **DISTINCT stream-only vs dynamic multiset** | HEAP-0016 reports the median after each insertion and never deletes; HEAP-0029 supports ADD, REMOVE one occurrence, and MEDIAN over a mutable multiset. Arbitrary deletion changes the state model and data-structure requirements. |
| `CDA-HEAP-0008` vs `HEAP-0027` | **DISTINCT static selection vs online stream selection** | HEAP-0008 selects the k-th smallest value from one complete unsorted array, counting duplicates. HEAP-0027 maintains the k-th largest value after each stream insertion and emits NONE before k values exist. Static one-shot vs incremental rank query and opposite rank direction differ. |
| `CDA-HEAP-0020` vs `HEAP-0025` | **DISTINCT room-frequency scheduling vs server assignment** | HEAP-0020 delays meetings when rooms are busy and reports the most-used room; HEAP-0025 assigns sequential tasks to available servers by weight/index priority. Their event models, tie-breaks, and requested outputs differ. |
| `CDA-HEAP-0021` vs fractional/weighted Greedy tasks | **DISTINCT optimization model** | Hiring workers requires choosing exactly k people under proportional pay and individual wage floors, minimizing total payment. Fractional cargo and weighted equalization use different feasible decisions and objectives. |
| `CDA-HEAP-0022` vs `CDA-GRD-0032` | **DISTINCT project selection vs fixed-order capital feasibility** | HEAP-0022 chooses at most k currently affordable projects to maximize final capital, with choices changing future affordability. GRD-0032 requires all projects in a fixed order and minimizes initial capital. Selection/optimization vs feasibility in fixed order differ. |
| `CDA-HEAP-0024` vs `CDA-GRD-0008` / `GRD-0012` | **DISTINCT refueling/fuel-route models** | HEAP-0024 selects a minimum number of variable-fuel stations to reach a target distance; GRD-0008 uses a fixed maximum travel range per full tank and minimum refills; GRD-0012 is a circular fuel-supply/cost feasibility problem. Shared fuel vocabulary does not make the contracts equivalent. |
| `CDA-HEAP-0026` vs cross-array pair-sum tasks | **DISTINCT top-k pair-sum enumeration** | HEAP-0026 returns the k largest sums across all cross-array pairs, allowing many candidate target sums and ranking combinations. Exact-target pair counting/existence tasks in Hashing/Two Pointers ask different predicates and outputs. |
| `CDA-HEAP-0029` vs HSH-0028 | **DISTINCT aggregate/state operation** | Both have mutable collections, but HSH-0028 exposes ADD/REMOVE/COUNT/DISTINCT frequency queries; HEAP-0029 supports arbitrary deletion plus a median order statistic. A shared multiset update does not make their query contracts duplicates. |
| `CDA-HEAP-0030` vs `HEAP-0010` | **Previously logged binary/d-ary generalization** | Retained the earlier pass-14 disposition: d-ary merge generalizes binary rope merging; owner decides whether the binary foundation specialization is worth a separate problem. |
| `CDA-HEAP-0032` / `HEAP-0033` | **No same-contract comparator identified** | Array deviation minimizes a max-minus-min range under parity-constrained doubling/halving operations; team performance chooses up to k engineers and maximizes speed sum times minimum efficiency. Different domains and objectives. |
| `CDA-HEAP-0035` vs `HEAP-0028` | **Previously logged distinct k-way merge contracts** | HEAP-0028 merges sorted numeric runs with one current record per run; HEAP-0035 merges timestamped event sources and specifies stable source-index/within-source tie ordering. Preserve the distinct payload/event contract. |

### Review boundary and next continuation

All 35 Heap/Priority Queue records were inspected. The new high-confidence duplicate candidate is HEAP-0031/GRD-0018; HEAP-0024/DP-0100 remains blocked until DP-0100 is finalized. All prior heap comparisons were preserved rather than repeated. No problem records were changed, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: Greedy Algorithms (45 records) is the next topic in the tracker. Compare it with Heap scheduling/selection, Sliding Window grouping, Sorting, Binary Search, and DP; preserve prior pair decisions and avoid repeating them.


## Duplicate adjudication pass 29 — Greedy Algorithms topic review (2026-11-25)

### Scope

Reviewed all 45 Greedy Algorithms records CDA-GRD-0001 through CDA-GRD-0045 across five packs. Compared against Heap/Priority Queue, Sliding Window, Strings, Stacks/Queues, Two Pointers, Binary Search, Recursion/Backtracking, and relevant DP candidates. Previously logged Heap-0031/Greedy-0018 was preserved as an existing decision and is not counted as a new adjudication here.

### New duplicate candidates

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-GRD-0012` vs `CDA-SQ-0026` | **DUPLICATE CANDIDATE — one circular fuel-tour problem** | Both use per-station fuel supply and fuel cost to reach the next station, and return the smallest starting index that completes the circular route or -1. The data model, objective, and tie rule match; retain one canonical question and teach greedy/two-pointer implementations as methods. |
| `CDA-GRD-0015` vs `CDA-SQ-0029` | **DUPLICATE CANDIDATE — same remove-k-digits task** | Both remove exactly k digits from a non-negative decimal string to minimize the remaining number, strip leading zeroes, and return 0 when empty. Monotonic-stack technique is an implementation choice, not a different problem. |
| `CDA-GRD-0039` vs `CDA-BS-0034` | **DUPLICATE CANDIDATE — recommend BS-0034 canonical** | Both choose exactly k sites from sorted distinct integer coordinates on a line to maximize the minimum pairwise distance and return that maximum. Greedy feasibility plus binary search is the same core contract. |
| `CDA-GRD-0041` vs `CDA-SQ-0041` | **DUPLICATE CANDIDATE — same minimum-insertion parentheses task** | Both accept a string containing only '(' and ')' and return the minimum number of inserted parentheses required to make it balanced. No distinct constraint or output is stated. |
| `CDA-GRD-0043` vs `CDA-STR-0007` | **DUPLICATE CANDIDATE — recommend STR-0007 canonical** | Both delete lowercase characters until every remaining character has a distinct positive frequency and minimize the number of deletions; complete examples confirm the same frequency-reduction objective. |
| `CDA-GRD-0018` vs `CDA-HEAP-0031` | **Previously logged duplicate candidate — retained, not re-adjudicated** | Both schedule unit-time jobs under deadlines, at most one per slot, maximizing total profit/score. Pass 28 already recommends GRD-0018 canonical. |

### Blocked likely overlaps / related contracts

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-GRD-0011` vs `CDA-DP-0040` | **BLOCKED / likely duplicate candidate** | GRD-0011 minimizes jumps to reach the final array index when each value is a maximum jump length. DP-0040 is titled “Minimum Jumps to Reach End via DP” but its prompt is a generic DP placeholder. Finalize the DP contract before deciding whether it has a different jump model or reachability convention. |
| `CDA-GRD-0040` vs `CDA-RB-0052` / `CDA-DP-0095` | **RELATED contiguous partition vs unrestricted worker assignment; DP comparison blocked** | GRD-0040 partitions an ordered non-negative sequence into at most k contiguous groups, minimizing the maximum group sum. RB-0052 assigns positive jobs in any order to identical workers and minimizes maximum workload. Contiguity and assignment restrictions make these different contracts. DP-0095 is unfinished and must specify whether its jobs are ordered/contiguous before comparison. |
| `CDA-GRD-0023` vs `CDA-GRD-0032` | **RELATED backward feasibility calculation** | Both compute minimum initial resource needed to complete tasks/projects in a fixed order. GRD-0023 models per-task energy consumption and a minimum pre-task energy threshold; GRD-0032 models net capital gain/loss and a pre-project capital threshold. They share a backward recurrence but have different input semantics; retain only if both models add distinct learning value. |
| `CDA-GRD-0036` vs `CDA-DP-0031` | **RELATED LIS reduction / DP contract unfinished** | Non-crossing bridges reduce to a longest increasing subsequence after sorting one bank coordinate and carefully handling ties on the other. DP-0031 is an unfinished LIS-length placeholder. Keep as a geometry/application specialization only if its bridge crossing/tie contract is intentionally taught separately. |
| `CDA-GRD-0038` vs `CDA-GRD-0044` | **RELATED unweighted vs weighted median equalization** | GRD-0038 minimizes total unit-cost absolute adjustment and chooses a median height; GRD-0044 minimizes weighted absolute adjustment with per-position positive weights and reports an optimal weighted-median target. Weighted costs generalize the unweighted case. |
| `CDA-GRD-0016` vs `CDA-GRD-0022` | **RELATED interval-covering greedy patterns** | GRD-0016 chooses the fewest points/arrows to hit every closed target interval. GRD-0022 chooses the fewest tap intervals to cover the continuous garden [0,n]. Both are minimum interval-covering problems, but their target sets and coverage contracts differ. |

### Distinct contracts confirmed

- GRD-0009 maximizes the number of cross-set applicant/role pairs within tolerance, with potentially unequal set sizes. TP-0040/BS-0047 minimize the maximum difference while pairing every element of one or both equal/unequal-sized arrays. Different matching cardinality and optimization objective.
- GRD-0014 requires every occurrence of a character to belong to one segment (partition labels). STR-0068 only requires no repeated character within each segment; a character may occur in multiple segments. The predicates are different.
- GRD-0017 minimizes arbitrary swaps needed for every prefix of a bracket string to be balanced; GRD-0045 moves all opening brackets before all closing brackets. The latter is a stronger final arrangement, not the same minimum-swap predicate.
- GRD-0029 permits adjacent swaps to group ones; SW-0032 permits arbitrary swaps. Adjacency changes the minimum cost and problem contract.
- GRD-0008 uses a fixed maximum travel range on a linear route; HEAP-0024 selects among stations with variable fuel quantities. GRD-0012's circular fuel supply/cost route is a separate feasibility problem.
- GRD-0020 minimizes total waiting for one server; GRD-0034 minimizes total completion/waiting cost for multiple identical servers; HEAP-0025 assigns online arriving tasks to weighted servers. Different server and arrival models.
- GRD-0028 selects the maximum number of courses with durations/deadlines, whereas HEAP-0031 selects unit-time jobs for maximum profit. Different cardinality vs profit objectives.
- GRD-0026 maximizes the number of events attended across days; HEAP-0020 assigns delayed meetings to rooms and reports the most-used room. Different scheduling outputs.
- GRD-0040's minimum maximum contiguous-group sum is not the same as BS-0035's maximum minimum piece sum. Both binary-search a partition threshold but optimize opposite quantities.
- GRD-0045's all-open-brackets-first target differs from SQ-0041/GRD-0041's minimum insertion count to make each prefix valid.

### Manual content-QA findings

Across the five Greedy packs, 38 of 45 second-example explanations use the same generic sentence (“This second example exercises a different boundary or tie condition under the same decision rule.”) rather than explaining the actual sample. The sample inputs/outputs are not all duplicates, but these explanations are editorial placeholders and must be replaced before acceptance. No sample or problem content was edited during this audit.

### Review boundary and next continuation

All 45 Greedy records were inspected. Five new duplicate candidates were identified (GRD-0012/SQ-0026, GRD-0015/SQ-0029, GRD-0039/BS-0034, GRD-0041/SQ-0041, GRD-0043/STR-0007); GRD-0018/HEAP-0031 remains the previously logged candidate. Two DP comparisons remain blocked by generic placeholders. No problem records were changed, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: Dynamic Programming (100 records) is the next planned topic. The current DP packs contain many generic authoring prompts rather than complete problem contracts; classify overlaps as blocked where the actual input/output semantics remain unspecified, and do not treat titles alone as final duplicate proof.


## Duplicate adjudication pass 30 — Dynamic Programming inventory and blocker audit (2026-11-25)

### Scope and completeness finding

Inspected all 100 Dynamic Programming records CDA-DP-0001 through CDA-DP-0100 across ten packs and compared the topic/title inventory against previously reviewed Recursion/Backtracking, Strings, Greedy, Heap, Trees, Binary Search, and other candidate topics.

**A full semantic duplicate adjudication cannot be completed for this topic yet because all 100 records are authoring placeholders, not complete problem drafts.** The structural inspection found:

- 100/100 statements begin with generic “Create an original solution for the following dynamic-programming task” instructions rather than a standalone problem statement.
- 100/100 have empty `inputFormat` and `outputFormat` fields.
- 100/100 examples contain pending prompt-authoring text rather than concrete input/output examples.
- 100/100 have all four reference-solution languages marked PENDING.
- 100/100 editorials are generic state/recurrence guidance, not a problem-specific editorial.
- The pack contracts therefore do not establish input domains, bounds, exact output semantics, edge cases, or executable solution behavior. Title similarities are evidence for a blocked comparison only, not proof of duplication.

This is a significant authoring-completeness blocker. The records must be fully authored before a definitive duplicate decision, acceptance review, or execution validation. No attempt was made to fill these contracts in this duplicate-audit pass.

### High-priority blocked cross-topic overlaps

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-DP-0001` vs `CDA-RB-0020` | **BLOCKED / likely duplicate** | Both titles describe counting staircase routes using one- or two-step moves. RB-0020 has a complete recurrence/output contract; DP-0001 has no input/output contract. If DP-0001 uses the same move set and counts distinct sequences, it is the same task with a DP label. |
| `CDA-DP-0023` vs `CDA-RB-0051` | **BLOCKED / possible overlap** | “Equal-Sum Partition” may mean a two-subset split, while RB-0051 partitions every position into K non-empty equal-sum subsets. DP-0023's K, subset cardinality, and witness/boolean output are unspecified. |
| `CDA-DP-0026` vs `CDA-RB-0053` | **BLOCKED / likely duplicate** | Both titles indicate counting +/− sign assignments that reach a target. RB-0053 specifies non-negative values and position-distinct assignments; DP-0026 has no finalized contract. |
| `CDA-DP-0040` vs `CDA-GRD-0011` | **BLOCKED / likely overlap** | Both titles describe minimum jumps to reach the end. GRD-0011 has the standard maximum-jump-length array contract; DP-0040 does not state whether its jump lengths, landing costs, reachability, or output differ. |
| `CDA-DP-0041` vs `CDA-STR-0039` | **BLOCKED / likely same objective** | Longest common substring length appears in both titles. STR-0039 is a fully specified contiguous-substring problem; DP-0041 is an unfinished placeholder. Confirm whether both use two strings and contiguous matching. |
| `CDA-DP-0042` vs `CDA-STR-0009` | **BLOCKED / likely same objective** | Both titles concern minimum insertions to make a string a palindrome. STR-0009 is complete; DP-0042's character model, insertion rules, and output contract are missing. |
| `CDA-DP-0043` vs `CDA-STR-0028` | **BLOCKED / likely same objective** | Both titles concern minimum deletions to make two strings equal while preserving order. DP-0043 has no finalized cost/output semantics. |
| `CDA-DP-0045` vs `CDA-STR-0016` | **BLOCKED / likely same objective** | Both titles describe counting distinct subsequences. Need to establish whether the DP task counts all distinct subsequence strings or subsequences equal to a target; STR-0016 is target-specific. |
| `CDA-DP-0046` vs `CDA-STR-0027` | **BLOCKED / likely same objective** | Both titles are wildcard pattern matching. The wildcard grammar, escape rules, and whole-string/substring semantics must be finalized before a duplicate decision. |
| `CDA-DP-0048` vs `CDA-STR-0017` | **RELATED weighted vs unit-cost edit distance** | STR-0017 uses single-character insertion, deletion, and replacement with unit costs. DP-0048 explicitly says weighted operations, which may generalize it; exact operation weights and allowed operations are unspecified. |
| `CDA-DP-0049` vs `CDA-STR-0025` | **BLOCKED / likely same objective** | Both titles are longest palindromic subsequence. DP-0049's input/output and character contract are absent. |
| `CDA-DP-0050` vs `CDA-RB-0041` / `RB-0042` | **RELATED minimum cuts vs enumeration/exact-K partition** | RB-0041 enumerates every palindromic partition; RB-0042 asks for exactly K pieces and one witness. DP-0050's minimum-cut objective is a distinct optimization output, though it uses the same palindrome partition structure. |
| `CDA-DP-0051`–`DP-0054` vs `CDA-RB-0043` / `RB-0050` | **BLOCKED / word-break family overlap** | DP titles cover feasibility, minimum word count, segmentation count, and minimum-cost construction. RB-0043 enumerates every dictionary segmentation with word reuse; RB-0050 enumerates with each dictionary word at most once. DP dictionaries, word reuse, costs, and outputs are not specified. |
| `CDA-DP-0055` vs `CDA-STR-0026` | **BLOCKED / likely same objective** | Both titles indicate interleaving strings. Need the exact source/target contract and character rules to decide. |
| `CDA-DP-0064` vs `CDA-RB-0058` | **BLOCKED / likely duplicate** | Both concern counting full Boolean-expression parenthesizations that evaluate to true. RB-0058 specifies T/F operands, &, |, ^ operators, and modulo 1,000,000,007; DP-0064 has no operator grammar or output contract. |
| `CDA-DP-0068` vs `CDA-RB-0048` | **BLOCKED / possible relation only** | RB-0048 enumerates numeric results for every parenthesization of +, −, * expressions. DP-0068 counts ways to parenthesize products. The operator domain, operand model, and requested result differ or are unknown; do not merge based on interval-DP technique alone. |
| `CDA-DP-0082` vs `CDA-RB-0060` | **BLOCKED / likely duplicate** | Both titles count paths in a directed acyclic graph. RB-0060 specifies source/destination paths and modulo 1,000,000,007; DP-0082 has no graph, endpoint, parallel-edge, or modulus contract. |
| `CDA-DP-0095` vs `CDA-RB-0052` / `CDA-GRD-0040` | **BLOCKED / unresolved worker partition family** | RB-0052 assigns jobs in any order to K workers and minimizes maximum workload. GRD-0040 partitions an ordered sequence into at most K contiguous groups. DP-0095 only says “Partition Jobs among K Workers”; it must state whether jobs are ordered/contiguous and whether worker assignments may be arbitrary. |
| `CDA-DP-0100` vs `CDA-HEAP-0024` | **BLOCKED / likely duplicate** | Both titles describe minimum refueling stops. HEAP-0024 specifies variable fuel amounts at stations and minimum stops to reach a target; DP-0100 has no station, tank, or starting-fuel contract. |

### Additional DP family relationships to preserve

- DP-0004 maximum non-adjacent sum is a linear-array adjacency model; TB-0073 is a weighted independent-set problem on tree parent-child edges. Related recurrence pattern, different graph topology.
- DP-0024 counts subsets with a target sum; RB-0026 enumerates unique target-sum combinations using each input position once. Count vs enumeration are different outputs.
- DP-0027 unbounded knapsack optimizes value under a capacity; RB-0025 enumerates all combinations summing to a target with reusable positive candidates. Optimization vs enumeration differs.
- DP-0031 LIS is a sequence subsequence task; GRD-0036 non-crossing bridges reduce to LIS after sorting coordinates, an application specialization. DP-0033 longest bitonic subsequence is not the same as ARR-0062/TP-0033's longest contiguous mountain segment.
- DP-0091 minimum-cost assignment differs from RB-0056's count of all perfect assignments; DP-0093 Hamiltonian-path count differs from RB-0036's one-path witness; DP-0094 minimum-cost TSP tour differs from RB-0039's Hamiltonian-cycle count.
- DP-0071–DP-0080 form a stock-trading family (one transaction, unlimited, cooldown, fee, at most K, two transactions, state limit, weighted trades, mandatory rest days, cooldown+fee). These may be meaningful constraints/specializations, but no transaction timing, fee, cooldown, state, or output contracts exist yet. Do not adjudicate internal duplicates from titles alone.
- DP-0001/0002, DP-0021–0030, DP-0041–0060, DP-0061–0070, DP-0071–0080, and DP-0081–0100 also contain multiple familiar recurrence families whose actual input and output definitions remain absent. Their current generic prompts are not sufficient for a complete topic audit.

### Template/technical QA blockers

- The entire DP batch 008 (DP-0071–0080, stock-trading tasks) uses a generic “bitmask to represent a selected subset” instruction. This appears incongruous with the named stock-state problems and needs problem-specific state design rather than a copied subset-selection template.
- DP-0041 “Longest Common Substring Length” is placed under an “interval DP over subranges” instruction, which does not obviously fit the standard prefix/pair-of-indices recurrence. This should be reviewed when authoring the real prompt/editorial.
- The same broad generic recurrence instructions recur across multiple unrelated task families (grid paths, knapsack, string matching, interval DP, stock trading, graph paths, and bitmask assignment). These are not substitutes for task-specific contracts or editorials.

### Review boundary and next continuation

The title inventory of all 100 DP records is inspected, but **the semantic duplicate audit for Dynamic Programming is NOT COMPLETE** because 100/100 records lack complete problem contracts, examples, editorials, and executable reference solutions. The overlaps above remain blocked until each DP record is fully authored. No DP problem record was edited, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: continue with the next authored topic that has complete enough contracts for meaningful comparison (Graphs currently has 0/80 drafts, so it cannot yet receive a record-level audit). Preserve all DP blocker pairs and revisit them only after their counterpart contracts are finalized.


## Duplicate adjudication pass 31 — Graphs title/placeholder audit (2026-11-25)

### Scope and completeness finding

Inspected all 80 graph candidate records CDA-GRAPH-0001 through CDA-GRAPH-0080 across eight packs. The pack-level structural inspection found 80/80 generic graph-authoring statements, 80/80 empty inputFormat fields, 80/80 empty outputFormat fields, 80/80 pending examples, and 80/80 four-language reference-solution sets marked PENDING. Consequently, the Graphs semantic duplicate audit is **not complete**: the records do not yet define graph direction, weight/multigraph rules, vertex numbering, edge semantics, source/target behavior, output/witness requirements, numeric bounds, or tie rules sufficiently for final adjudication.

The progress tracker's topic allocation table still says Graphs 0/80 despite eight graph packs and 80 candidate IDs being present. This is a tracker inconsistency; the candidate inventory and publication state must not be inferred from that stale allocation row. No count was silently changed in this pass.

### High-priority internal duplicate candidates / technique variants

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-GRAPH-0017` vs `GRAPH-0018` | **BLOCKED / likely duplicate** | “Determine Whether an Undirected Graph Is Bipartite” and “Assign Two Teams Without Conflict” usually express the same two-colorability/partition feasibility predicate. GRAPH-0018's actual output (YES/NO vs team assignment witness) and constraints are absent. |
| `CDA-GRAPH-0020` / `GRAPH-0021` / `GRAPH-0079` | **RELATED bridge/articulation family; likely overlap** | GRAPH-0020 counts bridges; GRAPH-0021 lists bridges; GRAPH-0079 finds bridges and articulation points in a multigraph. Count vs list is an output variant; the combined multigraph task may generalize both, but parallel-edge and disconnected-graph semantics must be defined. |
| `CDA-GRAPH-0022` vs `GRAPH-0024` | **BLOCKED / likely duplicate algorithm variants** | Both identify strongly connected components, one using Kosaraju and one Tarjan. Unless the output or constraints differ, these are one SCC problem with two algorithm methods. |
| `CDA-GRAPH-0025` vs existing topological-order exercise | **LEGACY INVENTORY OVERLAP RISK** | GRAPH-0025 asks for a topological order using DFS finishing times. The progress note says existing course-schedule/topological-order exercises were inspected and direct restatements avoided, but no exact contract is recorded here. Verify the legacy exercise before claiming uniqueness. |
| `CDA-GRAPH-0026` vs existing directed-cycle exercise | **LEGACY INVENTORY OVERLAP RISK** | GRAPH-0026 detects a dependency cycle and returns a witness. The progress note identifies an existing directed-cycle exercise; determine whether that exercise returns a cycle witness or only a boolean before treating this as distinct. |
| `CDA-GRAPH-0027` vs `CDA-DP-0082` / `CDA-RB-0060` | **BLOCKED / likely same DAG path-count objective** | All titles indicate counting directed paths in a DAG. RB-0060 has a concrete source-to-destination, memoized DFS, modulo contract; DP-0082 and GRAPH-0027 are generic placeholders. The graph candidate must state whether it counts all paths, paths between specified terminals, or path lengths. |
| `CDA-GRAPH-0035` vs `CDA-DP-0085` | **BLOCKED / likely same one-free-edge shortest-route task** | Both titles describe a cheapest/shortest route using one free edge. Need exact directedness, whether the edge is chosen exactly/at most once, path constraints, and output semantics. |
| `CDA-GRAPH-0036` / `GRAPH-0037` vs `CDA-DP-0084` | **BLOCKED / likely bounded-edge path family overlap** | GRAPH-0036 limits the number of stops; GRAPH-0037 limits edge count; DP-0084 is shortest path with at most K edges. Stops often differ from edges by one and may refer to intermediate vertices, so the exact definition must be finalized before consolidation. |
| `CDA-GRAPH-0044` vs existing redundant-connection exercise | **LEGACY INVENTORY OVERLAP RISK** | GRAPH-0044 identifies redundant edges in a network stream. The progress note says an existing redundant-connection exercise was inspected and direct restatements avoided; the streaming/online contract and whether it returns one or all redundant edges must be checked against the legacy task. |
| `CDA-GRAPH-0045` / `GRAPH-0046` / `GRAPH-0055` / `GRAPH-0078` | **RELATED dynamic-connectivity family; likely overlapping variants** | These maintain component sizes, report component counts after additions, answer offline connectivity queries, or handle edge lifetimes offline. They share DSU/connectivity state but differ by operation sequence, query timing, and deletion/edge-lifetime support. Exact APIs are required before deciding which are distinct. |
| `CDA-GRAPH-0047` vs `GRAPH-0048` | **BLOCKED / same MST objective via Kruskal vs Prim** | Both build a minimum spanning tree. If both return the same tree weight/edge set under the same graph model, they are algorithm variants, not separate logical questions. |
| `CDA-GRAPH-0057` vs `GRAPH-0058` | **BLOCKED / same maximum-flow objective via Edmonds–Karp vs Dinic** | Both compute maximum flow. Keep as separate questions only if one has a genuinely different capacity/network/output contract; otherwise present both algorithms as solution methods. |
| `CDA-GRAPH-0061` vs `GRAPH-0062` | **BLOCKED / general vs Hopcroft–Karp maximum matching** | Both appear to compute maximum bipartite matching; GRAPH-0062 specifies Hopcroft–Karp. The first may be a general/introductory version or a duplicate; graph size, output, and method constraints are unspecified. |
| `CDA-GRAPH-0066` vs `CDA-RB-0036` | **BLOCKED / likely same Hamiltonian-path witness** | Both titles ask for a Hamiltonian path in a small graph. RB-0036 has fixed start/end and returns one path; GRAPH-0066 has no endpoint/output contract. Compare after GRAPH-0066 is finalized. |
| `CDA-GRAPH-0067` vs `CDA-RB-0039` | **BLOCKED / likely same Hamiltonian-cycle count** | RB-0039 counts undirected Hamiltonian cycles with a fixed start and reverse orientations identified. GRAPH-0067 counts Hamiltonian cycles with bitmask DP, but its graph model, orientation treatment, and output are unspecified. |
| `CDA-GRAPH-0068` vs `CDA-DP-0094` | **BLOCKED / likely TSP overlap** | Both appear to solve a traveling-route optimization on a small weighted graph. DP-0094 is a generic TSP minimum-tour placeholder; GRAPH-0068 has no start/end, return-to-origin, completeness, or weight constraints. |
| `CDA-GRAPH-0070` vs `CDA-TB-0031` | **RELATED one-shot vs multi-query LCA** | TB-0031 finds the LCA of two values in one arbitrary binary tree; GRAPH-0070 answers LCA queries in a tree, likely multiple queries. The data model may be a general tree rather than a binary tree, and query count may differ. Do not merge without a finalized contract. |
| `CDA-GRAPH-0074` vs `CDA-TB-0029` | **RELATED scalar diameter vs path witness** | TB-0029 returns the diameter length in nodes of a binary tree. GRAPH-0074 computes a tree diameter and recovers a longest path; general-tree input and path-witness output may justify a distinct task, but should be an intentional extension. |

### Other title-level distinctions / unresolved legacy risks

- GRAPH-0001 through GRAPH-0010 cover graph representation and edge metadata; GRAPH-0002 directly needs comparison with the existing adjacency-list construction exercise, despite the pack-level note claiming direct restatements were avoided.
- GRAPH-0011–0016 cover multi-source BFS, maze/exit search, grid connectivity, flood fill with portals, and component sizes. These are potentially distinct from the listed legacy BFS and component-count tasks, but their movement/adjacency/output contracts are still absent.
- GRAPH-0038/0039 distinguish 0-1 BFS from small-integer-weight shortest paths; the exact weight domain and output need to prevent overlap with the existing Dijkstra/Bellman-Ford exercises.
- GRAPH-0041 edge-disjoint paths, GRAPH-0056 minimum cut, GRAPH-0057/0058 max flow, GRAPH-0059 vertex cut, GRAPH-0060 edge cut, and GRAPH-0063 bipartite vertex cover are related flow/cut/matching concepts but not automatically duplicates; their exact terminal/capacity/witness outputs matter.
- GRAPH-0064 directed Eulerian circuit and GRAPH-0065 undirected Eulerian trail differ by graph direction and circuit/trail conditions.
- GRAPH-0071 path minimum queries, GRAPH-0072 rerooted ancestor queries, GRAPH-0073 tree centroids, GRAPH-0075 all-pairs shortest paths, GRAPH-0076 negative-cycle detection, GRAPH-0077 minimum mean cycle, and GRAPH-0080 biconnected decomposition have no same-contract comparator established from the inspected candidate titles.

### Review boundary and next continuation

The title inventory of all 80 Graphs records is inspected, but **the record-level semantic duplicate audit is NOT COMPLETE** because all 80 are placeholders with no input/output contracts, concrete examples, or executable solutions. The candidate relationships above remain blocked, and the legacy overlap risks require exact comparison with the existing lesson/exercise inventory. No graph records were changed, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: continue with the Tries inventory (20 records) and preserve the Graphs blocker list until the graph contracts and legacy comparisons are completed.


## Duplicate adjudication pass 32 — Tries title/placeholder audit (2026-11-25)

### Scope and completeness finding

Inspected all 20 Trie candidates CDA-TRIE-0001 through CDA-TRIE-0020 across two packs. All 20 are unfinished authoring placeholders: generic “Develop an original problem” statements, empty inputFormat/outputFormat, pending examples, and four-language solutions marked PENDING. The records do not define alphabet/bit width, case/Unicode behavior, duplicate semantics, operation sequences, deletion rules, query results, or complexity constraints. Therefore the Trie semantic duplicate audit is **not complete**; findings below are blocked title-level overlap risks only.

### High-priority blocked overlaps

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-TRIE-0001` vs existing trie insert/search exercises | **LEGACY INVENTORY OVERLAP RISK** | The progress note says existing exercises already cover insert, exact search, and prefix search. The candidate title is “Insert and Search Words with a Trie.” It must demonstrate a genuinely new operation/output or be removed as a restatement; title-level distinction is not established. |
| `CDA-TRIE-0006` vs existing prefix lookup exercise | **RELATED / possible output generalization** | Existing prefix lookup returns existence or prefix match; TRIE-0006 proposes enumerating all words with a given prefix. Enumeration is a broader output, but the exact ordering, limits, and whether existing exercise already lists words must be compared. |
| `CDA-TRIE-0010` vs `CDA-STR-0013` | **LIKELY SAME LOGICAL OBJECTIVE; algorithm-specific specialization** | Both titles ask for the longest common prefix across a set of words/strings. STR-0013 has a complete contract for many lowercase strings. A trie implementation changes the method, not the requested result; retain only as an intentional trie-technique exercise. |
| `CDA-TRIE-0016` vs `CDA-BIT-0020` | **LIKELY SAME MAXIMUM-XOR-PAIR OBJECTIVE** | Both titles ask for the maximum XOR pair; TRIE-0016 specifies a bitwise trie technique, while BIT-0020 is a bit-manipulation candidate. Input width, signedness, pair output, tie-break, and duplicates remain unspecified on both sides, so final adjudication is blocked. |
| `CDA-TRIE-0018` vs `CDA-BIT-0026` | **LIKELY SAME DYNAMIC MAXIMUM-XOR QUERY FAMILY** | Both titles describe dynamic maximum-XOR queries. The trie candidate's limit/filter and update semantics are not finalized; the BIT candidate is also a placeholder. Compare exact operation sets and whether queries restrict values by threshold. |
| `CDA-TRIE-0020` vs `CDA-BIT-0025` | **LIKELY SAME MINIMUM-XOR SPANNING-TREE OBJECTIVE** | Both titles ask for a minimum-XOR spanning tree. The intended vertex/edge metric, connectivity, duplicate integer values, and output (weight vs edge set) must be specified before deciding whether these are duplicates or a specialized trie construction. |

### Related trie-family candidates

- TRIE-0002 (mark complete words/shared prefixes) and TRIE-0004 (count words passing through trie nodes) are different terminal-marker vs subtree/prefix-frequency outputs, but need exact operation/query contracts.
- TRIE-0003 (delete a word without breaking shared prefixes) is a distinct mutation objective from insert/search, though deletion semantics must define duplicate words and pruning.
- TRIE-0005 (longest stored word built one character at a time) is a word-chain/prefix closure objective, not simply longest common prefix.
- TRIE-0007 (Top-K frequent words with a shared prefix) is a combined prefix-filter/frequency-ranking query; it overlaps in technique with heap frequency tasks but adds a prefix restriction.
- TRIE-0008 wildcard trie search is a dictionary membership query under a wildcard grammar, not automatically the same as DP/Strings whole-pattern matching.
- TRIE-0009 one-editable-character search is a dictionary query with a bounded substitution condition, related to STR-0037's exactly-one-edit string comparison but not the same input/output model.
- TRIE-0011 radix path compression and TRIE-0012 compressed-edge insertion/splitting are related radix-trie construction/update tasks, not established duplicates.
- TRIE-0013 lexicographic enumeration is an ordered dictionary traversal; exact output may overlap TRIE-0006 when prefix is empty or absent, but the prefix filter differs.
- TRIE-0014 distinct-substring counting and TRIE-0015 longest repeated substring are suffix-trie objectives; they are different count vs maximum-length queries and require explicit substring indexing/termination rules.
- TRIE-0017 maximum-XOR subarray via prefix trie is distinct from maximum-XOR pair (TRIE-0016) and from HSH-0024 exact-XOR subarray counting: maximum vs exact-target count.
- TRIE-0019 deletable bitwise-trie multiset may overlap HSH-0028's mutable multiset at the operation level, but a trie-specific XOR/order query must be specified to justify the extra structure.

### Review boundary and next continuation

All 20 Trie titles and generic prompt templates were inspected. The global semantic duplicate audit is **NOT COMPLETE** because all 20 records lack actual contracts, examples, and executable solutions. The strongest title-level overlap risks are TRIE-0010/STR-0013 and the bitwise-trie/bit-manipulation pairs TRIE-0016/BIT-0020, TRIE-0018/BIT-0026, and TRIE-0020/BIT-0025; existing insert/search/prefix exercises also require exact legacy comparison. No records were changed, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: Bit Manipulation (30 records), preserving the above Trie overlap risks and the previously blocked HSH-0046/BIT-0018 comparison.


## Duplicate adjudication pass 33 — Bit Manipulation title/placeholder audit (2026-11-25)

### Scope and completeness finding

Inspected all 30 Bit Manipulation candidates CDA-BIT-0001 through CDA-BIT-0030 across three packs. All 30 are unfinished: generic authoring instructions, empty inputFormat/outputFormat, pending examples, and four-language reference solutions marked PENDING. Fixed width, signedness, bit numbering, overflow, shift semantics, integer domain, duplicate handling, and result/tie output are explicitly called out as future decisions but have not been finalized. Therefore the semantic audit is **not complete**; the pairs below remain title-level overlap risks or blocked comparisons.

### Previously blocked Hashing comparison

| Pair | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-BIT-0018` vs `CDA-HSH-0046` | **REMAINS BLOCKED / likely duplicate** | Both titles ask to count index pairs with a target XOR. HSH-0046's exact integer width, signedness, allowed values, index-pair ordering, and output constraints were already incomplete; BIT-0018 has no input/output contract at all. The bitwise technique alone does not create a different logical task. Finalize both numeric domains and whether pairs are index-distinct before deciding. |

### High-priority cross-topic overlap risks

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-BIT-0005` vs existing count-set-bits exercise | **LEGACY INVENTORY OVERLAP RISK** | “Count Enabled Features in a Status Word” appears to count set bits. The tracker says the existing count-set-bits exercise was inspected and direct restatement was intentionally avoided, but the new title remains semantically close. It needs a concrete status-register interpretation or a different query to justify a new task. |
| `CDA-BIT-0009` vs existing single-number-among-pairs exercise | **LEGACY INVENTORY OVERLAP RISK** | “Find the Missing Identifier in a Paired Stream” strongly suggests XOR of values occurring in pairs. The tracker says a single-number-among-pairs exercise was inspected and excluded as a restatement risk. Verify whether the candidate adds a different multiplicity/stream guarantee or is the same unique-among-pairs task. |
| `CDA-BIT-0010` vs `CDA-HSH-0003` / legacy singleton tasks | **RELATED frequency singleton objective** | “Unique Identifier Among Triplicates” differs from a singleton-among-pairs XOR task by multiplicity and bit-count-mod-3 method. HSH-0003 counts singleton values in an arbitrary array and may return count/first witness; exact output semantics are not specified for BIT-0010. |
| `CDA-BIT-0020` vs `CDA-TRIE-0016` | **LIKELY SAME MAXIMUM-XOR-PAIR OBJECTIVE** | Both titles ask for the maximum XOR pair; TRIE-0016 explicitly calls for a bitwise trie. The numeric domain, signedness, duplicate policy, pair output, and tie-break are unspecified, so the algorithm-specific title does not establish a distinct problem. |
| `CDA-BIT-0025` vs `CDA-TRIE-0020` | **LIKELY SAME MINIMUM-XOR SPANNING-TREE OBJECTIVE** | Both titles describe a minimum-XOR spanning tree. The definition of edge weight (XOR of endpoint labels), graph completeness, duplicate values, and output (weight vs selected edges) must be finalized. |
| `CDA-BIT-0026` vs `CDA-TRIE-0018` | **LIKELY SAME DYNAMIC MAXIMUM-XOR QUERY FAMILY** | Both titles describe dynamic maximum-XOR queries. TRIE-0018 adds an “under a limit” phrase; BIT-0026's update/query restrictions are unknown. Determine whether both filter candidates by a threshold or one is unrestricted. |
| `CDA-BIT-0027` vs `CDA-HSH-0024` | **DISTINCT predicate, contract still blocked** | HSH-0024 counts subarrays with XOR exactly equal to a target. BIT-0027 counts subarrays with XOR below a bound. Exact-target equality and threshold inequality are different predicates; BIT still needs width/signedness and bound semantics. |
| `CDA-BIT-0019` vs `CDA-ARR-0074` | **DISTINCT query vs prefix-transform output** | BIT-0019 answers range-XOR queries; ARR-0074 outputs prefix-XOR values. One is query answering over intervals, the other constructs a derived array. |
| `CDA-BIT-0017` vs DP subset/bitmask tasks | **RELATED technique, no duplicate established** | Generating every subset of a small feature set is an enumeration objective. DP-0091 and other bitmask DP candidates optimize/count assignments or state transitions; bitmask representation alone is not a duplicate. |

### Internal Bit Manipulation clusters

- BIT-0001 (read/set/clear/toggle one flag) and BIT-0002 (inspect a fixed-width flag register) are related register-query candidates; the latter needs a concrete set of operations/output not already covered by the former.
- BIT-0003 permission-mask merge and BIT-0004 first-enabled-feature are different bitwise objectives (combine masks vs locate a set bit).
- BIT-0004 and BIT-0007 (remove lowest enabled flag) both involve locating a set bit, but one reports the first enabled position and the other mutates/clears the least significant set bit; exact output semantics decide whether these are distinct foundation tasks.
- BIT-0006 power-of-two check, BIT-0008 consecutive-range mask construction, BIT-0011 rotate, BIT-0012 reverse, BIT-0013 field extraction, and BIT-0014 field update are different bit operations; extraction and update are complementary read/write operations.
- BIT-0015 longest consecutive one-bit run and BIT-0016 smallest number with same popcount optimize different properties (run length vs numeric successor under equal population count).
- BIT-0018 target-XOR pair count, BIT-0020 maximum-XOR pair, BIT-0024 range-constrained maximum XOR, BIT-0026 dynamic maximum-XOR queries, and BIT-0027 below-bound subarray-XOR count share XOR machinery but have different pair/subarray/query predicates.
- BIT-0021 k-th number with a given popcount, BIT-0022 minimize XOR under fixed popcount, and BIT-0023 count restricted bit patterns are distinct selection/optimization/counting objectives.
- BIT-0028 closest mask by Hamming distance, BIT-0029 submask state-transition enumeration, and BIT-0030 disjoint-mask partitioning are different optimization/enumeration tasks; BIT-0030 may overlap future assignment/compatibility DP once its exact objective is defined.

### Review boundary and next continuation

All 30 Bit Manipulation candidates were inspected, but **the semantic duplicate audit is NOT COMPLETE** because all 30 records lack complete input/output contracts, examples, and executable solutions. The prior HSH-0046/BIT-0018 blocker remains unresolved. Existing count-set-bits and single-number-among-pairs exercises require exact legacy comparison. No records were changed, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: Intervals (20 records), then Math and Number Theory (25) and Advanced Algorithms (20), preserving placeholder and overlap blockers.


## Duplicate adjudication pass 34 — Intervals title/placeholder audit (2026-11-25)

### Scope and completeness finding

Inspected all 20 Interval candidates CDA-INT-0001 through CDA-INT-0020 across two packs. All 20 are unfinished authoring placeholders: generic interval-task instructions, empty inputFormat/outputFormat, pending examples, and four-language reference solutions marked PENDING. The exact interval topology (closed/open/half-open), integer vs real coordinates, touching-endpoint semantics, empty intervals, duplicate ranges, event ordering, and output/tie rules are not defined. The semantic duplicate audit is therefore **not complete**; the following are title-level overlap risks only.

### High-priority overlap risks

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-INT-0007` vs `CDA-GRD-0002` | **RELATED / possible duplicate after endpoint rules** | INT-0007 removes the fewest intervals to eliminate overlap, equivalent to selecting a maximum-size compatible subset under standard interval scheduling. GRD-0002 maximizes compatible jobs with a setup gap g. If g=0 and both use the same touching-endpoint rule and output only the count, these may be the same task; a positive setup gap or different output could justify a generalization. |
| `CDA-INT-0008` vs `INT-0014` | **LIKELY SAME INTERVAL-PARTITIONING QUANTITY** | Minimum rooms required for reservations equals peak concurrent interval count under the same endpoint convention. INT-0014 asks for peak concurrent reservations; INT-0008 asks for the minimum number of rooms. These are the same numeric objective under standard interval partitioning, although the output wording differs. |
| `CDA-INT-0015` vs `CDA-HEAP-0019` / `CDA-TP-0023` | **LIKELY SAME SMALLEST-COVERING-RANGE OBJECTIVE** | INT-0015 asks for the smallest range covering selected sorted lists. HEAP-0019 already has a complete k-list shortest inclusive range contract; TP-0023 covers the three-source specialization. If INT-0015 uses one value from every sorted list and the same shortest-range/tie objective, it is a duplicate/generalization. |
| `CDA-INT-0004` / `INT-0005` / `INT-0013` | **RELATED merge/insert/connectivity family** | Merging overlaps, inserting a new interval into a disjoint set, and grouping intervals by overlap connectivity all use the same connected-component/union representation. The outputs (union blocks, updated set, component grouping) differ, but a shared endpoint policy and input guarantees are required to decide whether the first two are separate foundational tasks. |
| `CDA-INT-0016` vs weighted interval scheduling DP candidates | **BLOCKED / likely weighted-scheduling overlap** | “Schedule Weighted Reservations with Compatibility” is the classic weighted interval scheduling objective. The DP inventory does not currently provide a fully authored weighted-interval contract, so compare after relevant DP/Greedy records are finalized. |

### Related but distinct interval objectives

- INT-0001 normalize/compare closed intervals and INT-0002 sort ranges by start boundary are utility operations, not necessarily the same task as merge/overlap detection; exact requested output matters.
- INT-0003 overlap detection for two ranges is a predicate, whereas INT-0004 merges a collection and INT-0006 computes intersections of two sorted collections.
- INT-0006 interval-set intersection differs from array/set intersection because it returns continuous coordinate ranges with endpoint semantics.
- INT-0009 assigns resources to non-overlapping reservations, likely a constructive coloring/assignment witness; INT-0008/0014 return a room count/concurrency scalar. These may share interval-partitioning theory but have different outputs.
- INT-0010 earliest shared availability window is a multi-calendar intersection query; no exact existing contract was identified.
- INT-0011 measures continuous covered length; INT-0012 counts covered integer points. These differ when endpoints are real, open/closed, or adjacent integer ranges touch.
- INT-0017 offline range-coverage queries, INT-0018 dynamic disjoint-range maintenance, and INT-0019 range additions/removals with coordinate compression are distinct query/update models until operation APIs and online/offline requirements are defined.
- INT-0020 maximum-weight segment under interval contributions is a weighted sweep/coverage optimization, not merely total union length (INT-0011) or integer-point count (INT-0012).

### Review boundary and next continuation

All 20 Interval candidate titles and templates were inspected, but **the semantic duplicate audit is NOT COMPLETE** because all 20 records lack final endpoint, coordinate, input/output, example, and solution contracts. The strongest risks are INT-0008/0014 (minimum rooms vs peak concurrency), INT-0015/HEAP-0019/TP-0023 (smallest covering range), and INT-0007/GRD-0002 (interval scheduling). No records were changed, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: Math and Number Theory (25 records), then Advanced Algorithms (20), preserving the current placeholder blockers.


## Duplicate adjudication pass 35 — Math and Number Theory title/placeholder audit (2026-11-25)

### Scope and completeness finding

Inspected all 25 Math and Number Theory candidates CDA-MATH-0001 through CDA-MATH-0025 across three packs. All 25 are unfinished authoring placeholders: generic “Develop an original Codivara problem” statements, empty inputFormat/outputFormat, pending examples, and four-language reference solutions marked PENDING. The mathematical domain, sign/zero rules, bounds, overflow/exactness, modulus conditions, existence behavior, and requested outputs remain undefined. Therefore the semantic duplicate audit is **not complete**; the findings below are title-level overlap risks or blocked comparisons.

### High-priority cross-topic overlap risks

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-MATH-0008` vs `CDA-RB-0016` | **BLOCKED / likely same modular exponentiation task** | Both titles ask to evaluate a modular power. RB-0016 specifies non-negative base/exponent, positive modulus, and least non-negative residue; MATH-0008 has no finalized exponent sign, modulus, inverse, or output contract. If it is ordinary a^e mod m, this is a duplicate; negative exponents/modular inverse semantics could distinguish it. |
| `CDA-MATH-0018` vs `CDA-BS-0007` | **LIKELY SAME INTEGER SQUARE-ROOT OBJECTIVE** | Both titles return the floor integer square root without floating-point approximation. BS-0007 has a complete non-negative integer contract. MATH-0018 should be one canonical square-root problem or introduce a materially different domain/output. |
| `CDA-MATH-0001` vs `CDA-RB-0002` | **RELATED pair GCD vs fold over many values** | RB-0002 recursively computes gcd of two non-negative integers. MATH-0001 computes gcd of many values, which is a fold of the pair operation. Keep both only if the multi-value input and zero/negative semantics are explicit and the pair recursion task remains a deliberate foundation. |
| `CDA-MATH-0017` vs `CDA-RB-0017` | **DISTINCT exact vs modular binomial coefficient** | RB-0017 computes exact C(n,k) using Pascal recursion; MATH-0017 asks for C(n,k) modulo a prime. Numeric limits, modular inverses, and output arithmetic differ. |
| `CDA-MATH-0021` vs `CDA-DP-0011` | **RELATED grid/lattice path counting, not established duplicate** | MATH-0021 counts lattice paths around forbidden cells; DP-0011 counts grid paths with obstacles. The lattice move set, coordinate constraints, number of forbidden points, and modulus may make these the same task or a constrained specialization. Both contracts are incomplete. |
| `CDA-MATH-0023` vs `CDA-DP-0009` | **RELATED general recurrence vs Fibonacci specialization** | MATH-0023 finds the n-th term of a linear recurrence; DP-0009 is Fibonacci with large index. A general recurrence subsumes Fibonacci, but coefficient/input representation and modulus/exactness may create a distinct task. |

### Internal number-theory families

- MATH-0003 primality testing and MATH-0005 generating all primes up to a limit are related sieve/primality tasks, but one returns a boolean for a value and the other enumerates a bounded range.
- MATH-0004 prime factorization with multiplicity and MATH-0011 smallest prime factor for each value share factorization machinery; one emits a full factor multiset and the other returns one minimum factor per input.
- MATH-0006 count positive divisors of one integer and MATH-0009 sum divisors for each query use divisor enumeration/factorization but ask for different aggregates.
- MATH-0006 vs MATH-0019 are not duplicates: counting divisors of a given integer differs from counting integers that have exactly K divisors.
- MATH-0001 GCD and MATH-0007 LCM are related through gcd(a,b)*lcm(a,b)=|ab|, but are distinct outputs and require different overflow/existence semantics.
- MATH-0013 modular inverse, MATH-0014 linear congruence, and MATH-0022 Chinese Remainder Theorem systems are related modular arithmetic operations; they differ in unknown variable count and solvability/uniqueness conditions.
- MATH-0017 prime-modulus binomial coefficient and MATH-0025 combinatorial sum under a composite modulus are distinct because factorial inverses are not generally valid under composite moduli; MATH-0025 needs a fully specified summand and modulus factorization contract.
- MATH-0010 coprime pairs in a range and MATH-0012 subarray GCD queries are different pair-count vs range-query objectives.
- MATH-0015 bounded divisibility equation, MATH-0016 factorial-base trailing zeros, MATH-0018 integer square root, MATH-0020 perfect-power test, MATH-0024 primitive Pythagorean triple counting each have distinct objective families; exact bounds and arithmetic domains are still missing.

### Review boundary and next continuation

All 25 Math and Number Theory titles and generic prompts were inspected. The semantic duplicate audit is **NOT COMPLETE** because all 25 records lack complete input/output contracts, concrete examples, and executable solutions. MATH-0018/BS-0007 is a high-confidence title-level overlap; MATH-0008/RB-0016 and MATH-0021/DP-0011 remain blocked. No records were changed, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: Advanced Algorithms (20 records), then perform a final documentation/status reconciliation without running deferred validators.


## Duplicate adjudication pass 36 — Advanced Algorithms title/placeholder audit (2026-11-25)

### Scope and completeness finding

Inspected all 20 Advanced Algorithms candidates CDA-ADV-0001 through CDA-ADV-0020 across two packs. All 20 are unfinished authoring placeholders: generic “Develop an original Codivara problem” statements, empty inputFormat/outputFormat, pending examples, and four-language reference solutions marked PENDING. Operation sets, static/dynamic semantics, coordinate/index conventions, algebraic requirements, complexity bounds, tie rules, and exact outputs remain unspecified. Therefore the semantic duplicate audit is **not complete**; the findings below are title-level risks or blocked comparisons.

### High-priority overlap risks

| Pair / cluster | Disposition | Evidence / rationale |
|---|---|---|
| `CDA-ADV-0005` vs `CDA-TRIE-0014` | **LIKELY SAME DISTINCT-SUBSTRING COUNT OBJECTIVE** | Both titles count distinct substrings, with suffix automaton vs suffix trie as the named technique. If both return the number of distinct non-empty substrings of one text, they are one logical problem with alternative data structures. The alphabet, substring convention, and output modulus must be finalized. |
| `CDA-ADV-0006` vs `CDA-TRIE-0015` | **LIKELY SAME LONGEST-REPEATED-SUBSTRING OBJECTIVE** | Both seek the longest repeated substring, using suffix array/LCP vs suffix trie. The minimum occurrence count, overlapping occurrence policy, tie-break, and output (length vs substring) must be specified. |
| `CDA-ADV-0004` vs existing KMP/prefix-function lesson/exercise | **LEGACY INVENTORY OVERLAP RISK** | “Match a Pattern Using a Prefix Automaton” is a KMP/prefix-function pattern-matching task. Verify the existing string lesson's exact match-output contract and whether this candidate adds multi-query/streaming semantics. |
| `CDA-ADV-0003` vs existing string pattern-search tasks | **RELATED pattern-matching method variant** | Z-function pattern occurrences and KMP/prefix-automaton matching return pattern positions under similar text/pattern contracts. They are algorithm alternatives unless the output/stream model differs. Compare against STR search tasks when ADV-0003 is finalized. |
| `CDA-ADV-0011` vs `ADV-0013` | **RELATED line-query optimization family** | Li Chao tree supports line insertion/query over a coordinate domain; convex hull trick supports line optimization under monotone or otherwise constrained insertion/query order. These are method variants for a shared min/max line-query objective unless their operation guarantees differ materially. |
| `CDA-ADV-0002` / `ADV-0009` / `ADV-0010` | **RELATED range-query structures; one internal technical contradiction** | Segment tree, lazy segment tree, and sparse-table variants all answer range aggregates/minimums, but support different updates and algebraic assumptions. ADV-0010 says “Dynamic Range Minimum Queries with a Sparse Table Variant”; standard sparse tables are static and do not support arbitrary point updates. The final task must clarify whether updates are absent, restricted, or the structure is not actually a sparse table. |
| `CDA-ADV-0016` vs `CDA-GRAPH-0071` | **RELATED tree-path query structures** | Heavy-light decomposition supports path aggregates (often with updates); GRAPH-0071 uses binary lifting for path-minimum queries. If both are static path-minimum queries on a tree, they overlap in objective but differ in query complexity/aggregation method; if HLD supports updates or arbitrary aggregates, that must be explicit. |
| `CDA-ADV-0017` vs `CDA-GRAPH-0073` | **RELATED centroid objective vs decomposition procedure** | GRAPH-0073 finds tree centroid(s); ADV-0017 finds a centroid and recursively decomposes the tree. Centroid decomposition is a larger algorithm using centroids recursively, not merely returning one centroid. Keep only with explicit decomposition/query objective. |

### Other structure and technique comparisons

- ADV-0001 Fenwick prefix aggregates, ADV-0002 segment-tree range aggregates, ADV-0009 lazy range updates, and ADV-0008 persistent range-kth queries are related range-data-structure techniques. Their update/query APIs, aggregate operations, version semantics, and output contracts must distinguish them.
- ADV-0007 Mo's ordering is an offline query-order optimization; INT-0017 offline range-coverage queries may use offline processing but the aggregate and query semantics are not specified. Technique overlap alone is not duplication.
- ADV-0010's sparse-table claim is incompatible with arbitrary dynamic updates under the standard data structure; treat as a technical authoring blocker until corrected.
- ADV-0012 divide-and-conquer DP optimization and ADV-0013 convex hull trick optimize DP transitions under different mathematical conditions. They may be used on similar recurrences but are not the same task by title alone.
- ADV-0014 implicit treap dynamic string indexing and ADV-0019 randomized treap dynamic set both use treap structures but have different sequence-vs-key ordering, operation APIs, and aggregates.
- ADV-0015 Aho-Corasick counts many pattern matches across texts; trie prefix enumeration and wildcard search do not establish the same multi-pattern occurrence-count contract.
- ADV-0018 NTT convolution is a polynomial/convolution arithmetic objective; modular combinatorics and general multiplication tasks are not exact duplicates without a specified coefficient/modulus contract.
- ADV-0020 CDQ divide-and-conquer dominance queries is an offline multidimensional dominance-count/optimization family; INT-0017 offline range coverage and DP range queries do not establish the same predicate.

### Review boundary and next continuation

All 20 Advanced Algorithms candidate titles and generic templates were inspected, but **the semantic duplicate audit is NOT COMPLETE** because all 20 records lack finalized input/output contracts, examples, and executable solutions. The strongest title-level overlaps are ADV-0005/TRIE-0014 and ADV-0006/TRIE-0015; legacy pattern-search comparison and ADV-0010's dynamic sparse-table inconsistency require follow-up. No records were changed, deleted, merged, accepted, rights-cleared, or published. No validators, compilers, testcase runners, migrations, database operations, or judge changes were performed.

Next: final documentation/status reconciliation for this audit session. Preserve all blocked candidates until their contracts and legacy exercise comparisons are completed; do not run deferred validators.


## Session continuation — Trie legacy comparison prepared (2026-11-25)

The immediate authoring workstream has been narrowed to Tries. Legacy source inspection was completed for:

- `content/dsa/lessons/tries.md` (blob SHA `8d114faca7ef77a4563a79493811b32ef2df5ad6`): insertion, exact search, prefix search, terminal markers, deletion/pruning, child maps, fixed alphabet, shared-prefix behavior, and Unicode caveats.
- `content/dsa/exercises/tries-1.md` (blob SHA `318896562cbeb632bf12b32952e64f5bbecb1e3c`): dictionary prefix lookup with YES/NO output.
- `content/dsa/exercises/tries-2.md` (blob SHA `183c4e722fe985bcc0669719b9e86eadc301909b`): INSERT, exact SEARCH, and PREFIX operation dictionary; directly overlaps TRIE-0001's current scope.
- `content/dsa/interviews/tries.md` (blob SHA `13483f599de48c6036163d5c7ac04d366b0bc9ef`): Trie-vs-hash-set prefix-query discussion.
- `content/dsa/implementations/python/trie_prefix_search.py` (blob SHA `83e311aa515e442f4e3953aee12a2bded3c67aa8`): basic insert/search/starts_with implementation.

Candidate overlap blockers already identified: TRIE-0001 vs existing tries-2 exercise; TRIE-0006 vs tries-1 prefix lookup unless its contract is distinctly word enumeration; TRIE-0010 vs STR-0013 longest common prefix; TRIE-0016 vs BIT-0020 maximum-XOR pair; TRIE-0018 vs BIT-0026 dynamic maximum-XOR queries; TRIE-0020 vs BIT-0025 minimum-XOR spanning tree. No candidate JSON was edited in this session. Next agent must fetch the current two Trie packs and inspect exact titles/schema before authoring. See `docs/DSA_ARENA_NEXT_AGENT_HANDOFF_2026-11-25.md` for the full execution checklist and safeguards.

## Trie continuation — candidate dispositions and first authored contract (2026-11-26)

### Candidate-by-candidate disposition (title/legacy comparison; not a claim that every placeholder has passed semantic adjudication)

| Candidate | Current disposition | Reason / next gate |
|---|---|---|
| CDA-TRIE-0001 | BLOCKED — legacy overlap | Existing tries-2.md covers INSERT, exact SEARCH and PREFIX. Requires materially different scope or owner disposition. |
| CDA-TRIE-0002 | NEEDS CONTRACT / COMPARE | Complete-word terminal markers and shared-prefix metadata are core Trie concepts already taught; retain only with a distinct output objective. |
| CDA-TRIE-0003 | DISTINCT CONTRACT AUTHORED — DRAFT | Multiset multiplicity, remove-one semantics, exact multiplicity, prefix occurrence counts and safe pruning extend beyond the legacy basic exercise. Rights/editorial/technical review remains pending. |
| CDA-TRIE-0004 | RELATED / BLOCKED | Per-node prefix counts may collapse into metadata required by TRIE-0002/0003; define a separate query/output objective. |
| CDA-TRIE-0005 | CANDIDATE FOR AUTHORING | Longest buildable word from a supplied dictionary can be a distinct static selection task; finalize prefix-closure, ties, duplicates and empty-result rules, then compare String candidates. |
| CDA-TRIE-0006 | CONDITIONAL DISTINCT | Existing tries-1.md returns YES/NO for prefix existence. Retain only as deterministic enumeration with specified order, multiplicity and output bound. |
| CDA-TRIE-0007 | NEEDS CONTRACT / CROSS-CHECK | Top-K frequent words under a prefix needs frequency, tie-break and duplicate-entry semantics; compare Hashing/Heap tasks. |
| CDA-TRIE-0008 | BLOCKED — pattern overlap | Compare with existing String wildcard/pattern-matching candidates; define wildcard alphabet, escaping and exact-match semantics. |
| CDA-TRIE-0009 | BLOCKED — edit-distance overlap | One-edit dictionary lookup may overlap String edit-distance tasks; define permitted edit operations and multiplicity. |
| CDA-TRIE-0010 | LIKELY DUPLICATE | Longest common prefix overlaps STR-0013; do not author unchanged. |
| CDA-TRIE-0011 | RELATED TECHNIQUE TASK | Radix compression needs a measurable operation/output contract, not merely a data-structure implementation prompt. |
| CDA-TRIE-0012 | RELATED TO 0011 | Edge splitting is a radix insertion operation; separate only with a materially different objective/API. |
| CDA-TRIE-0013 | RELATED TO 0006 | Whole-dictionary lexicographic enumeration overlaps prefix enumeration mechanics; distinguish scope/output. |
| CDA-TRIE-0014 | LIKELY DUPLICATE | Distinct-substring count overlaps ADV-0005 under alternative suffix structures. |
| CDA-TRIE-0015 | LIKELY DUPLICATE | Longest repeated substring overlaps ADV-0006 pending occurrence/tie/output details. |
| CDA-TRIE-0016 | LIKELY DUPLICATE | Maximum XOR pair overlaps BIT-0020. |
| CDA-TRIE-0017 | BLOCKED CROSS-TOPIC COMPARISON | Maximum XOR subarray has a distinct witness domain from maximum XOR pair; compare Hashing/BIT subarray-XOR candidates and define non-empty/tie rules. |
| CDA-TRIE-0018 | LIKELY DUPLICATE | Dynamic maximum-XOR-under-limit queries overlap BIT-0026. |
| CDA-TRIE-0019 | NEEDS CONTRACT / CROSS-CHECK | Deletable integer multiset differs from static bitwise queries but needs a precise API and comparison with mutable Hashing candidates. |
| CDA-TRIE-0020 | LIKELY DUPLICATE | Minimum XOR spanning tree overlaps BIT-0025. |

### Authored candidate: CDA-TRIE-0003

The contract defines a lowercase English word multiset with ADD, REMOVE, EXACT and PREFIX operations. passCount and endCount invariants are explicit; removal deletes one occurrence only and prunes only zero-count branches. Two examples and five concrete public/hidden test pairs are present, together with editorial, complexity, starter code and Java/Python/C++/JavaScript reference solutions.

The second example and its matching public testcase were manually corrected so PREFIX app reports 3 after inserting two occurrences of apple and one of app. This was content review only; no compiler or testcase runner was invoked.

### Review boundary

Only CDA-TRIE-0003 was authored in this increment. It remains DRAFT / NOT_PUBLISHED and is not accepted or rights-cleared. All other 19 candidates remain untouched. No records were deleted or merged. No validators, compilers, testcase runners, migrations, database operations or judge changes were performed.


## Trie candidate disposition update — 2026-11-26 (TRIE-0005)

**CDA-TRIE-0005 — Find the Longest Stored Word Built One Character at a Time: AUTHORING DISTINCT / DRAFT.** Compared against both authored String packs (CDA-STR-0001 through CDA-STR-0020) and the inspected legacy Trie exercises. No String candidate asks for the longest dictionary entry whose every non-empty prefix is itself a complete dictionary entry. Legacy `tries-1.md` answers independent prefix-existence YES/NO queries; `tries-2.md` exposes mutable INSERT/exact SEARCH/PREFIX operations. This candidate instead performs a static dictionary optimization with a prefix-closure condition and deterministic longest/lexicographic selection. This is a preliminary contract-level distinctness finding, not final human duplicate approval. Rights, editorial and technical review remain pending; no execution or validation performed.
