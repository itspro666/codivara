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
