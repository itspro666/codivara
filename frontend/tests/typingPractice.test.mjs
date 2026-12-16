import test from 'node:test'
import assert from 'node:assert/strict'
import { calculateTypingWpm, evaluateTypingLine, splitTypingLines } from '../src/lib/typingPractice.ts'

test('splits a passage into readable logical chunks without losing words', () => {
  const passage = 'A short first sentence. A second sentence for practice.'
  const lines = splitTypingLines(passage, 22)
  assert.deepEqual(lines, ['A short first', 'sentence. A second', 'sentence for practice.'])
  assert.equal(lines.join(' '), passage)
})

test('typing evaluation counts correct and incorrect characters', () => {
  assert.deepEqual(evaluateTypingLine('hello', 'hez'), {
    correctCharacters: 2,
    errors: 1,
    accuracy: 67,
    complete: false,
  })
})

test('a line completes at its expected character length, even with mistakes', () => {
  assert.equal(evaluateTypingLine('book', 'boox').complete, true)
})

test('WPM uses five characters as one word', () => {
  assert.equal(calculateTypingWpm(100, 60), 20)
  assert.equal(calculateTypingWpm(100, 0), 0)
})

test('normalizes whitespace and returns no lines for empty passages', () => {
  assert.deepEqual(splitTypingLines('  learn  every\n day  ', 20), ['learn every day'])
  assert.deepEqual(splitTypingLines('   '), [])
})

test('WPM remains zero for a non-positive elapsed duration', () => {
  assert.equal(calculateTypingWpm(100, -1), 0)
})
