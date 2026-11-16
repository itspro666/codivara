# Node.js APIs and runtime (host environment) — JavaScript reference

## Core contract
Node.js supplies server-side host APIs such as `node:fs/promises`, events and process metadata. These modules are not browser Web APIs and should be imported explicitly. File operations are asynchronous when using the promise API; code must still define path boundaries, collision behavior, cleanup and error handling. Runtime version data is operational evidence, not a guarantee that every platform behaves identically.

## Worked example
```javascript
import assert from 'node:assert/strict';
import { mkdtemp, writeFile, readFile, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { EventEmitter, once } from 'node:events';

const directory = await mkdtemp(join(tmpdir(), 'codivara-node-'));
try {
  const file = join(directory, 'record.txt');
  await writeFile(file, 'ready\n', { flag: 'wx' });
  assert.equal(await readFile(file, 'utf8'), 'ready\n');
  const emitter = new EventEmitter();
  const delivered = once(emitter, 'ready');
  emitter.emit('ready', { id: 7 });
  const [payload] = await delivered;
  assert.deepEqual(payload, { id: 7 });
  console.log(`node=${process.versions.node}; fs=ready; event=${payload.id}`);
} finally {
  await rm(directory, { recursive: true, force: true });
}
```

## Why the example works
The example uses Node's promise-based file API to create a file exclusively, reads it, then awaits one EventEmitter event through `events.once`. The `finally` block removes the temporary directory regardless of success or failure.

## Boundary and failure analysis
The `wx` flag prevents silently overwriting an existing file, but the example's temporary directory is not a substitute for validating user-supplied paths in a production service. File permissions, symlinks, path traversal, process termination and platform behavior must be considered at real trust boundaries.

## Common misconceptions
- Assuming Node built-in modules exist in a browser.
- Using synchronous file APIs on latency-sensitive server request paths without a measured reason.
- Trusting a user-provided path without root confinement and symlink-aware design.
- Forgetting cleanup on error or process shutdown.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara's trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [File system](https://nodejs.org/docs/latest-v22.x/api/fs.html) — Node.js v22 file-system APIs and promise-based operations.
- [Events](https://nodejs.org/docs/latest-v22.x/api/events.html) — EventEmitter, event dispatch and once-based promise handling.
- [Process](https://nodejs.org/docs/latest-v22.x/api/process.html) — Process runtime information and process lifecycle.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `2f1363c42628d89eec7598fd02139c822d7e5e15bc85a7f9a3b8bdccae4e728e`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
