# C++ Track Audit and Edition Reconciliation — V64

**Baseline:** V63 cumulative checkpoint  
**Date:** 2026-11-15  
**Scope:** Session 1 learning-content authoring and source/edition audit only  
**Status:** Draft content complete for C++; technical/source/editorial approval remains pending

## 1. Inventory and original gaps

The C++ track contains 12 topics and 36 Markdown records (reference, tutorial and interview per topic). The pre-V64 records were structurally complete and contained topic-specific source-location candidates, but their bodies still relied on a reusable smoke-test scaffold: a generic starter snippet, generic boundary/failure language, and interview prompts that did not teach the named topic in sufficient depth. The V64 audit therefore treated these 36 records as needing substantive authoring rather than interpreting their existing source links or syntax checks as content approval.

V64 replaced all 36 existing records in place. No new content track or duplicate module was created. Each topic now has a learning contract, language model explanation, focused C++20 specimen, design/failure checklist, practical lab, test plan, interview question/answer, evaluation rubric and explicit source/review status. The batch contains 27,969 words across the 36 records (594–925 words per record). All records remain `DRAFT` and `NOT_PUBLISHED`.

## 2. C++20 edition status

The course target remains **C++20**. ISO's catalogue lists ISO/IEC 14882:2020 (Edition 6, published 2020-12) as withdrawn on 2024-10-19 and identifies ISO/IEC 14882:2024 (Edition 7) as its replacement. That lifecycle change does not silently change this course's version target. A C++20 lesson must be evaluated against the 2020 edition, not retroactively judged against C++23/2024 features.

The live `eel.is/c++draft` site is a living working draft. It remains useful for navigation and current explanatory links, but its clause text can evolve and is not a frozen copy of the published C++20 edition. V64 therefore adds WG21 N4860, titled *Draft International Standard, Programming Languages — C++*, as a public 2020 clause-research reference. N4860 is explicitly marked as a Draft International Standard at the Enquiry stage, not as the final published ISO text. The published ISO/IEC 14882:2020 document remains the authoritative edition; N4860 is a detailed research aid and must not be represented as the purchased publication.

### Candidate C++20 clause map

| Topic | N4860 clause candidates for review |
|---|---|
| Compilation and build model | 5.1 separate translation; 5.2 phases of translation; 6.3 ODR; 6.6 program/linkage; 10 modules |
| Types, initialization and expressions | 6.8 types; 7 expressions; 7.3 conversions; 7.4 arithmetic conversions; 9.4 initializers |
| References, pointers and lifetime | 6.7 objects; 6.7.3 lifetime; 6.7.5 storage duration; 9.3.3.1 pointers; 9.3.3.2 references; 20.11 smart pointers |
| Classes, constructors, destructors and RAII | 11 classes; 11.4.4 constructors; 11.4.6 destructors; 11.10.2 base/member initialization; 14.3 construction/destruction during exception handling |
| Inheritance and virtual dispatch | 11.7 derived classes; 11.7.2 virtual functions; 11.4.6 destructors |
| Templates and concepts | 13 templates; 13.5 constraints; 13.9 instantiation/specialization; 18 concepts library |
| Containers, iterators and algorithms | 22 containers; 23 iterators; 24 ranges; 25 algorithms |
| Move semantics and value categories | 7.2.1 value categories; 11.4.4.2 copy/move constructors; 11.4.5 assignment; 11.10.5 copy elision; 20.11 smart pointers |
| Lambdas and ranges | 7.5.5 lambda expressions; 23 iterators; 24 ranges |
| Exceptions and resource safety | 14 exception handling; 14.2 throwing; 14.3 construction/destruction; 14.4 handling; 14.5 exception specifications; 11.4.6 destructors |
| Concurrency and memory model | 6.9.2 multi-threaded executions/data races; 31 atomic operations; 32 thread support; 32.3 stop tokens |
| Undefined behavior and tooling | 6.7.3 lifetime; 6.9.2 data races; relevant expression/conversion clauses on a claim-by-claim basis; compiler sanitizer documentation for tool behavior |

The clause map is a navigation aid, not a claim-level sign-off. Every rule in every record still needs to be checked against the published C++20 text, with the exact clause and any relevant defect-report/implementation note recorded. C++23-only library features must remain clearly labeled as out of scope; for example, `std::expected` is not a C++20 library facility.

## 3. V64 verification evidence

- C++ content structure: 12 topics / 36 records present.
- All 36 records retain `DRAFT`, `NOT_PUBLISHED`, pending editorial and pending C++20 edition-reconciliation markers.
- All 36 records link to WG21 N4860 and include per-topic clause candidates.
- Markdown code fences are balanced in all 36 records; source sections are present.
- One authored reference specimen per topic was compiled and run locally with GCC 14.2.0 using `-std=c++20 -Wall -Wextra -Wpedantic`: **12/12 passed**.
- The compilation/build-model specimen was built as separate header and translation units and linked; observed output was `Hello, Ada`.
- The local checks do not establish portability, complete topic correctness, sanitizer cleanliness, exact conformance to the published ISO edition, independent editorial approval or trusted-runner execution.

## 4. Remaining C++ gates

1. Claim-by-claim reconciliation against the published ISO/IEC 14882:2020 text, including clause references and any post-DIS editorial differences.
2. Review every source claim for relevance, version/edition accuracy and licensing/attribution.
3. Independent technical and editorial review of all 36 records.
4. Broader topic-specific tests, negative/edge cases, cross-compiler checks and sanitizer probes where appropriate; the 12 local specimens are smoke checks only.
5. Keep all records DRAFT until every required Session 1 gate passes.

## 5. Session 1 whole-library status after V64

The refreshed read-only audit found 540 records across 15 tracks, 180 topics and 439 candidate source references. No expected Markdown files are missing and no record lost its DRAFT marker. The specific reusable scaffold patterns now flag **180 records across 60 topics in five tracks**: Kotlin, PHP, Ruby, Rust and Swift. C++ and Dart no longer trigger those patterns after their substantive authoring batches. The other 288 records are not automatically approved; they still require explicit review. Thirteen cross-topic duplicate reference-code assignments remain in the other tracks. The audit also found 150 older records without an explicit `NOT_PUBLISHED` annotation; this is a metadata/annotation gap to reconcile, not evidence that they are published.

## 6. Scope and safety

No application code, DSA judge, trusted runner, backend, database, migrations, frontend, deployment or publication state was changed. No `.env` or `.env.*` file was read, modified or included. Session 1 remains OPEN; Session 2 and later roadmap sessions remain NOT STARTED.
