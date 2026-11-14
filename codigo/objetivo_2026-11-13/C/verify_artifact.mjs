// Offline integrity check only. Does not construct, enumerate or solve graphs.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';

const text = url => readFileSync(url, 'utf8').replace(/\r\n/g, '\n');
const sha = value => createHash('sha256').update(value).digest('hex');
const folder = new URL('../../../documentos/objetivo_2026-11-13/C/', import.meta.url);
const evidence = text(new URL('evidencia.json', folder));
const receiptText = text(new URL('verificacion.json', folder));
const evidenceHash = '5db8f6c8bca897b27f39374f18d343523e89e14518b91641abe203b3894a68fd';
const receiptHash = '18c8dccdcc3c171fe53d1868c5f36807094d13c488ba3d920d5409ba2cc60e79';
assert.equal(sha(evidence), evidenceHash, 'Versioned witness changed');
assert.equal(sha(receiptText), receiptHash, 'Remote receipt changed');
const receipt = JSON.parse(receiptText);
assert.equal(receipt.hostname, 'erdos3', 'Receipt is not from the declared VM');
assert.equal(receipt.witness_json, evidence, 'Receipt/witness byte mismatch');
for (const name of ['construct.py', 'audit.py', 'remote_run.py']) {
  assert.equal(sha(text(new URL(name, import.meta.url))), receipt.sources[name],
    `Source differs from remotely verified source: ${name}`);
}
assert.equal(sha(text(new URL('verify_vm.mjs', import.meta.url))),
  '936d2c71813e23ba69670767e2e5e457729f321f98b7d0d3d32f69d761a8cfec',
  'Remote transport differs from the executed version');
process.stdout.write(JSON.stringify({integrity:'ok', recordedHost:receipt.hostname,
  evidenceSha256:evidenceHash, receiptSha256:receiptHash,
  localMathematicalExecution:false}) + '\n');
