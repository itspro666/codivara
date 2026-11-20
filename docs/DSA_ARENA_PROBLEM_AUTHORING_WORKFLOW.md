# DSA Problem Authoring Workflow

V53 adds structured authoring drafts isolated from learner-visible exercises. A candidate must be human-reviewed as DISTINCT, have no detected match, and have LICENSED, PERMISSIONED, or USER_OWNED rights. LINK_ONLY and unclear rights cannot be copied into an authoring draft.

Each draft stores the statement, constraints, at least two examples, progressive hints, editorial, tags, and starter code, reference solutions, and testcase-suite payloads for exactly Java, Python, C++, and JavaScript.

Lifecycle: DRAFT -> CONTENT_REVIEWED -> TEST_VERIFIED -> APPROVED. Each transition requires reviewer notes of at least 20 characters. Editing content resets all review states.

This workflow does not create learner-visible exercises, publish content, create judge configurations, approve judge testcases, or enable the judge. A later publishing adapter must independently verify rights, deduplication, editorial quality, all four language solutions and tests, and secure-runner readiness.

Admin routes:
- POST /api/admin/dsa/problem-authoring/from-candidate/{reviewId}
- GET /api/admin/dsa/problem-authoring?status=DRAFT&limit=100
- GET /api/admin/dsa/problem-authoring/{draftId}
- PUT /api/admin/dsa/problem-authoring/{draftId}/content
- POST /api/admin/dsa/problem-authoring/{draftId}/review
