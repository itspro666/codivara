# Practical lab: Modules and module resolution

## Measurable outcome
Create and import a named ESM export using a fully specified file URL.

## Prerequisites
JavaScript functions, file paths and asynchronous operations; Node.js 22.x for this host example.

## Starting code
```javascript
import assert from 'node:assert/strict';
import { mkdtemp, writeFile, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const directory = await mkdtemp(join(tmpdir(), 'codivara-module-'));
try {
  const modulePath = join(directory, 'pricing.mjs');
  await writeFile(modulePath, 'export const withTaxCents = (cents, taxBasisPoints) => Math.round(cents * (10_000 + taxBasisPoints) / 10_000);\n', { flag: 'wx' });
  const pricing = await import(pathToFileURL(modulePath).href);
  assert.equal(pricing.withTaxCents(10_000, 1_000), 11_000);
  console.log('module-resolution=file-url; total-cents=11000');
} finally {
  await rm(directory, { recursive: true, force: true });
}
```

## Guided investigation
1. Create a module with a named export and a clear input/output contract.
2. Import it with a file URL and call the export.
3. Change the import specifier to a missing file and capture the resolution error.
4. Compare `.mjs` with package-level `type: module` behavior using a separate test project.
5. Explain how browser module loading differs from Node's file-based resolution.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Create two local ES modules with a named export and a default export, then test their import paths and demonstrate a missing-export failure. Keep all temporary files inside a disposable test directory.

## Evidence required before publication
- Exact sample SHA-256: `e23d835423ae6795773d988050f489611906ca12c5f4aebcbd29db8d525864e2`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) — Exporting, importing, module scope and module graph.
- [Modules: ECMAScript modules](https://nodejs.org/docs/latest-v22.x/api/esm.html) — Node.js v22 ESM enabling, import specifiers, file URLs and resolution.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `e23d835423ae6795773d988050f489611906ca12c5f4aebcbd29db8d525864e2`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
