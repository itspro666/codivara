#!/usr/bin/env python3
"""Deepen the original 12 DSA lesson drafts without changing their review state.

The Markdown remains the authoring source. V23 mirrors the exact lesson bodies into
matching database rows only while status/editorial/source-review states remain draft.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DSA = ROOT / "content/dsa"
MIGRATIONS = ROOT / "backend/src/main/resources/db/migration"
MANIFEST = DSA / "lesson-quality-expansion-v23.json"
MIGRATION = MIGRATIONS / "V23__deepen_dsa_foundation_lessons.sql"

SECTIONS: dict[str, str] = {
"algorithm-analysis": r'''## Advanced reasoning workshop (V23)

### Worked analysis: count the work, not the indentation

Consider a loop that visits every index once and performs constant work at each index. It executes n iterations, so its total work is Θ(n). A second loop that also runs n times after the first adds another n operations; the total is 2n and remains Θ(n). By contrast, when one n-iteration loop is nested inside another and the inner loop completes n times for every outer iteration, the operation count is n × n = n², or Θ(n²). A triangular loop whose inner bound depends on the outer index performs n(n+1)/2 iterations and is also Θ(n²), even though it does not execute n² iterations exactly.

For recursion, write the recurrence before guessing the answer. A binary divide-and-conquer procedure that makes two subproblems of half the size and performs Θ(n) combine work has T(n)=2T(n/2)+Θ(n), which is Θ(n log n). A recursive procedure that reduces n by one and performs constant work has T(n)=T(n−1)+Θ(1), which is Θ(n).

### A repeatable analysis checklist

1. State what n measures: elements, vertices, edges, characters, or numeric magnitude.
2. Count the dominant operations and include preprocessing such as sorting or building an index.
3. Separate best, expected/average, worst and amortized claims; state the assumptions behind each.
4. Count auxiliary memory separately from input storage and returned output.
5. Check recursion depth, allocation overhead and integer-width constraints in the actual language.

A complexity class is not a runtime guarantee. Two Θ(n log n) implementations can differ because of cache locality, allocation, comparator cost, input distribution and constant factors. Use asymptotic analysis to rule out poor scaling, then benchmark representative workloads when practical.''',
"arrays": r'''## Advanced reasoning workshop (V23)

### Why dynamic-array append is amortized constant time

Assume a dynamic array doubles its capacity whenever it becomes full. Most appends write one element. When a resize occurs, the implementation copies all existing elements into a larger buffer. Across n appends, the copied-element counts are bounded by a geometric series such as 1 + 2 + 4 + … + n, which is less than 2n for a power-of-two capacity sequence. The total work across n appends is therefore Θ(n), giving amortized Θ(1) work per append. One particular append can still cost Θ(n); amortized analysis is a sequence guarantee, not a per-operation worst-case guarantee.

### Choosing the operation model

Indexed access is Θ(1) under the usual array-address model. Searching an unsorted array is Θ(n). Inserting at position i generally shifts n−i elements, so it is Θ(n−i), with Θ(n) worst case. Removing an item has the same suffix-shifting issue. A linked list can change links in Θ(1) once the node is known, but finding that node is still Θ(n), and each node adds allocation and pointer overhead.

Before implementing an array algorithm, decide how empty input is handled, whether indices are zero-based, whether duplicates matter, and whether sums can overflow the chosen numeric type. For repeated range queries, prefix sums can reduce each static range-sum query to Θ(1) after Θ(n) preprocessing; frequent updates usually need a different structure.''',
"binary-search": r'''## Advanced reasoning workshop (V23)

### Make the interval invariant explicit

A safe lower-bound search can use a half-open interval [lo, hi). At every iteration, the first possible answer is inside this interval; positions before lo are known to be too small, and positions at or after hi are known to satisfy the lower-bound condition or lie beyond the search domain. Choose mid = lo + (hi - lo) // 2. If a[mid] is smaller than the target, set lo = mid + 1. Otherwise set hi = mid. The interval strictly shrinks, so the loop terminates. When lo == hi, that position is the first index whose value is at least the target, or n if no such position exists.

This formulation handles an empty array naturally: [0,0) is already finished. It also handles duplicates because the equality branch continues searching left rather than returning an arbitrary matching position. Ordinary membership search and lower bound are related but different contracts; the caller must decide whether it needs any match, the first match, or an insertion position.

### Correctness and implementation checks

The sorted-order precondition is essential. Test an empty sequence, one item, target below the minimum, target above the maximum, all-equal values, and a duplicate run spanning the midpoint. Avoid computing (lo+hi)//2 in fixed-width integer environments if the sum might overflow. A loop using hi=mid instead of hi=mid−1 must use the half-open invariant consistently; mixing interval conventions is a common source of infinite loops.''',
"hash-tables": r'''## Advanced reasoning workshop (V23)

### Equality and hashing form one contract

A key type must obey the rule that equal keys have equal hash values. The reverse is not required: two unequal keys may collide and must still be distinguished by equality. If a key is mutated after insertion and the mutation changes its hash or equality behavior, the table may no longer find it in the bucket where it was stored. Prefer immutable keys or fields with stable equality/hash semantics.

### Expected cost is conditional

With a well-distributed hash function and a controlled load factor, lookup, insert and delete are expected Θ(1). This is not an unconditional worst-case guarantee: many collisions can make one operation Θ(n). Resizing reduces the load factor but costs Θ(n) when the table rehashes its entries; implementations amortize that cost over a sequence of updates. Open-addressed tables also need a deletion strategy such as tombstones so that a deleted slot does not prematurely terminate a later search probe.

Use a hash table for repeated membership tests, frequency counts and key-to-value association when expected constant-time access is useful. Consider ordered trees when sorted iteration, predecessor/successor queries or deterministic logarithmic bounds are required. Validate duplicate-key policy, collision behavior, null-key support and worst-case adversarial inputs for the chosen language/runtime.''',
"linked-lists": r'''## Advanced reasoning workshop (V23)

### Pointer updates are small but order-sensitive

In a singly linked list, inserting a new node after a known node requires assigning the new node's next reference to the old successor before replacing the predecessor's next reference. Reversing a list uses three references: previous, current and next. Save next before redirecting current.next to previous; then advance previous and current. If the old next reference is not saved first, the remaining suffix becomes unreachable.

A dummy/sentinel node can simplify operations at the head because the algorithm always updates a predecessor link, even when the real head changes. For deletion, keep a predecessor and bypass the target node. In a garbage-collected language the bypass makes the removed node unreachable; in manual-memory languages the node may also need to be released exactly once.

### Complexity depends on what is already known

Accessing the k-th position is Θ(k) and a full traversal is Θ(n). Insertion or deletion is Θ(1) only after the relevant node/predecessor has been located. A tail pointer makes append Θ(1), but maintaining it correctly after deleting the final node requires care. A singly linked list cannot move backward without extra state. Test empty, singleton, head, tail, consecutive deletion, duplicate values and cycle cases. Floyd's slow/fast pointer method detects a cycle in Θ(n) time and Θ(1) auxiliary space.''',
"queues-and-deques": r'''## Advanced reasoning workshop (V23)

### Ring-buffer model

A bounded circular queue stores elements in an array with a head index and a size (or head and tail indices plus an explicit full/empty distinction). The physical location of logical offset k is `(head + k) mod capacity`. Enqueue writes at the logical tail; dequeue reads at head and advances head modulo capacity. This avoids shifting the remaining elements. A zero-capacity buffer must be rejected or handled explicitly, because modulo zero is invalid.

When head and tail alone are used, equal indices can mean either empty or full; reserve one slot or store a separate size/state flag. For a dynamically growing ring buffer, resizing copies elements in logical FIFO order into a fresh array and resets head to zero. That individual resize is Θ(n), while enqueue remains amortized Θ(1) under geometric growth.

A deque supports operations at both ends. A monotonic deque can maintain candidates for a sliding maximum: remove expired indices from the front and dominated values from the back. Every index enters and leaves at most once, so total processing is Θ(n). The comparison used to discard equal values determines which duplicate index survives and must match the required output contract.''',
"recursion": r'''## Advanced reasoning workshop (V23)

### Prove that recursion makes progress

A recursive definition needs a base case, a smaller subproblem and a combination rule. For factorial, n! = n × (n−1)! for n>0, with 0! = 1. The argument decreases toward zero, so the recursion terminates for non-negative n. For a recursive tree traversal, each call moves to a child; termination follows because a finite acyclic tree has no infinite downward path.

### Estimate work and stack use separately

A recurrence describes total work. The call stack describes simultaneous active calls. A one-branch recursion that decreases n by one has Θ(n) work and Θ(n) stack depth. A balanced divide-and-conquer routine can have Θ(log n) stack depth even when total work is Θ(n log n). Memoization can reduce repeated subproblems, but it adds storage for cached states and the state key must include every variable that affects the answer.

Before using recursion, verify that the input is not adversarially deep enough to overflow the language's call stack. An iterative stack or explicit work queue can make depth management visible. Avoid mutable shared state unless each branch restores it correctly. Test the smallest base cases, a just-above-base case and the maximum documented depth.''',
"sliding-window": r'''## Advanced reasoning workshop (V23)

### Fixed and variable windows have different proof obligations

A fixed-width window of length k moves one position at a time. After the first window is computed, update the aggregate by removing the outgoing item and adding the incoming item. For sums, this is O(1) per shift after O(k) initialization. Check k=0, k=1, k=n and k>n according to the problem's stated contract.

A variable-width window is valid only when its condition supports a safe monotonic movement. For example, with non-negative values, extending a window cannot reduce its sum and removing its leftmost value cannot increase the sum. That property can justify shrinking a window whose sum is too large. With negative values, the same inference fails: adding a negative value can reduce a sum, and removing a negative value can increase it. A two-pointer window cannot be applied merely because the prompt mentions a contiguous subarray.

State the invariant in terms of the current [left,right] range and what the maintained aggregate represents. Decide whether boundaries are inclusive or half-open, update the aggregate exactly once for each entering/leaving item, and handle the empty-window transition. When monotonicity does not hold, consider prefix sums with a monotonic deque, binary search over an answer, or a different dynamic-programming/data-structure approach.''',
"sorting-fundamentals": r'''## Advanced reasoning workshop (V23)

### Properties are part of the sort contract

Stability means that records with equal keys retain their original relative order. In-place describes auxiliary storage, not whether the algorithm mutates the caller's object under every API. Adaptive algorithms can exploit existing order. A comparison sort on arbitrary distinct keys has an Ω(n log n) worst-case comparison lower bound in the comparison model; counting and radix methods avoid that model by using assumptions about key representation or range.

### Select by constraints, not by name recognition

Insertion sort can be useful for small or nearly sorted inputs. Merge sort offers Θ(n log n) worst-case time and stability with a typical Θ(n) auxiliary buffer. Quicksort is often fast in practice, but pivot selection and partition strategy determine behavior; poor partitions can produce Θ(n²) worst-case work. Heap sort gives Θ(n log n) worst-case time with in-place array storage but is not stable in its usual form. Counting sort can be Θ(n+k) for n keys in a bounded range of size k, at the cost of range-dependent storage.

Check whether the records themselves or only keys should be moved, whether stability matters, how duplicates are handled, and whether comparator consistency is guaranteed. Benchmark only after selecting a correct algorithm for the actual key distribution and memory budget.''',
"stacks": r'''## Advanced reasoning workshop (V23)

### Delimiter validation invariant

For balanced brackets, push each opening symbol. On a closing symbol, the stack must be non-empty and its top must be the matching opening type; otherwise the prefix is already invalid. Pop the matching opener. At the end, the stack must be empty. The invariant is that the stack stores exactly the unmatched opening delimiters in their original nesting order. This detects crossed pairs such as `([)]`, which a simple count of each bracket type would miss.

### Monotonic-stack amortized reasoning

For next-greater-element problems, keep indices whose next greater value has not yet appeared. When a new value arrives, pop while the new value satisfies the chosen greater-than relation; each popped index is resolved by the current position. Push the current index afterward. Each index is pushed once and popped at most once, so the total number of stack operations is O(n), even though one iteration may pop many elements. Decide carefully whether equal values should pop (`<` versus `<=`) and whether the answer needs a value, index or distance.

A stack backed by a dynamic array has amortized O(1) push and O(1) pop/peek. Always define behavior on underflow and distinguish a stack's LIFO contract from the implementation chosen underneath.''',
"strings": r'''## Advanced reasoning workshop (V23)

### Text units are not universal

The word “character” can mean a byte, Unicode code point, UTF-16 code unit or grapheme cluster. Python strings are indexed by Unicode code point; Java and JavaScript expose UTF-16 code units at the language string-index level. A displayed emoji sequence may combine several code points. An ASCII-only interview problem can safely use simple character comparisons when that restriction is explicit; general user-facing text may require grapheme-aware iteration and normalization policy.

### Avoid repeated immutable concatenation

If a new immutable string is created on every loop iteration, earlier prefixes may be copied repeatedly. Building n characters this way can result in Θ(n²) copying. Use a builder or collect pieces and join once when constructing substantial text. A two-pointer palindrome check can use O(1) auxiliary space when it only compares positions and skips permitted characters in place; a normalized/filter copy requires O(n) additional storage.

Clarify case folding, punctuation, whitespace, normalization, locale and equality semantics before choosing an algorithm. Do not assume lowercasing is identical to Unicode case folding, or that the number of displayed symbols equals the string's indexed length.''',
"two-pointers": r'''## Advanced reasoning workshop (V23)

### Prove each pointer move is safe

For a sorted array and target sum, begin at the smallest and largest remaining values. If their sum is too small, the left value paired with any value at or before the current right endpoint is no larger, so the current left position cannot participate in a valid pair; advancing left is safe. If the sum is too large, the right value paired with any value at or after the current left endpoint is no smaller, so the current right position can be discarded. The interval of candidate pairs shrinks until a match is found or no pair remains. The proof depends on sorted order and arithmetic that does not overflow.

### Same-direction pointers

A slow pointer can mark the next write position while a fast pointer scans each input item. For in-place duplicate removal from a sorted array, the prefix before slow contains the unique values already retained. The fast pointer advances through every item and slow advances only when a new retained value is found. This gives Θ(n) time and O(1) extra storage.

Do not transfer the sorted two-sum proof to unsorted input. Sorting first changes the cost to O(n log n) and can destroy original-index information unless indices are carried along. For a linked list, slow/fast pointers can detect cycles because the faster pointer eventually laps the slower one in a finite cycle.''',
}


def hx(value: str) -> str:
    return "CONVERT(0x" + value.encode("utf-8").hex() + " USING utf8mb4)"


def main() -> None:
    if len(SECTIONS) != 12:
        raise SystemExit("Expected exactly the 12 original foundational lessons")
    records = []
    for slug, section in SECTIONS.items():
        path = DSA / "lessons" / f"{slug}.md"
        if not path.is_file():
            raise SystemExit(f"Missing lesson source: {path}")
        body = path.read_text(encoding="utf-8")
        marker = "## Advanced reasoning workshop (V23)"
        if marker not in body:
            body = body.rstrip() + "\n\n" + section.strip() + "\n"
            path.write_text(body, encoding="utf-8")
        elif section.strip() not in body:
            raise SystemExit(f"{slug}: V23 marker exists but content does not match canonical section")
        if section.strip() not in body:
            raise SystemExit(f"{slug}: expected V23 section missing after build")
        records.append({
            "slug": slug,
            "status": "DRAFT",
            "editorialStatus": "DRAFT",
            "sourceReviewStatus": "PENDING",
            "sectionSha256": hashlib.sha256(section.strip().encode("utf-8")).hexdigest(),
            "contentSha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
            "contentCharacters": len(body),
        })

    manifest = {
        "schemaVersion": 1,
        "migration": "V23__deepen_dsa_foundation_lessons.sql",
        "status": "DRAFT",
        "reviewRequired": True,
        "topicCount": len(records),
        "lessonCount": len(records),
        "lessons": records,
        "note": "Original first-batch DSA lesson expansions; source and editorial review remain pending.",
    }
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    statements = [
        "-- Codivara DSA lesson depth expansion. Additive draft-only content update.",
        "-- Source and editorial review remain pending; no lesson is approved or published.",
        "-- This migration never changes review state and only updates matching DRAFT rows.",
    ]
    for record in records:
        slug = record["slug"]
        body = (DSA / "lessons" / f"{slug}.md").read_text(encoding="utf-8")
        statements.append(
            "UPDATE dsa_lessons l JOIN dsa_topics t ON t.id=l.topic_id "
            f"SET l.content_markdown={hx(body)} "
            f"WHERE t.slug={hx(slug)} AND l.status='DRAFT' AND l.editorial_status='DRAFT' AND l.source_review_status='PENDING';"
        )
    MIGRATION.write_text("\n".join(statements) + "\n", encoding="utf-8")
    print(f"V23 lesson quality expansion generated: {len(records)} lessons; all remain DRAFT/PENDING")


if __name__ == "__main__":
    main()
