# Encargo 58 · Gate: los lemas en Lean propios de los gates 14 y 15

24/12/2026. Un agente (`claude-fable-5-2`), sin subagentes. La sesión se cortó una vez; este es el informe de la
segunda. `~/howe82` existe y no se tocó. Rutas `PartNNN:línea` relativas a `~/howe82/Conjectures/Erdos/P82/`.

**Aviso de independencia:** el gate 14 lo escribió el mismo modelo que hace este cotejo (`claude-fable-5-2`); el 15 es de
`claude-opus-5-6`. Es gate de un agente en los dos casos.

## Dictamen por punto

| # | Objeto | Enunciado dice lo que el informe afirma | Vacuidad | Recompilación propia y axiomas |
|---|---|---|---|---|
| 1 | G15 `choose_sparse_log` | **pasa** | **pasa** | **pasa** |
| 2 | G15 `choose_width_log`, `parameter_window_log`, `uniform_log`, `choose_log`, `choose_budget_log`, `choose_delta_exp` | **pasa** (lectura) | **pasa** | **pasa** |
| 3 | G15 `parameters_log` | **pasa**, con una precisión de nombres | **pasa** | **pasa** |
| 4 | G15 `tilt_umbral` | **pasa** | **pasa** | **pasa** |
| 5 | G15 `target_log`, `construct_sample_log` | **pasa**, con una precisión | no aplica | **pasa** |
| 6 | G15 `prior_density_forzosa` | **pasa** | **pasa** (es una equivalencia) | **pasa** |
| 7 | G15 `sender_log_forzosa` | **pasa** | **pasa** | **pasa** |
| 8 | G14: no escribió teoremas; dos `example … := rfl` y `#check`/`#print` | **pasa**, con una precisión sobre qué prueba un `rfl` entre pruebas | no aplica | **pasa** |
| 9 | G14: cinco mutaciones | las cinco son las que el informe describe (diff leído) | no aplica | **pasa**: las cinco fallan |

## Qué queda probado (por lectura de la fuente; la recompilación va aparte)

### Gate 15, `Cadena15.lean` (espacio `Bounty.Regular82.Gate15`, salvo `target_log` en la raíz)

- **`choose_sparse_log`** `{A δ} (0 < A) (0 < δ) : ∃ α > 0, exp(2δ/α) = peso A δ ∧ ∀ L ≥ 0, ∃ d ≥ 0,
  2·A·L·exp(−d) + 10·⌊αL⌋₊·d ≤ δL/1000`, con `peso A δ := (1+4000A/δ)^40000`. Es el enunciado de `choose_sparse`
  más la igualdad, como dice el informe. Hipótesis: sólo las dos positividades. No es vacuo.
- **`choose_width_log`**: hipótesis extra `hw₀ : exp(2δ/α) = peso A δ`. No lo vuelve vacuo: `choose_sparse_log` produce
  un `α` que la cumple, y `choose_budget_log` lo encadena. Conclusión: `exp T = peso`, `σ = δ²/(320000·A·(peso+g)²)`,
  `η = δ/(800·A·(peso+g))` y las tres cotas de `choose_width`. Coincide con el informe (§3, primer renglón).
- **`parameters_log`**: mismas hipótesis que `Post.parameters` (Part014:1524, cotejado: `1 ≤ A`, `0 < ξ`, `0 < D`,
  `0 < σ < 1/4`, `GGMT 2 H`, `1 ≤ H`, `a` real). Conclusión: `∀ᶠ L, ∃ z : Parameters A ξ (capRate ξ σ D) D a L,
  z.δ = ξ/8/100/(z.m+1) ∧ exp z.W = peso A z.δ ∧ z.η = z.δ²/(320000·A·(peso A z.δ + z.g)²)`. Es más fuerte que
  `Nonempty (Parameters …)` y no agrega hipótesis.
  **Precisión:** el campo `z.η` de `Parameters` es el `σ` de `choose_width_log` (el `η₀` de `Ready`), no su `η`. El
  informe lo escribe bien en la fórmula (`z.η = z.δ²/(320000…)`) pero el renglón anterior llama `η` a
  `δ/(800A(P+g))`; son dos cantidades distintas con la misma letra. El `η` que entra en `tilt_window` no queda en
  ningún campo de `z`: sólo está en el enunciado de `choose_width_log` y en `tilt_umbral`.
