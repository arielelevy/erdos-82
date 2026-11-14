// Restore the author's reviewed baseline in a clean checkout; never derive it from a run.
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const directory = dirname(fileURLToPath(import.meta.url));
const config = JSON.parse(readFileSync(resolve(directory, 'pruebas-agenticas.json'), 'utf8'));
const root = resolve(directory, config.raiz);
const source = resolve(root, 'documentos/objetivo_2026-11-13/B/pruebas-baseline.json');
const baseline = readFileSync(source, 'utf8');
const entries = JSON.parse(baseline);
if (entries.length !== config.casos.length || config.casos.some(caso =>
  entries.filter(entry => entry.id === caso.id && entry.codigo === 0).length !== 1)) {
  throw new Error('Versioned baseline does not cover the configured cases');
}
const results = resolve(root, config.resultados);
mkdirSync(results, { recursive: true });
writeFileSync(resolve(results, 'baseline.json'), baseline);
console.log('Prepared the versioned Q0 baseline; no tests executed and no baseline approved.');
