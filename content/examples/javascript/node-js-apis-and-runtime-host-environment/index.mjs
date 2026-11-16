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
