# Practical lab: Browser APIs and DOM (host environment)

## Measurable outcome
Create a lifecycle-safe DOM event binding and distinguish mocked contract tests from real browser verification.

## Prerequisites
HTML elements, CSS selectors, event listeners and basic JavaScript modules.

## Starting code
```javascript
import assert from 'node:assert/strict';

function bindSearch(root, onSearch) {
  const input = root.querySelector('[data-search]');
  const button = root.querySelector('[data-submit]');
  if (!input || !button) throw new Error('Search form elements are missing');
  const controller = new AbortController();
  button.addEventListener('click', () => onSearch(input.value.trim()), { signal: controller.signal });
  return () => controller.abort();
}

class MockButton extends EventTarget {}
const input = { value: '  codivara  ' };
const button = new MockButton();
const root = { querySelector: (selector) => selector === '[data-search]' ? input : selector === '[data-submit]' ? button : null };
const calls = [];
const dispose = bindSearch(root, (term) => calls.push(term));
button.dispatchEvent(new Event('click'));
dispose();
button.dispatchEvent(new Event('click'));
assert.deepEqual(calls, ['codivara']);
console.log('mock-dom-listener=once; abort-cleanup=passed');
```

## Guided investigation
1. Create a form with the two data attributes used by the function.
2. Call the function with the form as the root and verify trimmed input reaches the callback.
3. Test missing input and missing button behavior.
4. Call the returned cleanup function and verify later clicks no longer invoke the callback.
5. Repeat in a real browser with keyboard, focus, accessibility and browser-engine tests before production use.

## Test matrix
| Case | Required assertion/evidence |
|---|---|
| Normal | Verify the central contract with an assertion and capture output. |
| Boundary | Exercise an empty, missing, exhausted, invalid or maximum-boundary case relevant to this topic. |
| Failure | Verify rejection, thrown error, cancellation or cleanup behavior as relevant. |

## Extension exercise
Build a search form component that validates missing DOM elements, handles keyboard and button submission once, aborts listeners on teardown and passes real browser tests in Chromium and Firefox.

## Evidence required before publication
- Exact sample SHA-256: `3b27737a8924b2ac964a462f187b4ce186c6e91529d72195ed4862d5fbbc4fad`
- Runtime/host version and exact execution command
- Trusted-runner execution record; browser topics require actual browser-engine tests
- Independent editorial approval against all cited sections

## Source sections checked
- [Document.querySelector()](https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector) — Selecting the first element matching a CSS selector.
- [EventTarget.addEventListener()](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener) — Event listener registration, options and abortable listeners.
- [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) — AbortController and AbortSignal lifecycle for cancellable operations.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `3b27737a8924b2ac964a462f187b4ce186c6e91529d72195ed4862d5fbbc4fad`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED
