# Browser APIs and DOM (host environment) — JavaScript interview

## Interview question
Why is DOM code host-specific, and how should event listener lifetimes be controlled?

## Short answer
The DOM is a browser API, not part of ECMAScript. `querySelector` can return null, and listeners should be registered with an explicit lifecycle; an AbortController can remove listeners registered with its signal. A Node mock is not a substitute for real browser tests.

## Detailed answer
The document and element APIs exist in browser host environments. Code should query within a known root, validate required elements and avoid assuming browser globals in server-side JavaScript. Event listeners retain callback references and can outlive the intended component if not removed. AbortSignal options provide a lifecycle mechanism. Tests should cover null selectors, keyboard interaction, focus, accessibility and actual browsers; a mock only validates a narrower contract.

## Follow-up questions
1. What does querySelector return when there is no match?
2. When should querySelectorAll be used?
3. How does AbortSignal remove listeners?
4. Why is a DOM mock insufficient for browser compatibility?

## Practical verification prompt
Run the exact sample below in the declared host, explain one normal case, one boundary case and one failure mode, and do not claim trusted-runner or browser behavior from local Node output alone.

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
