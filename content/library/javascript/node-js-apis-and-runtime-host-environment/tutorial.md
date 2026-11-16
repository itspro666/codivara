# Practical lab: Node.js APIs and runtime (host environment)

## Measurable outcome
Use Node built-in asynchronous file and event APIs with unique temporary storage and reliable cleanup.

## Prerequisites
Node.js 22.x, ECMAScript modules, promises and basic filesystem concepts.

## Starting code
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

## Guided investigation
1. Run the sample with Node.js 22.x and record `process.versions.node`.
2. Inspect the exclusive-create flag and verify that a second write to the same path fails.
3. Await an event using `events.once` and inspect its emitted arguments.
4. Force a controlled file error and confirm the temporary directory cleanup still runs.
5. For production, design allowed-root checks and safe file names before accepting external paths.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Implement a temporary upload staging helper that uses an allowlisted directory, exclusive file creation, bounded file sizes, cleanup on all outcomes and explicit handling for permission and disk errors.

## Evidence required before publication
- Exact sample SHA-256: `2f1363c42628d89eec7598fd02139c822d7e5e15bc85a7f9a3b8bdccae4e728e`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [File system](https://nodejs.org/docs/latest-v22.x/api/fs.html) — Node.js v22 file-system APIs and promise-based operations.
- [Events](https://nodejs.org/docs/latest-v22.x/api/events.html) — EventEmitter, event dispatch and once-based promise handling.
- [Process](https://nodejs.org/docs/latest-v22.x/api/process.html) — Process runtime information and process lifecycle.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `2f1363c42628d89eec7598fd02139c822d7e5e15bc85a7f9a3b8bdccae4e728e`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
