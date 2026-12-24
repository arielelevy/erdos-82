# Revisión a mano de los frentes 02, 03 y 04 · 24/12/2026

Coordinadora (`claude-fable-5-2`), una lectura, sin VM. **No es un gate.** Contrasté los informes con las fuentes
locales de la prueba de Howe (`.temp/A/p82/P82/`, sin versionar) y rehíce las cuentas que se indican.
**Nada se presenta como probado hasta compilarlo y pasarlo por otro agente.**

> **Actualización, 24/12 12:01 UTC.** Lo que acá figura como «depende de compilar» ya compiló, y hubo gates de otro
> modelo (14, 15, 16 y 19): ver «Estado final» en `LEEME.md`. Correcciones a esta nota que salen del informe 16:
> los cuellos en `exp₄` son tres (`tilt_window`, `prior_density` y `pattern_uniform`, Part008:1339), no dos; y
> «sólo 02» da `exp₆` con `prior_density` de segundo cuello, como dice la tabla.

## Resumen

| Frente | Afirmación central | Depende de compilar | Estado tras esta lectura |
|---|---|---|---|
| 02 | `choose_sparse` admite un testigo con `e^T` polinomial | **Sí** (`Sparse02.lean`), aunque la cuenta cierra en papel | Lema: cuenta verificada a mano. Umbral `exp₆`: lectura candidata |
| 03 | extracción simultánea de los cuatro bloques, `1/ξ` en `exp₁` | **Sí, todo** (`Flat03.lean`, 582 líneas) | Sin verificar. Si compila, el encaje queda chequeado por tipos |
| 03 | la dependencia `β < 2ξ` es necesaria con la norma como caja negra | No | Cuenta de normas verificada a mano; no cotejé `NormLE` |
| 04 | con los tres recortes el piso es `exp₄`, por `prior_density` | No | Enunciado de `prior_density` cotejado; alturas tomadas de las notas |
| 04 | el factorial cuesta `exp₃` y se puede sacar en papel | No | Sin revisar |

## Frente 02 · `choose_sparse`

- **Cotejado en la fuente.** `Part009`: `choose_sparse` es `∃ α > 0, ∀ L ≥ 0, ∃ d ≥ 0, 2AL·e^{−d} + 10⌊αL⌋d ≤ δL/1000`, con
  testigo `d = 4000A/δ` y `α = δ/(20000d)`. Coincide con el informe. Se usa en `Part009:1192`; la llamada de
  `Part014:167` tiene otros argumentos y otra forma de resultado, así que parece ser otro lema con el mismo nombre
  (no abrí su definición).
- **Cuenta rehecha.** Con `d = log(1+4000A/δ)` y `α = δ/(20000d)`: `2AL·e^{−d} = 2AL/(1+4000A/δ) ≤ δL/2000` y
  `10·αL·d = δL/2000`. Suma `δL/1000`. Y `e^{2δ/α} = e^{40000d} = (1+4000A/δ)^{40000}`. Cierra.
- **Sin cotejar.** Que lo de aguas abajo use sólo la existencia de `α` y que `T` sea `2δ/α`; el segundo lema del
  archivo (`weight_forced`); y las alturas `exp₄` de `1/δ`, `g` y `m`, que el informe toma de `L_contraste.md`.
- **Depende de compilar:** que `choose_sparse_log` y `weight_forced` elaboren con los tres axiomas habituales.

## Frente 03 · extracción simultánea

- **Qué dice.** En vez de sacar un par con norma chica y buscar el resto adentro (lo que obliga a `β < ξ` y suma una
  exponencial por vuelta), arma primero los cuatro conjuntos sin norma y obtiene la norma en cada par final con
  `piece_dichotomy`. `1/ξ` baja de `exp₃` a `exp₁`.
- **Cotejado en la fuente.** `Part000`: `Four G R s r ε δ` es `Family R 4 s (Crossing G · · r ε δ)` y `PoolLemma` es
  `∀ C ρ σ M B …, ∃ D ξ > 0, ∀ᶠ n, … Conclusion G R σ D ξ M B (exp(−log n/log log n))`. En `Flat03.lean`,
  `pool_lemma_flat` tiene tipo `PoolLemma`, el del proyecto, y `target_flat` llega al límite final con
  `conditional_limit (pool_lemma_flat …) (construct_sample …)`. **Si el archivo compila, el encaje con el resto de la
  prueba queda verificado por el tipo**, sin depender de la lectura de nadie.
