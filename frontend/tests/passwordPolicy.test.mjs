import test from 'node:test'
import assert from 'node:assert/strict'
import { isPasswordWithinBcryptByteLimit, MAX_BCRYPT_PASSWORD_BYTES } from '../src/lib/passwordPolicy.ts'

test('accepts passwords at or below the BCrypt UTF-8 byte boundary', () => {
  assert.equal(MAX_BCRYPT_PASSWORD_BYTES, 72)
  assert.equal(isPasswordWithinBcryptByteLimit('a'.repeat(72)), true)
  assert.equal(isPasswordWithinBcryptByteLimit('😀'.repeat(18)), true) // 18 × 4 bytes = 72
})

test('rejects multibyte passwords that exceed 72 UTF-8 bytes', () => {
  assert.equal(isPasswordWithinBcryptByteLimit('😀'.repeat(19)), false) // 19 × 4 bytes = 76
  assert.equal(isPasswordWithinBcryptByteLimit('₹'.repeat(25)), false) // 25 × 3 bytes = 75
})
