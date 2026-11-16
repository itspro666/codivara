import assert from 'node:assert/strict';

function parseSettings(text) {
  try {
    return JSON.parse(text);
  } catch (cause) {
    throw new Error('Settings payload is invalid JSON', { cause });
  }
}
assert.throws(() => parseSettings('{'), (error) => error.cause instanceof SyntaxError);

const diagnostics = new WeakMap();
const connection = { id: 'connection-7' };
diagnostics.set(connection, { lastEvent: 'connected' });
assert.equal(diagnostics.get(connection).lastEvent, 'connected');
console.log('cause=SyntaxError; weak-metadata=attached');
