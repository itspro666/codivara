from pathlib import Path
import json, hashlib, re
ROOT=Path.cwd(); DSA=ROOT/'content/dsa'
EXP={
'arrays-1': '''## Correctness, proof, and edge-case walkthrough (V27)

**Loop invariant.** Immediately before processing position `i`, `best` is the maximum of the already-processed non-empty prefix `a[0..i)`. Initialize `best = a[0]`; this makes the invariant true before the scan starts and avoids inventing a sentinel that might be smaller than every legal signed 32-bit value. For each remaining value, replacing `best` exactly when the new value is greater preserves the invariant. After the last position, the processed prefix is the whole array, so `best` is the required maximum.

**Why common alternatives fail.** Initializing to zero is wrong when every element is negative. Sorting first changes the task from a linear scan to an unnecessary `O(n log n)` operation. Converting to a set is unnecessary and can obscure the fact that duplicates are harmless: equal values simply leave `best` unchanged.

**Trace.** For `[-9, -4, -7, -12]`, the candidate changes `-9 → -4` and then remains `-4`; no zero sentinel is involved.

**Boundary review.** Verify one element, all-negative values, repeated maxima, values at both signed 32-bit limits, and the largest permitted `n`. The non-empty input constraint is essential; an empty input needs a separately specified result rather than an arbitrary number. Use an integer type that represents the full input domain.

**Complexity proof.** Each element is inspected once, so time is `O(n)`; only the current candidate and loop index are stored, so auxiliary space is `O(1)`.''',
'arrays-2': '''## Correctness, proof, and edge-case walkthrough (V27)

Maintain a write index `w` such that `a[0..w)` contains exactly the distinct values from the scanned prefix, in their original sorted order. Start with `w = 0`. For each scanned value `x`, write it at `a[w]` only when `w == 0` or `x != a[w-1]`, then increment `w`. Because the input is sorted, any value equal to an earlier retained value must also equal the most recently retained value; comparing only with `a[w-1]` is therefore sufficient. Each write targets the current or an earlier position, so unread suffix values are not overwritten.

When scanning ends, the invariant says the prefix of length `w` is exactly the sorted unique sequence. Values after that prefix are outside the logical result and must not be printed. The output contract explicitly reports both `w` and that prefix.

**Failure cases to guard against.** Printing the original `n` elements exposes stale tail values. Comparing with the previous scanned input element rather than the last retained element can mishandle runs after a duplicate has been skipped. Treating an empty array as though it had a first value causes an out-of-range access.

**Boundary review.** Test `n=0`, `n=1`, all values equal, all values distinct, negative values, and duplicates at the beginning and end. Confirm the non-decreasing precondition; this method does not remove arbitrary duplicates from an unsorted array.

**Complexity.** The read and write indices move only forward, giving `O(n)` time and `O(1)` auxiliary space.''',
'binary-search-1': '''## Correctness, proof, and edge-case walkthrough (V27)

Use a half-open search interval `[lo, hi)`, initially `[0, n)`. The invariant is that if the target occurs at an index not yet ruled out, its first occurrence lies in `[lo, hi)`. At each step choose `mid = lo + (hi - lo) // 2`. If `a[mid] < target`, every position at or before `mid` is too small, so set `lo = mid + 1`. Otherwise set `hi = mid`; this preserves `mid` as a possible first occurrence and discards only later positions. The interval strictly shrinks. On termination `lo == hi`; that position is the lower bound. Return it only if it is inside the array and equals the target, otherwise return `-1`.

This lower-bound formulation, unlike an ordinary search that returns immediately on equality, consistently finds the earliest index when duplicates exist. Computing the midpoint as `lo + (hi-lo)//2` also avoids overflow in languages with bounded integer types.

**Trace.** For `[1, 2, 2, 2, 5]` and target `2`, the search continues left after seeing `2` and returns index `1`, not an arbitrary matching index.

**Boundary review.** Include an empty array, a single matching/non-matching value, target smaller than all values, target greater than all values, duplicates spanning the midpoint, and the first/last positions. The sorted non-decreasing precondition must be enforced by the problem statement.

**Complexity.** The remaining interval is halved each iteration: `O(log n)` time and `O(1)` auxiliary space for the iterative version.''',
'linear-search-1': '''## Correctness, proof, and edge-case walkthrough (V27)

Initialize `first = -1` and `last = -1`, then scan indices in increasing order. When `a[i] == target`, set `first = i` only while it is still `-1`, and always assign `last = i`. After processing the first `i` elements, `first` is the smallest matching index seen so far and `last` is the largest matching index seen so far; if no match has appeared, both remain `-1`. The assignments preserve this invariant. After the complete scan, the two values are exactly the first and last occurrences in the full array.

Do not stop after finding the first match: the final index is still unknown. Do not overwrite `first` on later matches. Sorting would destroy original indices and is unnecessary. Because the scan is ordered, the algorithm does not need to retain every matching index.

**Trace.** In `[4, 2, 7, 2, 2, 9, 1]`, target `2` first sets both values to `1`; later matches leave `first` at `1` and move `last` to `4`.

**Boundary review.** Test `n=0`, a one-element match and miss, no matches, one match, all elements matching, and matches at both ends. Indices are zero-based, and the not-found representation is the pair `-1 -1`.

**Complexity.** Exactly `n` values are inspected, so time is `O(n)` and auxiliary space is `O(1)`.''',
'linked-lists-1': '''## Correctness, proof, and edge-case walkthrough (V27)

Use three references: `previous`, `current`, and `next`. Initially `previous` is null and `current` is the original head. Before changing a link, save `current.next` in `next`; then point `current.next` to `previous`, advance `previous = current`, and finally `current = next`. At the start of each iteration, the prefix already visited is reversed and headed by `previous`, while `current` still begins the untouched suffix. Saving `next` before redirecting the link is what keeps the remainder reachable. When `current` becomes null, every original link has been reversed and `previous` is the new head.

The operation changes links, not node values, so duplicate values and the original relative identity of nodes are preserved. In an implementation language with manual memory management, do not free or allocate nodes during this in-place reversal. An iterative solution also avoids recursion-stack growth on a long list.

**Trace.** For `1 → 2 → 3`, the links are redirected in sequence: `1 → null`, then `2 → 1`, then `3 → 2`; the returned head is node `3`.

**Boundary review.** An empty list returns an empty list; a one-node list is unchanged; two nodes reverse once; repeated values must still be emitted the same number of times. Confirm that the output contains exactly `n` values.

**Complexity.** Each node is visited once (`O(n)` time); three references are sufficient (`O(1)` auxiliary space).''',
'merge-sort-1': '''## Correctness, proof, and edge-case walkthrough (V27)

The merge-sort counting proof separates inversions into three disjoint groups: pairs entirely in the left half, pairs entirely in the right half, and cross pairs with one index in each half. Recursive calls count the first two groups. During the merge, both halves are sorted. If `left[i] <= right[j]`, the left value forms no cross inversion with the current right value or any later right value, so it is safe to emit it. If `right[j] < left[i]`, sorted order means `right[j]` is smaller than every remaining left value `left[i..]`; it therefore contributes exactly `mid - i` cross inversions. Add that amount and emit the right value. Every cross inversion is counted once, when its right element is chosen before the remaining left suffix.

The strict comparison matters: equal values do not form inversions because the definition uses `>`, not `>=`. The total can be as large as `n(n-1)/2`, which exceeds a signed 32-bit integer for the stated maximum `n`; use a 64-bit accumulator. The merge buffer must be large enough for the current segment, and the merged range must be copied back before the parent merge.

**Boundary review.** Test empty and one-element arrays, sorted input (zero inversions), reverse-sorted input (maximum inversions), duplicates, negative values, and counts above `2^31-1`.

**Complexity.** The merge tree has `O(log n)` levels and each level processes `O(n)` values, giving `O(n log n)` time and `O(n)` auxiliary merge storage.''',
'hash-tables-1': '''## Correctness, proof, and edge-case walkthrough (V27)

Scan the array from left to right while maintaining a map from each value already seen to its earliest index. At index `i`, let `need = target - a[i]`. If `need` is in the map, its stored index is strictly smaller than `i`, so the two positions are distinct and their values sum to the target. Return the earlier index followed by `i`, matching the output order. If no complement is present, insert the current value and index only if it has not already been stored; preserving the earliest index makes the result deterministic when repeated values occur.

The guarantee that exactly one solution exists means a pair is always found; the implementation should still avoid using the current element to satisfy its own complement. Therefore lookup must occur before insertion. For a pair consisting of two equal values, the first occurrence is stored and the second occurrence finds it. Use a sufficiently wide intermediate type for `target - value` if the input range permits subtraction overflow.

**Boundary review.** Include negative numbers, zero, repeated values, a solution using equal-valued distinct positions, a solution at the first and last indices, and values near the integer limits. Confirm that returned indices are zero-based and ascending.

**Complexity.** Expected map lookup and insertion are `O(1)` each, so expected time is `O(n)` with `O(n)` auxiliary map storage; hash-table worst-case lookup is not a strict constant-time guarantee.''',
'two-pointers-1': '''## Correctness, proof, and edge-case walkthrough (V27)

Place `left` at the first position and `right` at the last. While `left < right`, compare the sum using a wide enough arithmetic type. If the sum is below the target, then the current left value plus every value at or before `right` is no greater than the current sum, because the array is sorted; no pair using this left position can reach the target, so increment `left`. If the sum is above the target, then the current right value plus every value at or after `left` is at least the current sum; no pair using this right position can reach the target, so decrement `right`. If equal, two distinct positions have been found.

The strict loop condition is important: one element cannot be paired with itself. Duplicate values are allowed; they do not invalidate the elimination argument. A pair of equal values can be used only if they occur at two separate indices. The output is a boolean token, not the pair itself.

**Trace.** For `[1, 2, 4, 6, 8]`, target `9`, the first sum is `9`, so the answer is `YES` immediately. For a target smaller than every possible pair, the right pointer eventually crosses the left pointer and the answer is `NO`.

**Boundary review.** Test arrays of length zero and one, two values that exactly meet the target, repeated values such as `[3,3]` with target `6`, negative values, and no-solution cases. Confirm the sorted precondition.

**Complexity.** Each iteration moves one endpoint inward, so there are at most `n-1` iterations: `O(n)` time and `O(1)` auxiliary space.''',
'stacks-1': '''## Correctness, proof, and edge-case walkthrough (V27)

Process the input from left to right. Push each opening delimiter onto a stack. When a closing delimiter appears, it must match the most recently opened delimiter that has not yet been closed: reject immediately if the stack is empty or its top is a different opening type; otherwise pop. This last-in, first-out rule is exactly the nesting rule. Once the scan finishes, the string is valid precisely when the stack is empty. Any non-delimiter character is ignored under this exercise's contract and must not alter the stack.

The invariant after each processed character is that the stack, from bottom to top, contains the opening delimiters encountered but not yet matched, in their original order. A matching close removes exactly the top outstanding opener; a mismatched close violates proper nesting. This catches strings such as `([)]`, where the counts of each bracket type balance but the nesting order is wrong. Counting each bracket type separately is therefore insufficient.

**Boundary review.** Empty input and text without delimiters are valid; a single opener is invalid; a single closer is invalid; adjacent pairs are valid; nested mixed pairs are valid; crossing pairs are invalid; and unmatched openers at end are invalid. Ignore quoted or escaped syntax semantics because the contract says all other characters are ignored.

**Complexity.** Each character is pushed or popped at most once, giving `O(n)` time and `O(n)` worst-case stack space.''',
'prefix-sums-1': '''## Correctness, proof, and edge-case walkthrough (V27)

Define `prefix[0] = 0` and `prefix[i+1] = prefix[i] + a[i]`. By induction, `prefix[k]` is the sum of exactly the first `k` array elements. For an inclusive query `[l,r]`, `prefix[r+1]` contains the sum through `r`, while `prefix[l]` contains the sum strictly before `l`; subtracting cancels that shared prefix and leaves exactly `a[l] + ... + a[r]`. This also explains why the right endpoint uses `r+1` and why the query formula is not `prefix[r] - prefix[l]`.

The array is static, so preprocessing once is appropriate. If values changed between queries, the prefix array would become stale; a Fenwick tree or segment tree would be a different problem. Validate each query with `0 <= l <= r < n` before indexing. Since negative values are allowed, prefix sums are not monotonic and binary search over them is not generally valid.

**Boundary review.** Check a full-array query, a single-element query, a query starting at index zero, a query ending at `n-1`, negative and mixed values, and the smallest legal `n`. Use signed 64-bit storage for the prefix array and output as guaranteed by the stated constraints.

**Complexity.** Building the prefix array takes `O(n)` time; every query is answered with one subtraction in `O(1)`, for `O(n+q)` total time and `O(n)` additional storage.''',
'recursion-1': '''## Correctness, proof, and edge-case walkthrough (V27)

Choose a clear recursive state: `sumFrom(i)` returns the sum of the suffix beginning at index `i`. The base case is `i == n`, which returns zero for the empty suffix. For `i < n`, return `a[i] + sumFrom(i+1)`. Correctness follows by induction on the suffix length. The empty suffix has the correct sum zero. Assuming `sumFrom(i+1)` returns the sum of all values after position `i`, adding `a[i]` returns the sum of the entire suffix from `i`. Therefore `sumFrom(0)` is the array sum.

The base case must be reached before indexing `a[i]`; otherwise an empty array reads past the end. Avoid changing the input or advancing a shared global index in ways that make repeated calls hard to reason about. If the language has a relatively small call stack, a recursive solution at very large `n` may overflow even though its mathematical complexity is linear; this exercise explicitly asks for recursion, so document the runtime's stack limitation and keep the accepted constraint consistent with it. Use a 64-bit result if the maximum possible sum exceeds 32-bit range.

**Boundary review.** Test `n=0` (result zero), one positive value, one negative value, mixed signs that cancel, repeated values, and large magnitudes. Ensure the sum uses every element exactly once.

**Complexity.** There is one recursive call per element plus the base call, so time is `O(n)` and recursion-stack space is `O(n)`.''',
'graph-representations-2': '''## Correctness, proof, and edge-case walkthrough (V27)

The exercise compares two explicit storage conventions rather than constructing a graph. Under the stated undirected adjacency-list convention, each logical edge `(u,v)` is recorded once in `u`'s list and once in `v`'s list; summing list lengths therefore gives `2m`. An adjacency matrix allocates one cell for every ordered pair of vertices, including diagonal positions, so it has `n × n = n²` cells. These are counts of allocated entries/cells, not counts of non-zero values: isolated vertices still contribute rows and columns to the matrix.

The formula depends on the representation definition. A directed adjacency list would store one entry per edge, and a triangular matrix could use a different number of cells; neither convention is used here. For a simple undirected graph, self-loops and duplicate logical edges are outside the usual constraints; if those were permitted, the statement would need to say whether a self-loop contributes one or two list entries. Keep the formula tied to the explicit convention rather than guessing from an implementation.

**Boundary review.** Test `m=0` (zero list entries), one edge (two entries), `n=1,m=0`, sparse and dense legal graph sizes, and large `n`. Compute `n*n` using a 64-bit type after promoting `n`; multiplying in 32-bit and widening afterward is too late to prevent overflow.

**Complexity.** Both counts are closed-form arithmetic expressions, so time and auxiliary space are `O(1)`.''',
'greedy-1': '''## Correctness, proof, and edge-case walkthrough (V27)

Sort intervals by non-decreasing finish time (use start time as a deterministic tie-breaker if desired). Select the first interval, then select each subsequent interval whose start is at least the finish of the last selected interval. The compatibility rule in this problem permits touching endpoints: an interval starting exactly when the previous one finishes is compatible.

**Exchange argument.** Let `g` be an earliest-finishing interval and let an optimal maximum-cardinality solution begin with interval `o`. Since `finish(g) <= finish(o)`, replacing `o` with `g` cannot make any later interval in that optimal solution incompatible: every later selected interval starts at or after `finish(o)`, which is at or after `finish(g)`. Thus there exists an optimal solution containing the greedy first choice. Apply the same argument to the remaining intervals after the chosen finish time; by induction, the entire greedy schedule is optimal. This proof relies on maximizing the number of unweighted intervals, not total profit or weighted value.

**Boundary review.** Empty input selects zero intervals; one interval selects one; intervals that touch at endpoints may both be selected; nested intervals should not be double-counted; same-finish intervals need only one choice when they overlap; and zero or negative start times are valid if permitted by constraints. Treat each interval as the stated half-open scheduling convention `[start, finish)` implied by endpoint compatibility.

**Complexity.** Sorting dominates at `O(n log n)`; the greedy scan is `O(n)`. Storage is `O(n)` when a separate sorted copy is used.''',
'frequency-counting-1': '''## Correctness, proof, and edge-case walkthrough (V27)

The required answer is the smallest index whose character has global frequency one. A single left-to-right pass can count each of the 26 lowercase letters in a fixed-size array. A second left-to-right pass then examines characters in index order and returns the first position whose frequency is exactly one. The counting pass establishes the exact total frequency for every character; the second pass preserves original string order. Thus the first returned position is the first unique character, not merely any character that occurs once.

Do not return the first character whose count is one during the counting pass: a character that appears once in an early prefix may appear again later. The full count must be known before deciding uniqueness. Do not sort the string, because sorting destroys the original indices. The fixed 26-counter approach is valid only because the contract restricts input to lowercase `a` through `z`; a Unicode or unrestricted-character version would need a different counting structure and a carefully defined indexing unit.

**Boundary review.** Check an empty line (answer `-1`), a one-character string, all repeated characters, a unique first character, a unique last character, multiple unique characters, and long strings. Confirm indices are zero-based.

**Complexity.** Two linear scans take `O(n)` time; 26 counters are constant auxiliary storage, so space is `O(1)` under the fixed alphabet assumption.'''
}

