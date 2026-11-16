# Interview preparation: Collections, comprehensions and iterators in Python

## Interview question
How do iterables, iterators, comprehensions and generator expressions differ in Python?

## Interview-ready short answer
An iterable can provide an iterator; an iterator yields stateful values until exhausted. Comprehensions build collections, while generator expressions defer producing values and are usually one-shot.

## Detailed technical answer
A `for` loop requests an iterator from its iterable and repeatedly calls `next` until the iterator is exhausted. Lists and dictionaries are reusable collections; a generator object is a stateful iterator. A list comprehension eagerly materializes its result, while a generator expression evaluates incrementally as values are requested. Eager materialization is useful when data must be indexed, reused or inspected; lazy iteration can reduce peak memory for one-pass pipelines. Sets remove duplicates and support membership checks, while dictionaries associate keys with values. Complexity depends on the chosen collection and operation, so state average-case assumptions and measure with realistic data. Do not treat all iterators as restartable or assume lazy evaluation is automatically faster.

## Misconceptions and probing points
- Assuming a generator can be traversed repeatedly like a list.
- Building a full list when a streaming reduction is sufficient.
- Using a set when order or duplicate values are meaningful.
- Using mutable objects as dictionary keys or assuming list membership is constant-time.

## Follow-up questions
1. What happens when `next()` is called on an exhausted iterator?
2. When is a list comprehension preferable to a generator expression?
3. Why must dictionary keys be hashable?
4. How would you process a file that is too large to fit in memory?

## Interviewer intent
Evaluates whether the candidate can choose collection abstractions, reason about eager versus lazy execution and avoid memory or repeated-iteration defects.

## Source basis
- [Python Tutorial — Data Structures](https://docs.python.org/3.15/tutorial/datastructures.html) — §5.1 More on Lists; §5.5 Sets; §5.6 Dictionaries; looping techniques.
- [Python Language Reference — Expressions](https://docs.python.org/3.15/reference/expressions.html) — List displays; comprehensions; generator expressions.
- [Python Library Reference — Built-in Types](https://docs.python.org/3.15/library/stdtypes.html) — Sequence Types; Set Types; Mapping Types.

Questions and answers are original Codivara preparation material. They are not attributed to any named employer. Sources were checked against the Python 3.15.2 documentation snapshot on 2026-11-15; independent editorial review remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Editorial review: PENDING
Code verification status: NOT_APPLICABLE
