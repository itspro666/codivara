#!/usr/bin/env python3
"""Deepen the second batch of DSA lesson drafts with topic-specific reasoning.

The Markdown remains the authoring source. V24 mirrors full Markdown bodies into
matching database rows only while publication/editorial/source-review gates are
still DRAFT/PENDING. It never approves or publishes educational content.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DSA = ROOT / "content/dsa"
MIGRATIONS = ROOT / "backend/src/main/resources/db/migration"
MANIFEST = DSA / "lesson-quality-expansion-v24.json"
MIGRATION = MIGRATIONS / "V24__deepen_dsa_intermediate_lessons.sql"

SECTIONS: dict[str, str] = {
"backtracking": r'''## Advanced reasoning workshop (V24)

### Model the search tree before writing recursion

A backtracking state should contain only the decisions needed to determine which choices remain legal. For a permutation builder, the state can be the current prefix plus a used-position set. At depth k, the prefix has k distinct input positions; choosing an unused position extends it to depth k+1. When the call returns, remove that exact choice and restore the used flag. This apply–recurse–undo sequence is the implementation of the path invariant, not optional cleanup. A `try/finally`-style restoration pattern is useful when a branch can exit early or raise an error.

For subsets, every position has two decisions, include or exclude, so n input positions produce 2ⁿ leaves. For permutations of n distinct items, the leaves number n!, before accounting for the cost of copying each output. Pruning can reduce the visited portion of the tree, but unless a bound proves stronger, the worst-case search remains exponential. If only one solution is needed, stop only after the result is propagated deliberately; if all solutions are required, an early return silently loses valid answers.

### Safe pruning and duplicate handling

A branch may be pruned only when its partial state cannot lead to a valid solution. In a sum-search problem with all remaining values nonnegative, a partial sum already above the target cannot recover; that argument is invalid when negative values remain possible. For repeated values, sorting and skipping an equal value at the same recursion depth can avoid duplicate combinations, but skipping across different depths can remove legitimate solutions. Test no choices, one choice, repeated values, no solution, multiple solutions and constraints near the recursion-depth limit.''',
"binary-search-trees": r'''## Advanced reasoning workshop (V24)

### Carry the whole-subtree ordering constraint

The BST rule is global: every key in a node's left subtree must satisfy the lower bound and be strictly below the node key, while every key in its right subtree must be strictly above the node key and below the upper bound. Checking only a node against its immediate children is insufficient. A recursive validator therefore passes an interval `(low, high)` down the tree. The left call receives `(low, node.key)` and the right call receives `(node.key, high)`. The initial interval must represent the full key domain without accidentally excluding a legal minimum or maximum.

Duplicate handling is a separate contract decision. A strict BST rejects duplicates; a multiset BST may store a count at a node; another design may consistently direct equal keys to one side. Search, insert, delete and validation must all follow the same policy. Do not rely on a language's default comparator when nulls, custom objects or inconsistent ordering are possible.

### Deletion and the height limitation

Deleting a node with two children cannot discard either subtree. Replacing the node with its inorder successor (the smallest key in its right subtree) preserves ordering; then remove that successor from its original location, where it has no left child. The operation costs O(h), where h is tree height. A plain BST can degenerate to h=n after sorted insertion, so O(log n) is not guaranteed. AVL and red-black trees add rotations and balance invariants to bound height. Test empty trees, one node, duplicate policy, deleting root/leaf/one-child/two-child nodes, and a sorted insertion sequence.''',
"binary-trees": r'''## Advanced reasoning workshop (V24)

### Choose a traversal from the information dependency

Preorder processes a node before its children and is useful for copying or serializing a tree. Inorder visits left, node, right and is sorted only when the input is a BST. Postorder finishes both child subtrees before combining their results, which suits height, subtree sizes and expression evaluation. Level-order traversal uses a queue and visits nodes by distance from the root. Choosing a traversal is about when the parent needs child results, not about which traversal looks simplest.

For a node-count height definition, an empty tree has height zero and a leaf has height one. The recurrence is `height(node) = 1 + max(height(left), height(right))`. Under an edge-count convention, the base values differ; never mix definitions inside one API. A full traversal is Θ(n). Recursive depth is O(h), and a skewed tree can make h=n, potentially exhausting a language call stack. An explicit stack or iterative postorder can avoid native recursion limits, although it still uses O(h) auxiliary storage.

### Trees versus general graphs

A tree has no cycles and each non-root node has one parent. A general graph may revisit a vertex through another path, so DFS/BFS needs a visited set. If a tree is represented by parent pointers or shared child references, decide whether it is truly a tree before assuming one visit per node. Test empty and singleton trees, skewed chains, missing children, repeated values and malformed serialization tokens.''',
"bit-manipulation": r'''## Advanced reasoning workshop (V24)

### Masks describe sets of bit positions

For a nonnegative integer x, bit i is set when `(x & (1 << i)) != 0`. Setting a bit uses OR; clearing it uses AND with the complemented mask; toggling it uses XOR. The expression `x & (x - 1)` clears the least significant set bit, so repeated application counts set bits in O(number of set bits) iterations. The least significant set bit can be isolated with `x & -x` under the usual two's-complement integer model.

Bit tricks are bounded by the chosen integer representation. Java `int` is signed 32-bit; Java shifts mask the shift distance, and `>>>` is an unsigned right shift. C++ signed overflow is undefined, and shifting a signed negative value or shifting by an amount at least the width needs special care. JavaScript bitwise operators coerce values to signed 32-bit integers, so they do not directly preserve arbitrary 53-bit safe integers or BigInts; BigInt bitwise operations require BigInt operands. Python integers have arbitrary precision and negative values behave as though they have infinitely many sign-extension bits. State the width and signedness before using complement or high-bit tricks.

### Validate the algebraic precondition

XOR is associative and commutative, and `a XOR a = 0`; this supports finding the unpaired value only when every other value occurs an even number of times and values share the same representation. A bitmask for a subset is compact when the universe is small enough for the machine word or arbitrary-precision type. Test zero, powers of two, all bits set within the stated width, the sign bit, duplicate parity and out-of-range shift positions.''',
"breadth-first-search": r'''## Advanced reasoning workshop (V24)

### Mark a vertex when it enters the queue

In an unweighted graph, BFS explores vertices in nondecreasing distance from the source. When a vertex v is first discovered from u, set `dist[v] = dist[u] + 1` and mark it visited before enqueueing it. Marking at dequeue time permits several predecessors to enqueue v, wasting memory and complicating parent selection. Because the queue is FIFO, the first discovery has minimum edge-count distance; later paths cannot improve it in an unweighted graph.

With adjacency lists, BFS takes O(V+E) time and O(V) auxiliary space, assuming each vertex and edge is processed a bounded number of times. To find distances from the nearest of several starting points, enqueue all sources at distance zero before processing. To reconstruct a shortest path, record the predecessor when a vertex is first discovered. For a grid, convert each legal movement into an implicit edge and validate row/column bounds before indexing.

### Know when BFS is the wrong tool

BFS minimizes the number of edges, not total weight. Different positive edge weights require Dijkstra's algorithm (or another algorithm matched to the weight assumptions). A weighted graph treated as unweighted can return a path with fewer edges but higher cost. For disconnected graphs, unreachable vertices should retain an explicit sentinel such as -1. Test source equals target, isolated vertices, multiple shortest paths, disconnected components, cycles, self-loops and grid boundaries.''',
"counting-radix-sort": r'''## Advanced reasoning workshop (V24)

### Counting sort is a frequency table plus prefix positions

For keys in a known integer range `[min, max]`, allocate `k = max - min + 1` counters and map value x to index `x - min`. Count each value, then either emit each key its recorded number of times or compute prefix sums that identify each key's output range. The complexity is O(n+k) time and O(k) extra space. It is attractive when k is not much larger than n; if the key range is enormous or sparse, a comparison sort or map-based strategy may be more appropriate. Compute the range in a wider type to avoid overflow in `max-min+1`.

A stable counting-sort variant uses cumulative counts as end positions and traverses the input from right to left, placing each record into its final slot and decrementing the count. Right-to-left placement is what preserves the relative order of equal keys. Stability matters when sorting records by multiple fields: stable sorting by a secondary key and then a primary key can produce lexicographic ordering.

### Radix sort depends on stable passes

Least-significant-digit radix sort processes one digit position at a time. Each pass must be stable so that ordering established by less-significant digits is preserved while a more-significant digit is processed. For d passes and base b, a stable counting pass gives O(d(n+b)) time and O(n+b) space. Signed integers need a deliberate normalization or sign partition; treating their bit patterns as ordinary nonnegative magnitudes can place negatives incorrectly. Test empty input, repeated keys, negative values if supported, large sparse ranges, digit-width limits and records with equal keys.''',
"depth-first-search": r'''## Advanced reasoning workshop (V24)

### The meaning of a visited state depends on the problem

For connected components in an undirected graph, start DFS from every unvisited vertex; each new start identifies one component. For reachability from a single source, one traversal is sufficient. For directed-cycle detection, a single boolean visited flag is not enough: use three states—unvisited, active on the current recursion path, and fully processed. An edge to an active vertex is a back edge and proves a directed cycle; an edge to a fully processed vertex does not by itself prove one.

With adjacency lists, DFS is O(V+E) because each vertex is entered once and each adjacency entry is examined once. Recursive DFS uses O(h) call-stack depth, which can become O(V) on a long chain. An iterative stack avoids call-stack exhaustion, but reproducing recursive finishing order may require explicit iterator/frame state rather than simply pushing all neighbors. For undirected cycle detection, the parent edge must be distinguished from a genuine back edge; parallel edges may require edge identifiers rather than only parent vertex identifiers.

### State the graph assumptions

A DFS traversal does not find shortest paths in an unweighted graph; BFS is the appropriate method for that objective. Directed and undirected graphs also have different component and cycle definitions. Test an empty graph, isolated vertices, self-loops, parallel edges, disconnected components, a long chain and cross edges between already completed branches.''',
"dynamic-programming": r'''## Advanced reasoning workshop (V24)

### Derive a DP from a state definition

A dynamic-programming solution starts by defining exactly what a state means. For example, `dp[i]` might be the minimum cost to reach position i, while `dp[i][j]` might be the best result using prefixes of lengths i and j. Write the transition in words first: which smaller states can produce this state, and what decision is being considered? Then state base cases, valid index ranges and the order in which dependencies are computed. Every transition must refer to a state that is already known when it is evaluated.

For a prefix DP, an invariant might be “after processing the first i items, dp[i] stores the optimum for precisely that prefix.” This tells you whether the iteration should move forward or backward. In 0/1 knapsack, updating capacity from high to low prevents the same item from being reused during one iteration; an ascending update changes the problem into unbounded knapsack. That loop direction is part of the mathematical recurrence, not a micro-optimization.

### Analyze storage and reconstruction separately

A two-dimensional DP may use O(nm) time and space. If each row depends only on the previous row, rolling arrays can reduce memory to O(m), but the update order must preserve old values. Returning the optimum value is easier than reconstructing the chosen decisions; reconstruction may need parent choices or the full table. DP is useful when subproblems overlap and an optimal solution has optimal substructure, but it is not automatically faster than a greedy or graph algorithm. Test zero-sized dimensions, impossible states, repeated choices, negative values where allowed, and arithmetic overflow in accumulated costs.''',
"frequency-counting": r'''## Advanced reasoning workshop (V24)

### Separate the frequency invariant from output ordering

After scanning the first i input items, a frequency table should contain exactly the count of each key in that prefix. This invariant is independent of how results are later ordered. A hash map is convenient for a large or unknown key domain; a fixed counter array is simpler when the input domain is small and bounded. For arbitrary strings, define equality and normalization first: case-folded text, raw code points and normalized Unicode strings can produce different groups.

A frequency map does not guarantee deterministic iteration order across all languages or runtimes. If the output contract requires alphabetical order, first-seen order or a tie-break on the key, sort explicitly or maintain a separate order structure. To rank keys by descending frequency with a lexicographic tie-break, the comparator must include both fields. Sorting u distinct keys costs O(u log u), often dominating the O(n) counting pass.

### Avoid invalid counter assumptions

A direct-address counter must check that an input value maps inside the allocated range; otherwise a negative value can become an invalid index or an out-of-bounds access. Counts need a type large enough for n. In streaming systems, exact counts require O(u) state; approximate sketches trade exactness for bounded memory and must not be presented as exact. Test empty input, one distinct key, all-unique keys, tied frequencies, case variants, Unicode forms and very large counts.''',
"graph-representations": r'''## Advanced reasoning workshop (V24)

### Choose a representation by the operations you need

An adjacency list is usually efficient for sparse graphs: it stores O(V+E) entries and iterates a vertex's neighbors in O(degree(v)). An adjacency matrix uses O(V²) space and tests an edge in O(1), but scanning all neighbors takes O(V). An edge list stores O(E) edges and is convenient for sorting or processing every edge once, as in Kruskal's algorithm. There is no universally best representation; choose based on graph density and the dominant operations.

For an undirected graph, each edge is normally recorded in both endpoint lists, so total adjacency entries are 2E (except conventions for self-loops). A directed edge u→v appears only in u's outgoing list. Parallel edges may be preserved in a list or collapsed in a set; a matrix may store only presence, a count or a weight. Self-loop handling and duplicate-edge policy should be explicit. Weighted graphs need a consistent representation for edge weight and direction.

### Validate identifiers and space arithmetic

If external labels are mapped to array indices, build and validate that mapping before indexing. A matrix with V rows and V columns can overflow memory long before an algorithm starts; estimate V² storage using the actual bytes per cell. For adjacency-list traversals, remember that isolated vertices still need entries in the outer list. Test V=0 where permitted, isolated vertices, self-loops, parallel edges, one-way edges, and a dense graph near the documented size limit.''',
"greedy": r'''## Advanced reasoning workshop (V24)

### Turn the greedy claim into an exchange proof

A greedy algorithm needs more than a locally attractive rule. For unweighted interval scheduling, sort by finish time and choose the first interval that does not overlap the last selected one. To justify the choice, take an optimal schedule and compare its first interval with the greedy interval. Since the greedy interval finishes no later, replacing the optimal schedule's first interval with the greedy one leaves at least as much time for every later selected interval. Repeating this exchange yields an optimal schedule that begins with the greedy choice.

A different problem can invalidate the same-looking rule. If intervals have weights/profits, choosing the earliest-finishing interval may sacrifice a high-value compatible interval; weighted interval scheduling is typically solved with dynamic programming. For minimum spanning trees, the cut property provides a different proof: a minimum-weight edge crossing a cut is safe under the theorem's assumptions. Proof techniques are problem-specific.

### Check ties and feasibility

The selection loop must enforce the actual compatibility condition, including whether touching endpoints overlap. Sorting ties should be deterministic if the output must be reproducible, although any tie order may still be optimal for a proven rule. Negative weights, zero-length intervals, equal finish times and infeasible choices can change the details. A useful review method is to search for a tiny counterexample before accepting a greedy heuristic, then state the theorem or exchange argument that rules such counterexamples out.''',
"heaps-and-priority-queues": r'''## Advanced reasoning workshop (V24)

### A heap is a partial order, not a sorted array

In a binary min-heap, every parent key is no greater than either child key. This guarantees that the minimum is at the root, but it does not order siblings or entire levels. Peek is O(1); insert and remove-min are O(log n) because an element moves along a root-to-leaf path. A max-heap reverses the comparison. Array storage uses parent/child index formulas, but those formulas differ between zero-based and one-based conventions—write them down before coding.

Bottom-up heap construction is O(n), not O(n log n). Most nodes are near the leaves and require only a small sift-down; summing their heights gives a linear bound. Repeated insertion of n values costs O(n log n). For the k largest elements, a min-heap of size k can process n values in O(n log k) time and O(k) space; alternatively, sorting all values costs O(n log n) and may be simpler when n is modest.

### Comparator and stability decisions

A priority queue is not stable unless a tie-breaker is included. When equal priorities must preserve insertion order, attach a monotonically increasing sequence number and compare `(priority, sequence)`. A comparator must define a consistent strict ordering; an inconsistent comparator can break heap operations. Do not mutate an item's priority while it is inside a heap unless the heap is updated/rebuilt. Test empty removal, one item, equal priorities, ascending/descending input and the boundary k=0, k=1 and k=n.''',
}


def hx(value: str) -> str:
    return "CONVERT(0x" + value.encode("utf-8").hex() + " USING utf8mb4)"


def main() -> None:
    if len(SECTIONS) != 12:
        raise SystemExit("Expected exactly 12 second-batch lesson drafts")
    records = []
    for slug, section in SECTIONS.items():
        path = DSA / "lessons" / f"{slug}.md"
        if not path.is_file():
            raise SystemExit(f"Missing lesson source: {path}")
        body = path.read_text(encoding="utf-8")
        marker = "## Advanced reasoning workshop (V24)"
        if marker not in body:
            body = body.rstrip() + "\n\n" + section.strip() + "\n"
            path.write_text(body, encoding="utf-8")
        elif section.strip() not in body:
            raise SystemExit(f"{slug}: V24 marker exists but content does not match canonical section")
        if section.strip() not in body:
            raise SystemExit(f"{slug}: expected V24 section missing after build")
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
        "migration": "V24__deepen_dsa_intermediate_lessons.sql",
        "status": "DRAFT",
        "reviewRequired": True,
        "topicCount": len(records),
        "lessonCount": len(records),
        "lessons": records,
        "note": "Second-batch DSA lesson reasoning expansions; source and editorial review remain pending.",
    }
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    statements = [
        "-- Codivara DSA lesson depth expansion batch 2. Additive draft-only content update.",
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
    print(f"V24 lesson quality expansion generated: {len(records)} lessons; all remain DRAFT/PENDING")


if __name__ == "__main__":
    main()
