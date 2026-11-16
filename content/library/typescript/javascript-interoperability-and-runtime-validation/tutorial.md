# Practical lab: JavaScript interoperability and runtime validation

## Measurable outcome
Explain and implement the core contract: TypeScript declarations describe expected values but are erased from emitted JavaScript. Data arriving from JSON, JavaScript libraries, browser storage or network responses is not made safe by an interface or assertion. Treat external values as unknown, validate their runtime shape and only then convert them into trusted domain values.

## Prerequisites
Node.js or browser host, a pinned TypeScript compiler, package lockfile and familiarity with basic JavaScript.

## Starter code
```typescript
type Profile = { id: string; displayName: string };
function parseProfile(input: unknown): Profile {
  if (typeof input !== 'object' || input === null) throw new TypeError('profile must be an object');
  const value = input as Record<string, unknown>;
  if (typeof value.id !== 'string' || value.id.length === 0) throw new TypeError('id is required');
  if (typeof value.displayName !== 'string') throw new TypeError('displayName must be a string');
  return { id: value.id, displayName: value.displayName };
}
const parsed = parseProfile(JSON.parse('{"id":"p-1","displayName":"Ari"}') as unknown);
console.log(parsed.id);
```

## Guided investigation
1. Record `node --version`, `npx tsc --version`, package-lock hash and the complete tsconfig used.
2. Compile the starter in a clean project using an explicit project command; preserve diagnostics and exit status.
3. Run emitted JavaScript through the declared host/module mode; do not assume the compiler executes it.
4. Apply the extension exercise: Add tests for valid input, null, array, missing id, empty id, wrong displayName type, oversized strings and malformed JSON. Compare a handwritten validator with a runtime schema library and document versioned schema behavior.
5. Introduce one deliberate invalid input or compiler error and confirm the expected failure path.
6. Restore the valid case and repeat from a clean checkout with dependencies installed from the lockfile.

## Failure and boundary analysis
`typeof null` is object, arrays also satisfy object checks, and property accessors/proxies can have side effects. Add explicit array rejection where needed, bound string lengths, validate nested arrays and catch JSON.parse syntax errors. Static predicates can be dishonest if their implementation is incomplete.

## Verification matrix
| Case | Probe | Evidence |
|---|---|---|
| Valid | Representative valid value or program path | Compiler/runtime output, exit code and hash |
| Boundary | Missing, null, empty, widened, module or configuration edge case | Diagnostic or result with exact tool versions |
| Invalid | Wrong type, malformed input or deliberately broken import/config | Failure mode, stderr and cleanup |

## Extension exercise
Add tests for valid input, null, array, missing id, empty id, wrong displayName type, oversized strings and malformed JSON. Compare a handwritten validator with a runtime schema library and document versioned schema behavior.

## Evidence to capture
- Exact TypeScript source and SHA-256
- Compiler/runtime versions, tsconfig and package-lock hash
- Exact compile and execution commands, stdout, stderr and exit codes
- Valid, boundary and invalid automated assertions
- Trusted-runner identity and independent reviewer sign-off; local execution alone is not publication approval

## Source sections checked
- [Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html) — unknown; any; type assertions; type guards and static-only type semantics.
- [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) — Runtime typeof, in, equality and user-defined type guards.
- [JSON.parse](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse) — JSON parsing returns JavaScript runtime values and can throw SyntaxError; parsed values require application validation.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These sources do not verify example execution or authorize publication.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: TypeScript
Version baseline: TypeScript 5.9.x documentation baseline; pin exact compiler, Node/browser host, module mode and target during verification
Primary source: https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
Source sections: mapped; editorial review pending.
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
