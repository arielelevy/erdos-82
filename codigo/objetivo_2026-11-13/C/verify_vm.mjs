// Transport only: mathematical checks execute exclusively inside erdos3.
import { spawnSync } from 'node:child_process';
import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { gunzipSync } from 'node:zlib';

const files = ['construct.py', 'audit.py', 'remote_run.py'];
const texts = Object.fromEntries(files.map(name =>
  [name, readFileSync(new URL(name, import.meta.url), 'utf8').replace(/\r\n/g, '\n')]));
const commands = ['set -eu', 'mkdir -p /home/azureuser/objetivo_2026-11-13/C/verify',
  'cd /home/azureuser/objetivo_2026-11-13/C/verify'];
for (const name of files) {
  commands.push(`printf '%s' '${Buffer.from(texts[name]).toString('base64')}' | base64 -d > ${name}`);
}
commands.push('python3 remote_run.py');
if (!process.env.AZ_SUB) throw new Error('Falta AZ_SUB: id de la suscripción de Azure');
const azurePython = 'C:/Program Files/Microsoft SDKs/Azure/CLI2/python.exe';
const response = spawnSync(azurePython, ['-IBm', 'azure.cli', 'vm', 'run-command', 'invoke',
  '--subscription', process.env.AZ_SUB, '-g', 'ERDOS_WUS2',
  '-n', 'erdos3', '--command-id', 'RunShellScript', '--scripts', commands.join('\n'), '-o', 'json'],
  {encoding:'utf8', timeout:260000, windowsHide:true, maxBuffer:1048576});
if (response.error) throw response.error;
if (response.status !== 0) {
  process.stderr.write(response.stderr);
  process.stdout.write(response.stdout);
  process.exit(response.status ?? 1);
}
const messages = JSON.parse(response.stdout).value.map(item => item.message).join('\n');
const encoded = messages.match(/(?:^|\n)C_DATA=([A-Za-z0-9+/=]+)(?:\r?\n|$)/);
if (!encoded || !/(?:^|\n)C_EXIT=0(?:\r?\n|$)/.test(messages)) {
  throw new Error(`Remote execution failed: ${messages}`);
}
const bundle = JSON.parse(gunzipSync(Buffer.from(encoded[1], 'base64')).toString());
if (bundle.hostname !== 'erdos3') throw new Error(`Unexpected host: ${bundle.hostname}`);
for (const name of files) {
  const hash = createHash('sha256').update(texts[name]).digest('hex');
  if (bundle.sources[name] !== hash) throw new Error(`Remote source mismatch: ${name}`);
}
const evidence = new URL('../../../documentos/objetivo_2026-11-13/C/evidencia.json', import.meta.url);
if (process.argv[2] === '--export') {
  writeFileSync(evidence, bundle.witness_json);
  writeFileSync(new URL('../../../documentos/objetivo_2026-11-13/C/verificacion.json', import.meta.url),
    JSON.stringify(bundle, null, 2) + '\n');
} else if (process.argv.length !== 2) {
  throw new Error('Only --export is accepted as an optional argument');
}
const expected = readFileSync(evidence, 'utf8').replace(/\r\n/g, '\n');
if (expected !== bundle.witness_json) throw new Error('Versioned witness differs from remote construction');
const digest = createHash('sha256').update(expected).digest('hex');
process.stdout.write(JSON.stringify({host:bundle.hostname, seconds:bundle.seconds,
  sourceHashes:bundle.sources, evidenceSha256:digest, results:bundle.outputs}) + '\n');
process.stdout.write('C_VERIFICATION_EXIT=0\n');