- **`tilt_umbral`** `(1 ≤ A) (0 < δ) (0 < L) (0 < log L) (4800·A²·(peso A δ + g)/δ ≤ (log L)^56) : ∀ h,
  |h − senders L/2| ≤ 3·tol A L → |2(h/senders L) − 1| ≤ δ/(800·A·(peso A δ + g))`. La conclusión es, letra por
  letra, la de `tilt_window` (Part008:1032) con `η = δ/(800A(peso+g))`. Las hipótesis se cumplen para todo `L`
  grande (el lado izquierdo no depende de `L`), así que no es vacuo. Es condición **suficiente**: el archivo no
  prueba que `(log L)^56 ≳ …` sea necesario, y el informe tampoco lo afirma.
- **`target_log`**: mismo tipo que `Bounty.target`. **Precisión:** como es una `Prop`, tener otra prueba no dice nada
  nuevo sobre el enunciado; lo que aporta es que la cadena `*_log` cierra hasta `SampleConstruction`
  (`construct_sample_log`) y `conditional_limit`, sin `sorry`. El informe lo presenta así («camino B»).

### Gate 15, `Cuellos15.lean`

- **`prior_density_forzosa`** `(0 < δ) (0 < L) (0 < log L) (h : ∀ K, 0 < K → K ≤ exp(aL/(log L)^4) →
  2^(d+1)·log K ≤ δL/8) : 8·2^(d+1)·a/δ ≤ (log L)^4`. La hipótesis `h` es, letra por letra, la conclusión de
  `prior_density` (Part013:235) en un `L` fijo. No es vacuo: `h` vale para `L` grande (lo da `prior_density`), y de
  hecho `h` equivale a la conclusión (tomando `K = exp(…)`, que es lo que hace la prueba). Con `a ≤ 0` la conclusión
  es trivial; el informe la usa con `a = expandedBound C + 2 > 0`.
- **`sender_log_forzosa`** `(0 ≤ C) (0 < ε) (0 < L) (0 < log L) (h : senders L·(C·log L) ≤ εL) : C/ε ≤ (log L)^23`.
  `h` es la conclusión de `sender_log_small` (Part008:945) en un `L` fijo. No vacuo. Usa sólo `senders_low`
  (Part003:644, `raw L 24 ≤ senders L`, leído). Dice lo que el informe: «su conclusión obliga a `(log L)^23 ≥ C/ε`».

### Gate 14

- **No hay lemas nuevos del gate 14.** `_gate14/orig/Flat03.lean` es idéntico byte a byte (`cmp`) a
  `_gate_lean/Flat03.lean`, del frente 03. `chk/Flat03.lean` agrega 20 líneas al final: dos `example`, siete
  `#check`, tres `#print` y tres `#print axioms`. El encargo presupone lemas que no existen; lo que hay para cotejar
  son los dos `example`.
- `example : target_flat = Bounty.target := rfl` y el análogo `pool_lemma_flat … = pool_of_ggmt …`. **Precisión:**
  entre dos pruebas de una `Prop`, `rfl` compila siempre que los **tipos** sean iguales por definición (irrelevancia
  de pruebas). Así que estos `example` certifican «mismo enunciado, salvo desplegar definiciones», que es lo que el
  informe 14 afirma en el punto 2 («`target_flat` = teorema de Howe»). No certifican nada sobre las pruebas, y el
  informe no dice que lo hagan. Los `#check` del registro muestran además los dos tipos impresos idénticos.
- Mutaciones (diff contra `orig`, leído): m1 exponente `2·depth → 1·depth` en `xi`; m2 `128 → 64` en `xi`; m3
  `100 → 50` en `depth`; m4 `4096 → 2048` en `capL`; m5 `16384 → 8192` en el enunciado de `xi_inv_le`. Una línea cada una.

## Recompilación propia — hecha, todo coincide

Comando: `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>` (Lean 4.36.0, contra los módulos de
`~/howe82`), nueve procesos a la vez; salidas en `/tmp/g58/*.out` (no versionadas), terminadas 16:51 UTC.

