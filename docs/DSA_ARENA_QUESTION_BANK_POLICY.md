# Codivara DSA Arena — Question Bank Rules for All Agents

**Status:** Approved project direction and persistent implementation contract  
**Target:** Minimum 1,000 unique DSA/coding problems  
**Applies to:** Every future agent, contributor, importer, content author, reviewer, and maintainer working on Codivara DSA Arena  
**Last updated:** 2026-11-20

> Read this file before planning, importing, generating, editing, or publishing any DSA question. These are standing project decisions. Do not repeatedly ask the user to restate them.

## 1. Product goal

Build **Codivara DSA Arena**, an integrated, high-quality coding-practice experience inspired by the workflow and usability of platforms such as LeetCode, HackerRank, Codeforces, and CodeChef.

The question bank must contain **at least 1,000 distinct, useful problems** and cover the full DSA curriculum. The target is a real practice platform, not a static catalogue or a demo.

The solving experience should include:
- Problem statement, examples, constraints, topic tags, difficulty, and source/reference attribution.
- Split-pane problem workspace with a professional code editor.
- Language selection, starter code, custom input, Run, and Submit.
- Visible sample tests and hidden judge tests.
- Verdicts such as Accepted, Wrong Answer, Time Limit Exceeded, Runtime Error, and Compilation Error.
- Execution time and memory information when the trusted runner can measure them accurately.
- Hints, original explanations/editorials, complexity analysis, related problems, and submission history.
- User progress, solved status, bookmarks, and topic/difficulty filters.

Do not claim a capability is operational until its implementation and tests prove it. In particular, the online judge must remain disabled until its secure execution infrastructure is explicitly enabled and verified.

## 2. Important content-rights rule — do not bulk-copy protected content

The user wants broad coverage of problems found across major coding platforms. Treat those platforms as **discovery and reference sources**, not as permission to copy their content.

**Do not scrape, crawl, bulk-download, reproduce, or import full proprietary problem statements, editorials, solutions, illustrations, or proprietary test cases from LeetCode, HackerRank, Codeforces, CodeChef, or other sites unless Codivara has documented permission or a license that expressly allows the intended redistribution.** A problem being publicly viewable does not mean its text and tests are free to republish.

LeetCode's terms expressly identify questions and solutions as platform content, describe ownership/licensing, and prohibit crawling/scraping. HackerRank's terms restrict copying/distribution and derivative works. CodeChef's terms prohibit scraping and infringement. Check each source's current terms and the particular problem's license before reuse; do not assume that one platform's rules apply to another.

Allowed content routes:
1. **Original Codivara problems (preferred):** Write new statements, examples, constraints, hints, explanations, starter code, and tests independently. A source problem may inspire the underlying general algorithmic concept, but do not merely lightly paraphrase protected wording, distinctive story, examples, or structure.
2. **Explicitly licensed/open problems:** Import only when the exact problem content and all included assets/tests are covered by a license that permits redistribution and the intended modifications. Record the license, copyright holder, source URL, attribution, required notices, and any share-alike obligations. Verify compatibility before inclusion.
3. **Link-out references:** Store the platform name, canonical URL, external problem ID, and permitted metadata, then link users to the original platform. Do not mirror restricted content.
4. **User-owned or permissioned content:** Import only with documented ownership/authorization and a record of that permission.

Never remove copyright, license, attribution, or provenance notices. If rights are unclear, do not import the content; create an independent original problem or keep only a link/reference where permitted. Escalate genuine licensing ambiguity for legal review rather than guessing.

Official terms to re-check before any ingestion:
- LeetCode: https://leetcode.com/terms/
- HackerRank: https://www.hackerrank.com/about-us/terms-of-service
- Codeforces: https://codeforces.com/terms
- CodeChef: https://www.codechef.com/terms

## 3. Minimum topic coverage and planning target

Use this initial allocation as a planning baseline. The final taxonomy may be refined, but every major topic must remain represented and the total must stay at or above 1,000 unique problems.

