import test from 'node:test'
import assert from 'node:assert/strict'
import { fitUtf8Source, utf8ByteLength } from '../src/lib/utf8Source.ts'

test('counts UTF-8 bytes rather than UTF-16 code units', () => {
  assert.equal(utf8ByteLength('abc'), 3)
  assert.equal(utf8ByteLength('é'), 2)
  assert.equal(utf8ByteLength('₹'), 3)
  assert.equal(utf8ByteLength('😀'), 4)
})

test('truncates only at complete Unicode code-point boundaries', () => {
  assert.equal(fitUtf8Source('abcé', 4), 'abc')
  assert.equal(fitUtf8Source('a😀b', 5), 'a😀')
  assert.equal(fitUtf8Source('😀', 3), '')
  assert.equal(fitUtf8Source('a₹b', 4), 'a₹')
})

test('preserves all input when it fits and handles zero byte budgets', () => {
  assert.equal(fitUtf8Source('alpha\nβeta\n', 64), 'alpha\nβeta\n')
  assert.equal(fitUtf8Source('anything', 0), '')
  assert.equal(fitUtf8Source('', 0), '')
})

test('rejects invalid byte budgets', () => {
  assert.throws(() => fitUtf8Source('a', -1), RangeError)
  assert.throws(() => fitUtf8Source('a', 1.5), RangeError)
})
