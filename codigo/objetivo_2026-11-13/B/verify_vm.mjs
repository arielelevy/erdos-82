// Transport only: all graph generation, solving and tests execute in erdos3.
import { spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';

if (!process.env.AZ_SUB) throw new Error('Falta AZ_SUB: id de la suscripción de Azure');
const azurePython = 'C:/Program Files/Microsoft SDKs/Azure/CLI2/python.exe';
const sources = ['q0_enum.cpp', 'census.py', 'test_q0.py', 'summarize.py'];
const hashes = sources.map(name => {
  const file = fileURLToPath(new URL(name, import.meta.url));
  const hash = createHash('sha256').update(readFileSync(file, 'utf8').replace(/\r\n/g, '\n')).digest('hex');
  return `${hash}  ${name}`;
});
const sourceCheck = `printf '%s\\n' ${hashes.map(line => `'${line}'`).join(' ')} | sha256sum -c -`;
const script = readFileSync(new URL('./verify.sh', import.meta.url), 'utf8')
  .replace(/\r\n/g, '\n').replace('# SOURCE_CHECK', sourceCheck);
const result = spawnSync(azurePython, ['-IBm', 'azure.cli', 'vm', 'run-command', 'invoke',
  '--subscription', process.env.AZ_SUB, '-g', 'ERDOS_WUS2',
  '-n', 'erdos3', '--command-id', 'RunShellScript', '--scripts', script, '-o', 'json'],
  { encoding: 'utf8', timeout: 260000, windowsHide: true, maxBuffer: 1048576 });
if (result.error) throw result.error;
if (result.status !== 0) {
  process.stderr.write(result.stderr);
  process.stdout.write(result.stdout);
  process.exit(result.status ?? 1);
}
const response = JSON.parse(result.stdout);
const messages = response.value.map(v => v.message).join('\n');
process.stdout.write(messages + '\n');
for (const line of hashes) {
  if (!messages.split(/\r?\n/).includes(line)) throw new Error(`Remote source mismatch: ${line}`);
}
const evidence = new URL('../../../documentos/objetivo_2026-11-13/B/evidencia.json.gz', import.meta.url);
const expectedEvidenceHash = createHash('sha256').update(readFileSync(evidence)).digest('hex');
if (!messages.includes(`${expectedEvidenceHash}  results/DELIVERABLE.json.gz`)) {
  throw new Error('Remote census inputs differ from the versioned evidence');
}
if (!/(?:^|\n)B_Q0_EXIT=0(?:\r?\n|$)/.test(messages)) {
  throw new Error('Remote verification did not report a successful exit');
}
