export type TypingLineResult = {
  correctCharacters: number
  errors: number
  accuracy: number
  complete: boolean
}

export function splitTypingLines(text: string, maxCharacters = 96): string[] {
  const normalized = text.replace(/\s+/g, ' ').trim()
  if (!normalized) return []
  const words = normalized.split(' ')
  const lines: string[] = []
  let current = ''

  for (const word of words) {
    const candidate = current ? `${current} ${word}` : word
    if (candidate.length > maxCharacters && current) {
      lines.push(current)
      current = word
    } else {
      current = candidate
    }
  }

  if (current) lines.push(current)
  return lines
}

export function evaluateTypingLine(target: string, typed: string): TypingLineResult {
  let correctCharacters = 0
  let errors = 0
  for (let index = 0; index < typed.length; index += 1) {
    if (typed[index] === target[index]) correctCharacters += 1
    else errors += 1
  }
  return {
    correctCharacters,
    errors,
    accuracy: typed.length ? Math.round((correctCharacters / typed.length) * 100) : 100,
    complete: typed.length >= target.length,
  }
}

export function calculateTypingWpm(correctCharacters: number, elapsedSeconds: number): number {
  if (elapsedSeconds <= 0) return 0
  return Math.round((correctCharacters / 5) / (elapsedSeconds / 60))
}


export type TypingMode = 'Normal' | 'Pro' | 'Phone'

/**
 * Pro mode is a strict timed test: it prevents deleting already-entered
 * characters. Normal and Phone modes retain normal editing behavior.
 */
export function applyTypingModeInput(previous: string, next: string, targetLength: number, mode: TypingMode): string {
  if (mode === 'Pro' && next.length < previous.length) return previous
  return next.slice(0, targetLength)
}

export function allowsTypingPaste(mode: TypingMode): boolean {
  return mode !== 'Pro'
}
