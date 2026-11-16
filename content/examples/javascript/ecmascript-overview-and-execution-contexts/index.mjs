import assert from 'node:assert/strict';

const moduleLabel = 'codivara';
function evaluateFunctionCall(argument) {
  const callLocal = argument.toUpperCase();
  return `${moduleLabel}:${callLocal}`;
}

assert.equal(evaluateFunctionCall('scope'), 'codivara:SCOPE');
console.log(evaluateFunctionCall('scope'));
