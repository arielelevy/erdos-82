# A · Procedencia y enunciado de la prueba de #82

23/12/2026. Autor: teorema-A (`claude-opus-5-6`). **Estado: PARCIAL.** Hay fuente completa y pública; el `Main.lean`
original de conjectures.io no se consiguió.

## Qué se consiguió
- Repo público `CGandGameEngineLearner/goldbach-proofs`, commit `dd81e2d790b6f31d4d411b771a435043374af6a2` (16/12/2026).
  Archivos: `lean/Conjectures/Erdos/P82.lean` y `P82/Part000`–`Part036` (69.292 líneas).
- Su encabezado dice que es una **adaptación** del envío `d1dfe82e…` de conjectures.io, cuenta JenW1N. Autores
  declarados: Will Howe, Grant Huffman, Jensen Kohlmeyer y Liam Kruer. La parte PFR lleva licencia Apache 2.0.
- Huellas: `fuentes_sha256.txt`. `P82.lean` = `0b7bd568…f099`.

## Qué no se consiguió
- El original: conjectures.io respondió 522; web.archive, 503/404; archive.ph pidió CAPTCHA y no se sorteó.
- Por eso **no consta que el port sea idéntico al original**. Consta que el port prueba el enunciado.
- No encontré artículo ni revisión por pares. `plasma-ai` lo lista como «Claimed» sin reproducirlo.

## Enunciado, comparado con `formal-conjectures`
- `IsRegularInduced S`: `S` es subgrafo inducido y existe `k` con todos sus grados iguales a `k`.
- `F n`: supremo de los `k` tales que **todo** grafo de `n` vértices tiene un inducido regular con al menos `k` vértices.
- `target`: `F n / log n → ∞`.

Las definiciones de `Part000` son las de `formal-conjectures` (commit `7d1a8c99…`), iguales a las de `main` el 23/12.
No me apoyé sólo en leerlas: `Gate.lean` usa las definiciones copiadas aparte de `formal-conjectures` y deduce de la
prueba `FC82.erdos_82 : Tendsto (fun n => F n / Real.log n) atTop atTop` (informe B).

El módulo tope da la forma elemental: `∀ C > 0 ∃ N ∀ n ≥ N ∀ G en n vértices ∃ S, d`: `C·log n ≤ |S|` y todo vértice
de `S` tiene grado `d` dentro de `S`.

`formal-conjectures` todavía marca `erdos_82` como `research open`, con `sorry`. Es estado de catálogo, no una objeción.
