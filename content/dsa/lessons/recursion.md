<!-- status: DRAFT | topic: recursion | level: BEGINNER -->

# Recursion and the Call Stack — DSA lesson

**Editorial status:** DRAFT  
**Primary source candidate:** [MIT OpenCourseWare — 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2008/)  
**Section to verify:** Algorithmic methods and performance analysis

# Recursion and the call stack

A recursive function solves a problem by calling itself on a smaller or simpler input. Every correct recursive design needs a base case and a progress argument showing that each call moves toward that base case.

## Three questions
1. What is the smallest input that can be answered directly?
2. How is the current problem reduced to smaller subproblems?
3. How are the subproblem results combined into the current answer?

## Call-stack cost
Each active call needs stack space for parameters, local variables, and return information. If recursion depth is d, stack space is often O(d), even when the algorithm's non-recursive auxiliary memory is small. Deep recursion may exceed a runtime's call-stack limit.

## Complexity
Write a recurrence before guessing the runtime. A single recursive call on n-1 with constant extra work often yields O(n) time and O(n) stack depth. Divide-and-conquer algorithms may have multiple recursive branches and a combine step; their recurrence must account for all three.

## Recursion vs iteration
A recursive solution can mirror a tree or mathematical definition. An iterative version can avoid call-stack growth by storing the needed state explicitly. Choose based on clarity, constraints, and the language runtime.

## Practice prompt
Compute the sum of an array recursively. Prove termination by showing that each call decreases the remaining length and identify the maximum call depth.

## Advanced reasoning workshop (V23)

### Prove that recursion makes progress

A recursive definition needs a base case, a smaller subproblem and a combination rule. For factorial, n! = n × (n−1)! for n>0, with 0! = 1. The argument decreases toward zero, so the recursion terminates for non-negative n. For a recursive tree traversal, each call moves to a child; termination follows because a finite acyclic tree has no infinite downward path.

### Estimate work and stack use separately

A recurrence describes total work. The call stack describes simultaneous active calls. A one-branch recursion that decreases n by one has Θ(n) work and Θ(n) stack depth. A balanced divide-and-conquer routine can have Θ(log n) stack depth even when total work is Θ(n log n). Memoization can reduce repeated subproblems, but it adds storage for cached states and the state key must include every variable that affects the answer.

Before using recursion, verify that the input is not adversarially deep enough to overflow the language's call stack. An iterative stack or explicit work queue can make depth management visible. Avoid mutable shared state unless each branch restores it correctly. Test the smallest base cases, a just-above-base case and the maximum documented depth.
