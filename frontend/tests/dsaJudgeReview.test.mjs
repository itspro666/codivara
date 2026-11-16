import test from 'node:test'
import assert from 'node:assert/strict'
import { hasUnsavedTestCaseChanges } from '../src/lib/dsaJudgeReview.ts'

const persisted = Object.freeze({
  title: 'Empty input',
  stdin: '0\n',
  expectedStdout: '0\n',
  hidden: true,
  sortOrder: 10,
})

test('an unchanged testcase is eligible for its normal review flow', () => {
  assert.equal(hasUnsavedTestCaseChanges(persisted, { ...persisted }), false)
})

test('editing any testcase field is detected as unsaved', async (t) => {
  const variants = [
    ['title', { title: 'Renamed case' }],
    ['stdin', { stdin: '1\n' }],
    ['expected output', { expectedStdout: '1\n' }],
    ['visibility', { hidden: false }],
    ['sort order', { sortOrder: 11 }],
  ]
  for (const [field, change] of variants) {
    await t.test(field, () => {
      assert.equal(hasUnsavedTestCaseChanges(persisted, { ...persisted, ...change }), true)
    })
  }
})
