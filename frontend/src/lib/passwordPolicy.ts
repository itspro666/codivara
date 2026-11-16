/** BCrypt hashes at most 72 UTF-8 bytes. Keep this limit in sync with backend registration. */
export const MAX_BCRYPT_PASSWORD_BYTES = 72

export function isPasswordWithinBcryptByteLimit(password: string): boolean {
  return new TextEncoder().encode(password).byteLength <= MAX_BCRYPT_PASSWORD_BYTES
}
