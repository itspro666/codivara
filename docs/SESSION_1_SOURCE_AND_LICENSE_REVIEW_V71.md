# Session 1 preliminary source and licensing review — V71

**Review date:** 2026-11-16  
**Reviewer role:** AI-assisted author-side preliminary review; not independent editorial review or legal advice.

## Claim-to-source sample

The first curriculum topic in each of the 15 tracks was reviewed at the `reference.md` level. This is 15/180 topics (8.33%) and 15/540 records (2.78%). Tutorials and interview guides were not part of this sample.

| Track | Topic | Preliminary result | Main limitation |
|---|---|---|---|
| python | `getting-started-and-execution` | PARTIAL_CORE_CLAIMS_SUPPORTED | The exact sys.path[0] contrast between direct file execution and -m still needs a dedicated source citation and reviewer check. |
| javascript | `ecmascript-overview-and-execution-contexts` | PARTIAL_CORE_CLAIMS_SUPPORTED | The ECMAScript-versus-host API distinction should be checked against a dedicated host-environment clause and the MDN supplement. |
| java | `jdk-source-files-and-program-execution` | CORE_TOOLCHAIN_CLAIMS_SUPPORTED | JDK/JVM boundary and packaging details require their own exact source sections. |
| c | `compilation-model-and-translation-units` | PARTIAL_DRAFT_STANDARD_CAVEAT | N2176 is identified on its cover as a C17 ballot working document; do not label it as the published ISO text or redistribute it without permission. |
| cpp | `compilation-translation-units-and-build-model` | CORE_TRANSLATION_CLAIM_SUPPORTED_DRAFT_ONLY | The source explicitly identifies itself as a working draft, not an ISO publication; edition-specific normative statements require reconciliation to the selected published edition. |
| csharp | `compilation-project-model-and-net-runtime` | PARTIAL_PROJECT_MODEL_SUPPORTED | Roslyn IL emission, runtime execution and the relationship among TFM/language/runtime need additional exact sections and version review. |
| typescript | `typescript-setup-compiler-and-project-configuration` | PARTIAL_CONFIG_CLAIMS_SUPPORTED | The exact tsc file.ts versus tsc -p behavior should be cited to the specific handbook section before the invocation claim is approved. |
| php | `php-runtime-cli-and-web-execution-model` | CORE_SAPI_CLAIMS_SUPPORTED | Other statements about frameworks, extensions and deployment boundaries need per-claim mapping. |
| go | `go-toolchain-workspace-and-package-structure` | CORE_PACKAGE_CLAIMS_SUPPORTED | Workspace-specific edge cases and module version semantics need separate review. |
| rust | `toolchain-cargo-and-crate-structure` | CORE_CARGO_CLAIMS_SUPPORTED | Exact Cargo workspace, lockfile and edition semantics need their dedicated Cargo Book sections. |
| kotlin | `toolchain-syntax-and-kotlin-project-model` | CORE_ENTRYPOINT_CLAIM_SUPPORTED | Gradle plugin and toolchain versions in the illustrative build sample need exact release/source review. |
| swift | `toolchain-packages-and-program-structure` | SOURCE_LANDING_PAGE_ONLY_BODY_UNAVAILABLE | The detailed Swift Book DocC body requires JavaScript and was not accessible to this reader; toolchain, manifest and SDK claims are not body-verified in this batch. |
| ruby | `ruby-installation-irb-and-script-execution` | PARTIAL_INSTALLATION_CLAIMS_SUPPORTED | IRB process-state and script-versus-interactive differences need a directly accessible IRB source page. |
| dart | `dart-sdk-project-structure-and-execution` | CORE_SDK_CLI_CLAIMS_SUPPORTED | Package directory conventions and lockfile behavior should be checked against the current package tooling docs and exact SDK baseline. |
| sql | `relational-model-tables-and-sql-dialects` | PARTIAL_MYSQL_DIALECT_CLAIMS_SUPPORTED | The general bag-semantics statement needs a standard SQL source; CHECK-constraint enforcement requires a precise MySQL 8.4 clause/version check. |

### Significant source-status findings

- The C source is the N2176 C17 ballot working document, not the published ISO standard.
- The C++ source at eel.is is explicitly a working draft, not an ISO publication.
- The Swift language-book landing page identifies the authoritative book, but its detailed DocC body required JavaScript and could not be inspected in this reader.
- Some source pages support only part of the relevant lesson claims; unresolved nuances are listed per topic in the JSON evidence batch.

## Licensing and redistribution triage

See `SESSION_1_SOURCE_LICENSE_REGISTER_V71.json` for all 15 source families. Key distinctions:
- Python documentation uses PSF License Version 2; documented code examples/recipes have PSF/Zero-Clause BSD dual licensing from Python 3.8.6 onward.
- Ecma text has a default copyright policy with conditions for copying and derivative commentary; this does not cover MDN content.
- Oracle Java SE documentation is not generally redistributable; links are allowed under Oracle policy.
- PHP manual text/comments are CC BY 3.0; Go website content is CC BY 4.0 with code under BSD; Dart website content is CC BY 4.0 subject to exceptions.
- Rust Book repository is dual MIT/Apache-2.0; this must not be generalized to unrelated sources.
- C/C++ standards drafts, Oracle MySQL documentation, and several language-book/doc sites remain link-only or rights-unconfirmed in this register.

**No legal clearance was granted.** The register is a risk-triage aid, not legal advice. It covers representative primary source families, not every one of the 439 candidate references.

## Gate impact

- The 15 sample topics have author-side preliminary source alignment notes only; no catalogue source-review state was promoted.
- The other 165 topics and all 360 tutorial/interview records remain outside this batch.
- All 540 records remain DRAFT / NOT_PUBLISHED.
- Independent technical/editorial review, full claim-level verification, licensing approval, version/platform review and trusted-runner evidence remain pending.
- Sessions 2–6 remain out of scope.