# Validate selected file list and enrich source Markdown deterministically.
for slug, addition in EXP.items():
    path=DSA/'exercises'/f'{slug}.md'
    text=path.read_text(encoding='utf-8')
    if '## Correctness, proof, and edge-case walkthrough (V27)' in text:
        continue
    if 'machine_io_candidate: true' not in text[:300]:
        raise SystemExit(f'{slug} is not a machine I/O candidate')
    if '## Guided solution (DRAFT)' not in text:
        raise SystemExit(f'{slug} missing guided solution heading')
    # Put editorial expansion before the publication review checklist where present.
    marker='\n## Editorial checks before publication'
    if marker in text:
        text=text.replace(marker,'\n\n'+addition+marker,1)
    else:
        text=text.rstrip()+'\n\n'+addition+'\n'
    path.write_text(text,encoding='utf-8')

# Build solution Markdown payloads and checksums.
rows=[]
for slug in sorted(EXP):
    body=(DSA/'exercises'/f'{slug}.md').read_text(encoding='utf-8')
    guide=body.split('## Guided solution (DRAFT)',1)[1]
    guide=guide.split('\n## Correctness, proof, and edge-case walkthrough (V27)',1)[0].strip()
    # Include the expansion section as part of the solution record.
    add=EXP[slug]
    solution=guide+'\n\n'+add.split('\n',1)[1].strip()
    m=re.search(r'topic: ([a-z0-9-]+)',body[:300])
    topic=m.group(1)
    rows.append({'slug':slug,'topic':topic,'solutionMarkdown':solution,'sourceSha256':hashlib.sha256(body.encode()).hexdigest(),'solutionSha256':hashlib.sha256(solution.encode()).hexdigest()})
