<!-- status: DRAFT | topic: algorithm-analysis | level: BEGINNER -->

# Algorithm Analysis and Big-O — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare — 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/)  
**Section to verify:** Course description: performance measures and analysis techniques

# Algorithm analysis and Big-O

## Why complexity matters
Two correct programs can behave very differently when input grows. Complexity analysis describes how an algorithm's resource use changes with input size. It helps compare approaches without depending on one laptop, one compiler run, or one small sample.

## Asymptotic notation
- **O(f(n))** gives an asymptotic upper bound. It is commonly used to describe worst-case growth.
- **Ω(f(n))** gives an asymptotic lower bound.
- **Θ(f(n))** gives a tight asymptotic bound when both upper and lower bounds match.

Ignore constant factors and lower-order terms when comparing asymptotic growth. For example, `3n² + 8n + 4` is Θ(n²). This does not mean constants never matter in production; it means Big-O answers a different question.

## Common growth rates
From slower to faster growth for large n: O(1), O(log n), O(n), O(n log n), O(n²), O(2ⁿ), and O(n!). An algorithm with O(n log n) work often scales better than an O(n²) algorithm, but input constraints and constant factors still matter.

## Time and auxiliary space
Time complexity estimates the number of relevant operations. Auxiliary space estimates extra working memory and should be distinguished from the space occupied by the input itself. Recursive algorithms also consume call-stack space.

## How to analyze code
1. Identify the input-size variable.
2. Count loop iterations or recursive subproblems.
3. Add sequential work; multiply nested independent loop counts.
4. For branches, analyze the relevant case.
5. For recursion, write a recurrence and solve or bound it.

## Common traps
- A nested loop is not automatically O(n²); its bounds may depend on each other.
- Two sequential O(n) loops are O(n), not O(n²).
- Average-case complexity requires an input distribution or explicit assumptions.
- Big-O is not a measurement of wall-clock time.

## Check your understanding
Explain why scanning an array is O(n), while indexed access in an array-backed sequence is usually O(1). State the assumptions behind each claim.

## Advanced reasoning workshop (V23)

### Worked analysis: count the work, not the indentation

Consider a loop that visits every index once and performs constant work at each index. It executes n iterations, so its total work is Θ(n). A second loop that also runs n times after the first adds another n operations; the total is 2n and remains Θ(n). By contrast, when one n-iteration loop is nested inside another and the inner loop completes n times for every outer iteration, the operation count is n × n = n², or Θ(n²). A triangular loop whose inner bound depends on the outer index performs n(n+1)/2 iterations and is also Θ(n²), even though it does not execute n² iterations exactly.

For recursion, write the recurrence before guessing the answer. A binary divide-and-conquer procedure that makes two subproblems of half the size and performs Θ(n) combine work has T(n)=2T(n/2)+Θ(n), which is Θ(n log n). A recursive procedure that reduces n by one and performs constant work has T(n)=T(n−1)+Θ(1), which is Θ(n).

### A repeatable analysis checklist

1. State what n measures: elements, vertices, edges, characters, or numeric magnitude.
2. Count the dominant operations and include preprocessing such as sorting or building an index.
3. Separate best, expected/average, worst and amortized claims; state the assumptions behind each.
4. Count auxiliary memory separately from input storage and returned output.
5. Check recursion depth, allocation overhead and integer-width constraints in the actual language.

A complexity class is not a runtime guarantee. Two Θ(n log n) implementations can differ because of cache locality, allocation, comparator cost, input distribution and constant factors. Use asymptotic analysis to rule out poor scaling, then benchmark representative workloads when practical.