| Archivo | Código | Errores | `#print axioms` (salida mía) |
|---|---|---|---|
| `_gate15/Cadena15.lean` | 0 | 0 | `parameters_log`, `tilt_umbral`, `target_log`: `propext`, `Classical.choice`, `Quot.sound` |
| `_gate15/Cuellos15.lean` | 0 | 0 | `prior_density_forzosa`, `sender_log_forzosa`: los mismos tres |
| `_gate14/orig/Flat03.lean` | 0 | 0 | `pool_explicit`, `xi_inv_le`, `target_flat`: los mismos tres |
| `_gate14/chk/Flat03.lean` | 0 | 0 | además `four_at_once`, `pool_lemma_flat`, `const_split`: los mismos tres; los dos `example … := rfl` compilan |
| `m1` | 1 | 2 (líneas 345 y 532) | `sorryAx` en los tres |
| `m2` | 1 | 2 (318 y 532) | `sorryAx` en los tres |
| `m3` | 1 | 2 (334 y 402) | `sorryAx` en los tres |
| `m4` | 1 | 3 (330, 331 y 399) | `sorryAx` en los tres |
| `m5` | 1 | 1 (318) | `sorryAx` sólo en `xi_inv_le`; `pool_explicit` y `target_flat` quedan limpios |

- Ningún archivo sano tiene `sorry` ni avisos de `sorry`; los únicos avisos son del linter de variables de sección.
- En `Cadena15.lean` sólo se piden axiomas de tres teoremas, pero `parameters_log` y `target_log` usan todos los
  demás (`choose_sparse_log` → `choose_budget_log` → `choose_log` → `parameters_log` → `construct_sample_log` →
  `target_log`; `choose_width_log` → `parameter_window_log` → `uniform_log` → `choose_log`), así que quedan cubiertos.
- Las cinco mutaciones mueren, como dice el informe 14. **Lectura de m5:** que `target_flat` siga limpio con m5 es lo
  esperado y no un defecto: `xi_inv_le` no se usa en la cadena al teorema final, sólo acota `1/ξ`. O sea que la cota
  `xi_inv_le` es un enunciado aparte, ajustado en su constante (m5 la rompe), y nada aguas abajo depende de ella.

## Qué no

- No leí las pruebas línea por línea de `refine_all`/`four_at_once` de `Flat03.lean`: no son del gate 14.
- No cotejé `weight_forced`, que el informe 15 cita: no está en `_gate15/`, es del frente 02.
- No rehice `rehacer.sh`/`final.sh` (camino A del gate 15, unos tres minutos más): sólo leí los scripts y `Part009.diff`.
- Las alturas (`exp₄`, `exp₆`) de los informes 14 y 15 no son objeto de este encargo y no las revisé.

## Primer paso que falla o falta

Ninguno falla. Faltas menores, de redacción y no de Lean: (i) el informe 15 usa la letra `η` para dos cantidades
(`δ/(800A(P+g))` de `choose_width_log` y el campo `z.η = δ²/(320000A(P+g)²)`); (ii) el encargo habla de «lemas
nuevos» del gate 14 y ese gate no escribió ninguno: sólo controles sobre el archivo del frente 03.

## Siguiente paso concreto

1. Si se quiere que el `η` de `tilt_window` quede atado a `z`, agregar a `parameters_log` un cuarto conjunto
   (hoy sólo está en `choose_width_log` y se pierde en `parameter_window_log`, que lo descarta con `_`).
2. Las pruebas de `Flat03.lean` siguen con un solo gate (el 14, del mismo modelo que este cotejo).

## Leído y dado por bueno

- **Leído:** `Cadena15.lean` y `Cuellos15.lean` enteros; `Final15.lean`, `parchar.py`, `rehacer.sh`, `final.sh`,
  `Part009.diff`; informe 15 entero; informe 14 hasta el punto 2; el diff `orig`/`chk` y los de m1 a m5; en
  `Flat03.lean` las definiciones `capL`, `depth`, `xi`, los enunciados de `xi_inv_le`, `const_split`, `four_at_once`,
  `pool_explicit`, `pool_lemma_flat` (impresos por Lean) y `target_flat`; Part003:616–647 y 1001; Part008:945,
  1025 y 1032; Part013:235; Part014:1504–1526.
- **Dado por bueno:** las pruebas internas de Howe y las de `Flat03.lean`; los registros `rehacer.log` y `final.log`.

ESTADO: PROBADO — los nueve puntos pasan: cada archivo recompila con código 0 y los tres axiomas habituales, los enunciados dicen lo que los informes 14 y 15 afirman, ninguno es vacuo y las cinco mutaciones fallan; el gate 14 no tiene lemas propios, sólo controles.
