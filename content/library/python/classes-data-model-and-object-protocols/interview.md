# Interview preparation: Classes, data model and object protocols in Python

## Interview question
How do Python's data model and special-method protocols let a user-defined class work with built-in operations?

## Interview-ready short answer
Built-in operations consult documented special-method protocols such as `__len__`, `__iter__` and `__enter__`. Implementing the protocol with its required return and error behavior lets an object participate in Python syntax and APIs.

## Detailed technical answer
Python classes create objects whose behavior is interpreted through protocols. For example, `len(obj)` uses the type's length protocol, and iteration obtains an iterator through the iterator protocol. Special-method lookup for implicit operations follows type-level rules, so dynamically attaching a similarly named attribute to one instance is not a general substitute for defining the method on the class. Method descriptors also explain how functions become bound methods when accessed through instances. A sound class implements only the protocols it can satisfy, protects internal invariants and considers equality/hash consistency. If objects are mutable, hash behavior requires particular care because dictionary and set keys depend on stable hashing and equality.

## Misconceptions and probing points
- Implementing special methods only on an instance and expecting all implicit special-method lookup to use them.
- Returning a mutable internal container when the class promises encapsulation.
- Overriding `__eq__` without considering `__hash__` and mutability.
- Using inheritance when composition would keep the contract simpler.

## Follow-up questions
1. Why does `len(obj)` not simply read `obj.__len__` like an ordinary attribute?
2. What is the difference between an iterable and an iterator?
3. How does method binding supply `self`?
4. What must be considered when implementing `__eq__` and `__hash__`?

## Interviewer intent
Checks whether the candidate understands protocol-based design beyond syntax and can build well-behaved interoperable domain objects.

## Source basis
- [Python Language Reference — Data model](https://docs.python.org/3.15/reference/datamodel.html) — §3.3 Special method names; basic customization; attribute access.
- [Python Tutorial — Classes](https://docs.python.org/3.15/tutorial/classes.html) — Class objects; instance objects; inheritance; iterators.

Questions and answers are original Codivara preparation material. They are not attributed to any named employer. Sources were checked against the Python 3.15.2 documentation snapshot on 2026-11-15; independent editorial review remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Python
Source edition: Python 3.15.2 documentation snapshot
Source accessed: 2026-11-15
Editorial review: PENDING
Code verification status: NOT_APPLICABLE
