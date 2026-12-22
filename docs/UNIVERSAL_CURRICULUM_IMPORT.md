# Universal PDF curriculum importer

The importer is a single, language-agnostic admin workflow. It accepts a PDF plus a selected row from `languages` (and optionally `technologies`), extracts chapter and subtopic structure with page provenance, and writes a reviewable draft plan without adding Java-, Python-, or other language-specific code.

## Workflow

1. `POST /api/admin/curriculum-imports` uploads the PDF, validates the selected language, computes a SHA-256 fingerprint, stores the file outside the web root, and creates an extraction job.
2. `GET /api/admin/curriculum-imports/{id}/preview` returns the source metadata and extracted chapter/subtopic tree.
3. `POST /api/admin/curriculum-imports/{id}/validate` marks each item `NEW`, `EXISTING`, or `CONFLICT` without changing existing curriculum records.
4. `POST /api/admin/curriculum-imports/{id}/confirm` creates only missing generic topics and draft reference articles. Every created article receives an `UPLOADED_PDF` source with page-range provenance and a `codivara://curriculum-import/{id}` source reference.
5. `POST /api/admin/curriculum-imports/{id}/cancel` closes an unconfirmed job.

The frontend importer loads the language and technology catalog dynamically, so new languages are data additions rather than new UI or backend branches. The same endpoint and schema are used for Java, Python, and future languages.

## Safety and editorial gates

- Only authenticated administrators can access the importer and the existing learning-content review/publish endpoints.
- PDFs are size-limited, signature-checked, parsed deterministically, and stored under a generated hash filename outside the public web root.
- A duplicate `(language, document SHA-256, category)` returns the original job instead of creating a second import.
- Existing topics and reference articles are never overwritten. Conflicts stop confirmation.
- Imported reference content is `DRAFT`, has `review_status=DRAFT`, and code examples remain `PENDING` until a reviewer verifies them. The extractor does not invent execution evidence or claim that an example ran.
- Publication requires the normal source review and code-verification gates. Uploaded-PDF provenance is accepted by those gates, but it is not treated as a public URL.

Migration `V57__add_universal_curriculum_imports.sql` adds only the generic job/item staging tables. It does not add a table, migration, or endpoint for any specific programming language.

## Container persistence

The backend stores original uploaded PDFs under `/app/data/curriculum-imports` by default. Docker Compose mounts this directory at the named volume `atlas-curriculum-import-data`, so original source PDFs survive backend container recreation and image updates. Back up this volume together with the database volume; database rows retain the generated file path and SHA-256 fingerprint.

## Runtime security baseline

The backend uses Spring Boot 4.1.2 with the embedded Tomcat 11.0.x line pinned to 11.0.30 via the `tomcat.version` property. This patch-level override keeps the supported Tomcat major/minor line while addressing CVE-2026-118028 and the fixes included in the Apache Tomcat 11.0.30 release. Re-run dependency and container scans whenever the Spring Boot or Tomcat version changes.
