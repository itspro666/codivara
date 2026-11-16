# Codivara content authoring guide

Codivara's educational content is intentionally split into three independent record types:

- **Reference**: concept-first explanation of language rules, runtime semantics, trade-offs and caveats.
- **Tutorial**: a guided practical lesson with a working example, step-by-step walkthrough, tests and exercise.
- **Interview**: a standalone question with a concise answer, detailed reasoning, practical example where relevant, interviewer intent and follow-ups.

Use `learning_content_links` to connect related records. Do not copy a reference article into the tutorial or interview table; tailor each record to its specific purpose.

## Authoring order

1. Select the language and exact curriculum topic.
2. Identify the applicable language/runtime/database version.
3. Find the primary documentation or standard and the exact section/clause/API entry supporting the topic.
4. Write an original reference explanation.
5. Build a tutorial that applies the concept through a meaningful example and tests.
6. Write interview prompts that test the most important practical and conceptual knowledge for the topic.
7. Add relationships between the three content records and any relevant prerequisite/advanced topics.
8. Attach source evidence, run code where applicable, and request independent editorial review.

## Reference article quality

A finished reference article should include:

- A concise definition and motivation.
- Exact semantics and rules, including relevant constraints.
- Version/platform/implementation boundaries.
- A useful mental model and the implications for design.
- At least one clear, relevant example; use simple and advanced examples where the topic warrants them.
- Expected output only after execution and review.
- Edge cases, counterexamples and common misconceptions.
- Practical use cases, performance/security implications where relevant.
- Links to prerequisites, related topics, tutorials and interview preparation.
- Exact source attribution and last-reviewed edition.

## Tutorial quality

A finished tutorial should state prerequisites and a measurable learning outcome; explain why the concept is used; build a meaningful example in logical stages; explain important lines and design decisions; include normal, boundary and failure cases; capture verified output; explain errors and debugging; and include exercises or a realistic extension.

Avoid examples that merely compile but do not demonstrate the exact topic. A snippet about a list is not an adequate reflection example. A tutorial must match its curriculum topic.

## Interview-question quality

A finished question should test a real concept, trade-off, behavior or debugging scenario. Include an interview-ready short answer, deep technical answer, example or counterexample where useful, important edge cases, interviewer intent, difficulty and follow-ups. Prioritize commonly relevant concepts and practical engineering judgement. Do not label a question as asked by a named employer without credible evidence.

## Source requirements

- Prefer the normative language specification or official API documentation for rules.
- Use official tutorials/guides for learning-oriented explanation and secondary references only as clearly labelled cross-checks.
- Record the exact source page, heading/clause, edition/version, access date and licence/attribution notes.
- A documentation homepage or topic-name hint is not an exact source citation.
- Write original material; do not reproduce large passages, proprietary interview banks or paid-course content.

## Code verification

- Pin toolchain, version, language standard/edition, flags and runtime target.
- Execute in a clean constrained environment; avoid network access unless it is the subject of the lesson.
- Record command, stdout, stderr, exit code, toolchain and environment.
- Compare the output with the reviewed expected output and store code/output SHA-256 hashes.
- Re-run verification whenever code, dependencies, flags, runtime or expected output changes.
- If code is incomplete by design, explicitly label it a fragment and explain the surrounding context required to run it.

## SQL-specific requirements

Every SQL example must name its dialect and version. Codivara's initial executable examples target MySQL 8.4 unless otherwise stated. Explain when behavior or syntax is vendor-specific; do not describe MySQL behavior as universal SQL.

## Publication gates

1. Create as DRAFT.
2. Verify exact source page/section and version using the source-review action.
3. Complete editorial review.
4. Attach passing code execution evidence for code-bearing records.
5. Publish only after the backend confirms each required gate.

A successful API request to record execution evidence is not equivalent to the server executing the code. The current endpoint stores reviewer/runner-supplied evidence; a later isolated code-runner integration will automate execution safely.
