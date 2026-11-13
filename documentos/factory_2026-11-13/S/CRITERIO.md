# Frente S — control de poder y criterio, fijados ANTES de medir (13/11/2026, 15:58 UTC)

Procedencia: frente S de la ola 4 (Claude Code, claude-opus-5-5). Sin gate.

**Instrumento.** `codigo/factory_2026-11-13/S/S_busca.jl`: recocido con 2-swap que preserva grados
(prob. 0,7) y volteo de un par (0,3), restricción de spread dura, siembra desde cuatro familias fijadas
(`gnp`, `sbm` de dos bloques con densidades al azar, `circ` bicirculante al azar, `rc` regular ± 2-factor o
matching en la mitad). Ninguna familia es `Q_t` ni lo contiene por construcción. Presupuesto normalizado:
`pasos = 2000·C(n,2)`. Evaluación exacta por el B&B de D2.

**Control de poder (ficha, punto 2).** Pasa `(modo, n)` si **al menos 2 de 8 semillas** (2 por familia)
alcanzan el objetivo:

| modo | n | objetivo | fuente |
|---|---|---|---|
| `h` (halving, cualquier spread ≥ 2) | 16 | 8 = n/2 | `Q_8` (D) |
| `h` | 20 | 10 = n/2 | `Q_10` (D) |
| `h1s2` (mín `h₁`, spread 2) | 10 | 6 | exhaustivo T |
| `h1s2` | 11 | 7 | exhaustivo T |
| `Fs2` (mín `F`, spread 2) | 10 | 4 | exhaustivo T |
| `Fs2` | 11 | 5 | exhaustivo T |
| `Fs1` (mín `F`, spread ≤ 1) | 10 | 5 | censo exacto D (`tabla_n10.csv`, 736 grafos) |

Extra (no forma parte del criterio): `h` a `n = 16, 20` sembrando sólo desde `G(n,½)`.

**Regla de lectura.** Si el control de un modo no pasa, toda medición de ese modo se informa como cota
superior de búsqueda y nada más. Aun con control cumplido, un mínimo hallado a `n ≥ 12` es cota superior
del mínimo verdadero (un testigo); sólo el testigo está certificado (CP-SAT, SAT en `k` y UNSAT en `k+1`).

**Medición (si el control pasa).** `h1s2`, `Fs2`, `Fs1` a `n = 24, 28, 32`, 2000 pasos por arista, 8
semillas apareadas por número de semilla entre modos.