| Topic | Target |
|---|---:|
| Arrays | 100 |
| Strings | 70 |
| Hashing | 50 |
| Two Pointers | 40 |
| Sliding Window | 40 |
| Binary Search | 50 |
| Sorting | 30 |
| Recursion and Backtracking | 60 |
| Linked Lists | 45 |
| Stacks and Queues | 45 |
| Trees and Binary Trees | 90 |
| Binary Search Trees | 35 |
| Heaps and Priority Queues | 35 |
| Greedy Algorithms | 45 |
| Dynamic Programming | 100 |
| Graphs | 80 |
| Tries | 20 |
| Bit Manipulation | 30 |
| Intervals | 20 |
| Math and Number Theory | 25 |
| Advanced Algorithms | 20 |
| **Total** | **1,030** |

Every problem must have one primary topic and may have multiple secondary tags. Avoid inflating the count by assigning one problem to multiple topics.


## 3A. Foundation-first learning priority

The question bank must teach each topic in a deliberate progression. Foundational questions take priority over intermediate and advanced questions during authoring, organization, and learner presentation.

Use this learning sequence within every topic:

1. **FOUNDATION:** Introduce the data structure or algorithm concept, terminology, operations, basic invariants, simple traversal, and direct applications. A learner should be able to solve these questions without relying on an unintroduced technique.
2. **INTERMEDIATE:** Combine foundational concepts into standard problem-solving patterns, including common variations, constraints, and trade-offs.
3. **ADVANCED:** Cover multi-step reasoning, optimized algorithms, less familiar data structures, proof-heavy variants, and problems that combine several patterns.

### Authoring and sequencing rules

- Start each topic's authoring allocation with a useful FOUNDATION set before expanding into advanced variations.
- Continue adding foundation questions whenever a topic has gaps in prerequisite knowledge, even if intermediate or advanced ideas are already represented.
- Order learner-facing topic pathways from FOUNDATION to INTERMEDIATE to ADVANCED. Do not place a dependent problem before the concepts required to solve it.
- Prefer explicit prerequisite relationships between question IDs when a later question builds on an earlier one. Prerequisites must refer to real questions and must not create cycles.
- Foundation questions should be independently useful and complete: state the concept clearly, define input/output behavior precisely, use manageable constraints, explain the key invariant, and include examples that teach the intended technique.
- Increase difficulty through a clear progression. Do not make a question advanced solely by increasing input size or hiding an unstated trick.
- Include foundational practice for each topic's core operations and common edge cases, then add interview-style applications and advanced variants.
- Distinguish the learning stage from interview priority. A question may be FOUNDATION and CORE at the same time; `learningPath.stage` and `interviewFocus.tier` are separate dimensions.
- A high interview priority must not displace prerequisite teaching. CORE interview problems should be supported by earlier foundation questions or include the necessary prerequisite concepts in the learning pathway.
- Review existing lessons, exercises, interview prompts, implementation examples, and question drafts before creating a foundation question. Preserve useful existing content and avoid duplicating it under a new ID.

### Required learning-path metadata

Every new question-pack problem must include a `learningPath` object:

```json
{
  "learningPath": {
    "stage": "FOUNDATION | INTERMEDIATE | ADVANCED",
    "sequencePriority": 1,
    "prerequisites": [],
    "note": "Short explanation of where this problem belongs in the topic progression."
  }
}
```

Use sequence priorities consistently: FOUNDATION = 1, INTERMEDIATE = 2, ADVANCED = 3. Prerequisites should contain stable Codivara question IDs. Do not invent prerequisite IDs or use a stage label as a substitute for actual prerequisite review.

These rules apply to all 21 topics and every future authoring batch. The overall target and per-topic allocations remain unchanged; foundation-first ordering changes the content sequence, not the 1,030-question count.


## 4. Absolute no-duplicate requirement

**A single logical problem must never be added twice.** This applies across topics, difficulty levels, imports, source platforms, branches, batches, and future agents.

Before adding a problem, run the deduplication checks against the entire existing question bank and all pending/import-staging records.

Maintain, where applicable:
- Stable internal Codivara problem ID.
- Source platform and external problem ID.
- Canonical source URL.
- Normalized title.
- Normalized statement fingerprint for content Codivara is permitted to store.
- Test-suite fingerprint for Codivara-owned/licensed tests.
- Primary topic, secondary tags, and difficulty.
- Provenance and license/permission record.