- **Cuenta rehecha (afirmación 4).** `A(x,y) = f(x)·g(y)` sobre `F₂^d`, `g = 0` en `T'`: fuera de `T'` es una Hadamard
  con multiplicidades, de norma relativa `2^{−d/2} ≤ √b`; en `T'` es constante, de norma `√b`. Total `≤ 2√b`, que es
  `≤ n^{−ξ}` si `ξ < β/2`. Cierra como cuenta de normas de operador.
- **Definición de `ξ`, leída y rehecha.** `capL = min(1, σ/(16384·D·log 2))`, `depth = ⌈100·H·log 8/capL⌉` y
  `ξ = 1/(128·4^{depth})`, con `H` la constante absoluta de `Marton.exists_ggmt`. Como `1/min(1,a) ≤ 1 + 1/a`, sale
  `1/ξ ≤ 128·exp(2 log 2·(100·H·log 8·(1 + 16384 log 2·D/σ) + 1))`, que es el enunciado de `xi_inv_le`: una sola
  exponencial en `D/σ`. Y `opRate(log n/4, j) = 3·exp(−log n/(64·4^j)) = 3·n^{−2ξ}` con la definición de
  `Part015:513`, que es la norma que `four_at_once` entrega. Las dos cuentas cierran en papel.
- **Sin cotejar.** Las 582 líneas de Lean, que no leí una por una (en particular la prueba de `four_at_once`); que
  `D ≍ C⁴log⁵C` y `1/σ ≍ C log C`; y toda la tabla de umbrales «leídos con el `ξ` nuevo».
- **Depende de compilar:** las afirmaciones 1, 2 y 3 enteras. El informe dice que compiló en 7 s y que `leanchecker`
  pasó, pero el archivo de trabajo se borró y el frente se cortó por el límite de uso: no hay registro traído.
- **Ojo:** el archivo no trae `sorry`, `axiom`, `native_decide` ni `unsafe` (búsqueda de texto). Eso no reemplaza a
  `#print axioms`, que está al final del archivo.

## Frente 04 · piso del método

- **Cotejado en la fuente.** `Part013:235`: `prior_density` es `∀ᶠ L, ∀ K, 0 < K → K ≤ exp(aL/(log L)⁴) →
  2^{d+1}·log K ≤ δL/8`, y su prueba usa `log_power_large 4 (8·2^{d+1}·a/δ)`. Coincide con lo que citan 02 y 04.
- **Coincidencia entre frentes.** 02, 03 y 04 leyeron por separado que `prior_density` no está en ninguno de los tres
  recortes de `L_tasa_umbrales.md`. Los tres son del mismo día y dos del mismo modelo: es un indicio, no un gate.
- **Sin cotejar.** Que `d ≍ (1/l)·log(D'/δ)` con `l ≍ ξ/D'`; los exponentes de `H` de la tabla `Tiny`; el `grep` de
  `∀ᶠ` en `Part028`–`030`; y la prueba en papel de que el factorial se puede sacar.
- **Depende de compilar:** nada. Es todo lectura y cuentas en papel.

## Qué cambiaría si se confirma

Lectura mía, sumando los tres informes; ninguno la escribe entera y **no es un teorema**:

| Cambios | Cuello | Umbral candidato |
|---|---|---|
| ninguno (estado del repo) | `tilt_window` | `exp₇` |
| sólo 02 | `tilt_window` y `prior_density` | `exp₆` |
| sólo 03 | `tilt_window` | `exp₅` |
| 02 y 03 | `tilt_window` y `prior_density` | `exp₄` |

Con 02 y 03 la tasa candidata sería `F(n) ≥ c·log n·(log₄ n)^{1/5}/(log₅ n)^{6/5}`. Sigue faltando lo mismo que en
`GATE_L.md`: decidir que ningún umbral sin leer supera el cuello, ahora contra un cuello más bajo.
La frase de `L_tasa_umbrales.md` sobre el «piso natural `exp₃`» queda en duda y habría que corregirla.

## Qué falta
1. Compilar `Sparse02.lean` y `Flat03.lean` en la VM (`cierre_vm.sh`) y guardar los registros.
2. Gate de otro agente sobre `Flat03.lean`: la definición de `xi`, `xi_inv_le` y `four_at_once`.
3. Releer los umbrales contra el cuello nuevo. Es la tabla que la ola 2 dejó parcial.