manifest={'schemaVersion':1,'migration':'V27__deepen_dsa_foundational_exercise_solutions.sql','status':'DRAFT','reviewRequired':True,'exerciseCount':len(rows),'exercises':rows}
(DSA/'exercise-quality-expansion-v27.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def hx(s): return 'CONVERT(0x'+s.encode('utf-8').hex()+' USING utf8mb4)'
sql=['-- V27 deepens selected foundational DSA exercise explanations and solution proofs.','-- This migration updates only DRAFT content with source review still PENDING.','-- All editorial text remains DRAFT and must be reviewed before publication.']
for r in rows:
    sql.append('UPDATE dsa_exercises e JOIN dsa_topics t ON t.id=e.topic_id')
    sql.append(f'SET e.solution_markdown={hx(r["solutionMarkdown"])}')
    sql.append(f'WHERE e.slug={hx(r["slug"])} AND t.slug={hx(r["topic"])}')
    sql.append("  AND e.status='DRAFT' AND e.editorial_status='DRAFT'")
    sql.append("  AND EXISTS (SELECT 1 FROM dsa_sources s WHERE s.topic_id=t.id AND s.source_review_status='PENDING');")
( ROOT/'backend/src/main/resources/db/migration/V27__deepen_dsa_foundational_exercise_solutions.sql').write_text('\n'.join(sql)+'\n',encoding='utf-8')
print(f'V27 exercise-quality expansion generated: {len(rows)} topic-specific DRAFT solution workshops')