Deduplication process:
1. Normalize titles (case-fold, trim, normalize punctuation/whitespace, remove irrelevant platform prefixes).
2. Canonicalize URLs and external IDs.
3. Check exact source-platform + external-ID matches.
4. Check normalized title matches.
5. Check statement/content fingerprints where storage is authorized.
6. Compare algorithmic intent, input/output behavior, constraints, and expected solution pattern to detect semantic duplicates even when titles and wording differ.
7. Check staging, drafts, published records, archived records, and existing import batches—not only the currently visible catalogue.
8. If a candidate may duplicate an existing problem, stop automatic insertion and send it to a duplicate-review queue. Do not create another row until the review establishes that it is materially distinct.
9. Record aliases/alternate source links on the existing problem when they refer to the same logical problem; do not create a second problem.

A different title, platform, language, difficulty label, or superficial story does **not** make a duplicate unique. Conversely, two problems may share a broad pattern while remaining distinct if their required behavior, constraints, or algorithmic challenge is materially different. Document that distinction during review.

Enforce uniqueness in the database with appropriate unique constraints/indexes for stable external identities and internal fingerprints where feasible. Application-level checks alone are insufficient. Make imports idempotent so retrying a batch cannot create duplicate rows.

## 5. Required quality for every problem

Do not count placeholder, empty, copied, malformed, or near-duplicate entries toward the 1,000-problem target.

Each accepted problem must include:
- Clear, original or properly licensed problem statement.
- Input/output format appropriate to the judge contract.
- Accurate constraints, including edge conditions and numeric bounds.
- At least two meaningful examples with correct explanations.
- Difficulty supported by the actual reasoning/implementation burden.
- Primary topic and relevant secondary tags.
- Starter-code contract for every supported language.
- A curated test suite covering normal, boundary, edge, and adversarial cases.
- Expected time and space complexity, with a correct reference solution.
- Hints that guide without immediately revealing the full solution.
- An original editorial/explanation, unless the content license explicitly permits and the record documents reuse.
- Provenance, source/license/permission information, and review status.

For each language implementation, compile/run the reference solution against the problem's test suite in the trusted environment. Never invent successful test results or claim verification without stored evidence.

## 6. Supported languages and judge integrity

Initial target languages:
- Java
- Python
- C++
- JavaScript

Keep language support extensible. Do not claim all languages are supported merely because a selector exists.

Judge requirements:
- Use isolated, resource-limited execution; never execute untrusted submissions inside the main API process/container.
- Enforce CPU/time, memory, process, filesystem, network, and output limits.
- Keep hidden tests and expected outputs inaccessible to learners.
- Validate submissions server-side; never trust client verdicts or client-supplied expected results.
- Prevent cross-user access to submissions, test data, and execution artifacts.
- Preserve auditability and reproducibility of runner/toolchain versions.
- Keep the judge disabled until the security and operational acceptance gates pass.

## 7. Data model and import workflow expectations

Use a stable internal ID independent of source platform IDs. Keep problem metadata, statement/content, examples, constraints, test suites, solutions, hints, tags, language templates, provenance/licenses, and publication/review state structured rather than packed into an unvalidated blob.

Suggested lifecycle:
**DISCOVERED → RIGHTS_CHECKED → DEDUPLICATED → DRAFT → CONTENT_REVIEWED → TEST_VERIFIED → APPROVED → PUBLISHED**

A problem must not be published just because it was imported or generated. Rights review, editorial review, and executable test verification are separate gates.

Importer requirements:
- Idempotent batch processing.
- Dry-run mode and clear preview of inserts/updates/skips.
- Duplicate detection across all statuses.
- Rights/license validation and provenance capture.
- Per-record validation with actionable errors.
- No silent overwrites of reviewed/published content.
- Safe retry and rollback strategy.
- Import audit log with batch ID and record-level decisions.

## 8. Integration and repository safety

