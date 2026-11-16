import assert from 'node:assert/strict';
import { mkdtemp, writeFile, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const directory = await mkdtemp(join(tmpdir(), 'codivara-module-'));
try {
  const modulePath = join(directory, 'pricing.mjs');
  await writeFile(modulePath, 'export const withTaxCents = (cents, taxBasisPoints) => Math.round(cents * (10_000 + taxBasisPoints) / 10_000);\n', { flag: 'wx' });
  const pricing = await import(pathToFileURL(modulePath).href);
  assert.equal(pricing.withTaxCents(10_000, 1_000), 11_000);
  console.log('module-resolution=file-url; total-cents=11000');
} finally {
  await rm(directory, { recursive: true, force: true });
}
