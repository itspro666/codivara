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