- Integrate into the existing Codivara architecture; inspect and reuse existing DSA catalogue, editor, submission, judge, schema, APIs, authentication, admin, and progress features before designing replacements.
- Do not create a parallel DSA application or duplicate existing tables/services without a demonstrated need.
- Preserve existing platform, authentication, database, admin, search, learning, and runner functionality.
- Do not change unrelated frontend areas when implementing DSA Arena.
- Do not modify or inspect any .env file. Treat all .env files as strictly off-limits. Never print, upload, commit, or expose secrets.
- Never delete database volumes or existing user data. Never use destructive volume-removal commands.
- Keep secrets out of source code, fixtures, logs, docs, and ZIP checkpoints.
- Do not activate the judge or publish question content as a shortcut to make the UI appear populated.
- Use additive migrations; do not rewrite already-applied migrations.
- Keep changes on a dedicated feature branch and preserve the existing release branch and main unless the user explicitly directs otherwise.
- Run relevant automated tests and inspect the resulting diff before claiming completion.
- The user's checkpoint preference is cumulative end-of-session checkpoints; do not create intermediate ZIPs.

## 9. User decisions already made — do not ask again

Unless the user explicitly changes the decision:
- Product name: **Codivara DSA Arena**.
- Minimum catalogue size: **1,000 unique problems**; initial allocation totals 1,030.
- Broad source discovery should include LeetCode, HackerRank, Codeforces, CodeChef, and other reputable coding-practice sources.
- The user wants a LeetCode-like end-to-end solving experience, not just a question list.
- No duplicate logical problems—deduplicate across every source and batch.
- Use original content or content with verified redistribution rights; do not bulk-copy protected platform content.
- Integrate with existing Codivara and preserve current working features/data.
- Do not repeatedly ask the user to confirm these settled requirements. Make reasonable engineering decisions, document them, and ask only when a genuinely blocking product decision cannot be resolved safely.

## 10. Completion criteria

Do not call the DSA Arena complete until all of the following are evidenced:
- At least 1,000 accepted, unique, rights-cleared problems.
- All major DSA topics represented with a useful Easy/Medium/Hard distribution.
- Automated duplicate checks and database uniqueness protections.
- Complete and validated statements, examples, constraints, tests, hints, editorials, and reference solutions.
- Verified language/toolchain support.
- Secure judge execution and hidden-test protection.
- Functional problem workspace, Run/Submit, verdicts, history, progress, and navigation.
- Accessibility, responsive layout, security, and performance checks.
- CI passes and documented end-to-end test evidence.
- No unapproved mass publication and no false production-readiness claims.

---

## 11. Future-agent execution standard

Every future contributor or agent working on DSA Arena must apply the rules in this document as the implementation contract.

- Continue from the current feature branch, latest progress ledger, open pull request, and existing content. Preserve previous work and commit history.
- Before creating a problem, inspect the existing DSA lessons, exercises, interview prompts, question packs, authoring drafts, and relevant review records. Reuse suitable existing material only through the approved workflow; do not create title-only variants of existing questions.
- Select the next topic and problem types from the approved 1,030-question allocation. Fill prerequisite gaps first and author in the order FOUNDATION → INTERMEDIATE → ADVANCED. Keep learning stage separate from interview priority.
- Author complete, original, learner-ready drafts in the existing structured question-pack format. Include the required learning-path and interview metadata, all four language contracts, explanations, constraints, examples, hints, complexity, reference solutions, and public/hidden testcase definitions.
- Preserve all rights, semantic duplicate, human review, authoring, and publication gates. Keep new content DRAFT / NOT_PUBLISHED until the authorized approval and publication process is completed.
- Follow the user's current validation instruction. At present, structural validation, compilation, and testcase execution are deferred until the question-authoring target is complete. Do not imply that deferred work has passed.
- After each meaningful authoring increment, update the progress ledger and the existing draft PR description with accurate counts, changed files, remaining gates, and current status.
- Carry out the next safe, well-scoped implementation increment rather than stopping at a plan or asking the user to restate settled requirements. Ask only when a genuinely blocking decision cannot be resolved from the documented requirements and repository state.

**Handoff:** Read this policy, the interview coverage guide, the authoring workflow, and the current progress ledger. Then continue the next foundation-first authoring increment on the existing feature branch. Do not merge the draft PR, publish content, enable the judge, modify historical migrations, or access environment files or secrets.
