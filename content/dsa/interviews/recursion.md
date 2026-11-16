<!-- status: DRAFT | topic: recursion -->

# What are the three essential parts of a correct recursive algorithm?

**Status:** DRAFT

## Short answer

A base case, a reduction to smaller subproblems, and a way to combine their results. A progress argument shows that recursive calls reach the base case.

## Detailed discussion

A recursive algorithm needs a base case that returns without another recursive call, a progress step that reduces the problem toward that base case, and a combination step that forms the result from smaller results. A correctness proof often follows the same structure: prove the base case, assume recursive calls solve smaller instances, then show the combination step produces the correct answer. A termination argument must show that the measure of the remaining problem decreases and cannot decrease forever.

For a recurrence such as T(n)=T(n-1)+O(1), the time is O(n) and the call stack is O(n). For divide-and-conquer algorithms, count both the number and size of subproblems and the non-recursive work. Tail-call optimization is language/runtime dependent and should not be assumed in Java or Python.

An iterative implementation may be preferable when recursion depth can exceed the runtime's stack limit, or when explicit control over memory is required. An explicit stack can simulate depth-first recursion.

**Common mistake:** Giving only time complexity and forgetting recursive stack space, or using a base case that does not cover the smallest valid input.


## Follow-up prompts

How do you derive stack-space complexity? When might an iterative solution be preferable?
