# Browser APIs and DOM (host environment) — JavaScript reference

## Core contract
The DOM is a browser host API, not part of the ECMAScript language core. `querySelector` returns the first matching element or null. Event listeners should be attached to the intended target and removed when their lifecycle ends; an AbortSignal can own listener cleanup. Browser globals such as `document` must not be assumed in Node.js or worker environments.

## Worked example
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

## Why the example works
The function queries the supplied root, checks for missing elements, and binds one click listener using an AbortSignal. The included Node test uses EventTarget as a mock; it tests the listener contract but is not a real browser DOM or browser compatibility test.

## Boundary and failure analysis
Selectors can return null, multiple matches require `querySelectorAll`, and event listeners can leak when component lifecycles are not cleaned up. A mock cannot validate layout, bubbling, focus, accessibility tree, browser CSP, cross-origin fetch or real DOM integration; those require browser automation on supported engines.

## Common misconceptions
- Assuming `document` exists in every JavaScript runtime.
- Ignoring the null result from `querySelector`.
- Attaching listeners without a disposal/lifecycle strategy.
- Treating a mocked EventTarget test as a real browser integration pass.

## Verification checklist
- Run on the declared Node.js version where this is a Node example; run browser examples in actual supported browsers.
- Test normal, boundary and failure cases; do not infer coverage from a single happy path.
- Preserve source bytes, SHA-256, command, runtime version, stdout, stderr and exit code.
- Use Codivara's trusted runner before publication; local execution is not trusted-runner evidence.
- Obtain independent editorial approval against the linked source sections.

## Source sections checked
- [Document.querySelector()](https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector) — Selecting the first element matching a CSS selector.
- [EventTarget.addEventListener()](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener) — Event listener registration, options and abortable listeners.
- [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) — AbortController and AbortSignal lifecycle for cancellable operations.

Source edition: ECMAScript 2026; Node.js 22 host examples; browser APIs are host-specific. Sources accessed: 2026-11-15. Source mapping is complete for this topic; independent editorial approval and trusted execution remain pending.


---
Status: DRAFT
Language: JavaScript
Code SHA-256: `3b27737a8924b2ac964a462f187b4ce186c6e91529d72195ed4862d5fbbc4fad`
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
Publication: NOT_PUBLISHED

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
