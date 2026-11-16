const encoder = new TextEncoder()

export function utf8ByteLength(value: string): number {
  return encoder.encode(value).length
}

/** Truncate at a Unicode code-point boundary without exceeding the UTF-8 byte budget. */
export function fitUtf8Source(value: string, maxBytes: number): string {
  if (!Number.isSafeInteger(maxBytes) || maxBytes < 0) {
    throw new RangeError('maxBytes must be a non-negative safe integer')
  }

  let bytes = 0
  let output = ''
  for (const character of value) {
    const size = encoder.encode(character).length
    if (bytes + size > maxBytes) break
    output += character
    bytes += size
  }
  return output
}
