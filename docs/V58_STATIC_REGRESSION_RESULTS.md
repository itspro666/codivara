# V58 Static Regression Results

Baseline: V57. Increment: C++, Dart, Kotlin, PHP, Ruby, Rust and Swift draft authoring; V46 migration; inventory refresh.

**Result: 30/30 passed; 0 failed; 0 timed out.**

| Check | Result | Duration |
|---|---:|---:|
| v58_remaining_tracks | PASS | 0.99s |
| c_v57_track | PASS | 1.73s |
| learning_library | PASS | 1.54s |
| session1_content_audit | PASS | 0.78s |
| non_python_revision | PASS | 1.76s |
| go_v55_content_migration | PASS | 0.68s |
| go_reference_hash_consistency | PASS | 0.71s |
| go_typescript_source_mapping | PASS | 0.63s |
| typescript_v56_track | PASS | 1.95s |
| sql_source_mapping | PASS | 0.69s |
| sql_authored_track | PASS | 0.81s |
| csharp_track | PASS | 0.65s |
| javascript_track | PASS | 0.65s |
| java_track | PASS | 0.71s |
| python_track | PASS | 0.73s |
| platform_stabilization | PASS | 0.68s |
| study_plan | PASS | 0.64s |
| recommendations | PASS | 0.68s |
| project_workspace | PASS | 0.64s |
| interview_journal | PASS | 0.73s |
| interview_readiness | PASS | 0.64s |
| code_playground | PASS | 0.63s |
| dsa_platform | PASS | 0.75s |
| dsa_code_judge | PASS | 0.65s |
| dsa_practice_feedback | PASS | 0.72s |
| runner_infrastructure | PASS | 0.75s |
| dsa_implementation_coverage | PASS | 0.64s |
| dsa_judge_candidate_coverage | PASS | 0.64s |
| dsa_judge_migration | PASS | 0.72s |
| dsa_content_quality | PASS | 0.67s |

The language smoke check covers starter snippets only: C++/Kotlin/PHP/Ruby syntax checks and Swift parsing ran locally; Dart and Rust toolchains were unavailable. These checks do not establish full topic correctness or runtime behavior. No MySQL/Flyway, trusted-runner, independent editorial, live browser, backend integration or production security tests were performed.
