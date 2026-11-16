# Node.js APIs and runtime (host environment) — JavaScript interview

## Interview question
How do Node.js host APIs differ from ECMAScript features and browser Web APIs?

## Short answer
ECMAScript specifies language behavior; Node.js adds host modules such as `node:fs/promises`, `node:events` and `process`. Browser APIs such as `document` are not generally available in Node. Applications should label their runtime dependency and test it in that host.

## Detailed answer
Node exposes built-in modules for file I/O, networking, events, process lifecycle and other server-side capabilities. Importing `node:` specifiers makes the runtime dependency explicit. Promise-based APIs allow asynchronous control flow, but do not remove the need for validation, path confinement, resource cleanup or error handling. Code intended to run in both browser and Node environments should isolate host-specific adapters behind explicit interfaces and run integration tests in each target host.

## Follow-up questions
1. What is the benefit of a `node:` module specifier?
2. How does fs/promises differ from synchronous fs calls?
3. What does events.once return?
4. Why is path validation still required in Node applications?

## Practical verification prompt
Run the exact sample below in the declared host, explain one normal case, one boundary case and one failure mode, and do not claim trusted-runner or browser behavior from local Node output alone.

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
