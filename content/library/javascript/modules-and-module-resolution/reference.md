# Modules and module resolution — JavaScript reference

## Core contract
ECMAScript modules define explicit imports and exports, module-scoped bindings and a dependency graph. In Node.js, module interpretation and resolution also depend on file extensions, package metadata and specifier rules. A relative import is not the same as a bare package specifier, and CommonJS interoperability has defined limits.

## Worked example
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

## Why the example works
The example creates a real `.mjs` file, imports it through its `file:` URL and calls a named export. The example uses integer minor currency units and basis points so the tested value avoids a binary floating-point money calculation. The `finally` block removes the temporary module directory even if import or assertion fails.

## Boundary and failure analysis
Node's ESM resolution requires explicit relative file extensions and follows Node's documented package rules. Browser module loading additionally depends on HTTP origin, MIME type and CORS. Do not assume a module specifier resolves identically across browser, Node and bundler environments.

## Common misconceptions
- Omitting a required extension from a Node relative ESM specifier.
- Confusing a package name (bare specifier) with a relative file path.
- Assuming importing a module is equivalent to executing a classic browser script.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara's trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) — Exporting, importing, module scope and module graph.
- [Modules: ECMAScript modules](https://nodejs.org/download/release/v22.23.0/docs/api/esm.html) — Node.js v22.23.0 ESM enabling, import specifiers, mandatory file extensions, file URLs and resolution algorithm.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources re-opened and checked: 2026-11-19. The Node.js source uses a version-pinned v22.23.0 release URL. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `e23d835423ae6795773d988050f489611906ca12c5f4aebcbd29db8d525864e2`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
