# Modules and module resolution — JavaScript interview

## Interview question
How does Node.js resolve ECMAScript module specifiers, and why is a browser import not identical?

## Short answer
Node.js ESM uses explicit specifier and package rules. Relative imports normally include file extensions, while bare specifiers are resolved as packages. Browser loading also depends on URL, origin, MIME and CORS behavior.

## Detailed answer
A module exports bindings and imports dependencies into a module graph. Node determines module interpretation using `.mjs`, `.cjs` and package metadata, then resolves import specifiers under Node's ESM rules. `file:` URLs identify local modules, and dynamic import returns a promise for the module namespace. Browser modules are fetched over URLs and subject to web security and MIME rules. Production applications should use explicit module boundaries, stable package metadata and tests against the actual runtime/bundler combination.

## Follow-up questions
1. What is the difference between a relative and bare specifier?
2. When does Node treat a file as ESM?
3. What is a module namespace object?
4. Why can a module load in Node but fail in the browser?

## Practical verification prompt
Run the exact sample below in the declared host, explain one normal case, one boundary case and one failure mode, and do not claim trusted-runner or browser behavior from local Node output alone.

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
