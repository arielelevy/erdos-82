# 169 · Gate del informe 40 (recorte de `prior_density`)

24/12/2026. Gate de **un agente** (Fable 5.2; el autor de 40 es Opus 5.6), sin subagentes. La sesión se cortó una vez
por límite de uso y se retomó; nada se rehízo. `~/howe82` existe y se usó sólo para leer y como biblioteca compilada.
El informe 40 y `review/enjambre/_gate40/` (`Cota40.lean`, `Prior40.lean`, `Todo40.lean`) están en la carpeta.

**Alcance.** Este gate decide la parte en Lean del informe 40 (§1, §2 punto 2, §3) y rehace en papel las cuentas de §1 y
§2.3. **No decide** la tabla de alturas ni la tasa de §4, que el propio 40 etiqueta PARCIAL.

## Resultado por punto

| # | Punto | Veredicto |
|---|---|---|
| 1 | Los tres archivos compilan, rc 0, sin `sorry` | **pasa** |
| 2 | Axiomas: sólo `propext`, `Classical.choice`, `Quot.sound` | **pasa** |
| 3 | Los enunciados dicen lo que el informe afirma | **pasa**, con dos precisiones (§3) |
| 4 | Mutaciones que deben romper | **pasa**: 7 de 7 rompen |
| 5 | Cuentas de §1 (`cap_double`, `cap_decay_fast`, `fastDepth_pow`) rehechas a mano | **pasa** |
| 6 | Cota inferior de §2.3 (ejemplo de bits sesgados) | **pasa**: cuenta final en Lean; cap del producto y momento `(1+b^g)^n`, rehechos en papel (§4) |
| 7 | Hipótesis de más | **pasa**: ninguna que cambie el alcance; una holgura inocua (§5) |
| 8 | Tabla de alturas y tasa candidata (§4 de 40) | **no se decidió** (fuera de lo verificable acá; 40 ya la da como PARCIAL) |

## 1. Recompilación (leído en la salida del compilador)

Copié los tres `.lean` a `/tmp/g169` y corrí `lean_suelto.sh` sobre cada copia (Lean del `lean-toolchain` de
`~/howe82`, contra sus `.olean`). No toqué `~/howe82` ni `_gate40/`.

- `Cota40.lean`: rc 0, 3,0 s. `escala_iff`, `orden_minimo`: los tres axiomas habituales.
- `Prior40.lean`: rc 0, 3,3 s. `cap_decay_fast`, `fastDepth_pow`, `row_bound_at`, `prior_bound_at`, `target_fast`:
  los tres axiomas habituales.
- `Todo40.lean`: rc 0, 8,8 s; sólo avisos de linter. `pool_explicit`, `xi_inv_le`, `target_flat_fast`, `choose_fast`,
  `cap_energy_fast` y los cuatro de arriba: los tres axiomas habituales.
- `grep` de `sorry`, `axiom`, `admit`, `native_decide`, `unsafe`, `implemented_by` en los tres: cero apariciones.
- Las únicas definiciones nuevas son `fastCost`, `fastDepth`, `fastOrder` (Prior40) y `Deep`, `capL`, `depth`, `xi`,
  `cost`, `PairLE` (Todo40, parte de `Flat03`). **No se redefine** `Erdos82.F`, `RowBound`, `PriorBound`,
  `Parameters`, `SampleConstruction` ni `PoolLemma`: son los de Howe, importados de `Part036`.

## 2. Enunciados contra la fuente (leído en `~/howe82/Conjectures/Erdos/P82/`)

- **Teorema final.** `target_fast` y `target_flat_fast` enuncian, carácter por carácter,
  `Tendsto (fun n : ℕ => (Erdos82.F n : ℝ) / Real.log n) atTop atTop`, igual que `Bounty.target` (Part036:261).
  Los dos pasan por `conditional_limit` (Part001:1407), como `limit_of_trials` de Howe (Part017:562).
  `target_fast` usa el `PoolLemma` de Howe y el `SampleConstruction` nuevo; `target_flat_fast` usa los dos nuevos.
- **`cap_decay_fast`** (Prior40:69) contra `cap_decay` (Part008:72): mismas hipótesis (`GGMT m C`, `1 ≤ C`,
  exponente `m`, `Prob p`, `Cap p l`, `0 < l ≤ 1`). Conclusión nueva
  `log|F| + log energy(dyad p (2k)) ≤ log|F|·(1/l)·exp(−k/(13C+1))`, contra
  `… ≤ 2·log|F|·exp(−l·j/(100C))` de Howe. Coincide con lo que dice 40 §1.
- **`eventually_row_bound_fast`** (Prior40:323) contra `eventually_row_bound` (Part013:397): mismas hipótesis y misma
  conclusión, más la cota `g ≤ 8·max(1, 16·D·log 2/(l·ξ/25))^{(13C+1)·log 4}`. Coincide con 40 §3.
- **`eventually_prior_bound_fast`** (Prior40:369) contra `eventually_prior_bound` (Part013:412): enunciado idéntico.
- **`parameters_fast`** contra `Post.parameters` (Part014:1524): enunciado idéntico; el cuerpo es el de Howe con las
  dos llamadas cambiadas (y, en `Todo40`, `ScaleCB.choose_fast` en vez de `ScaleCB.choose`).
- **Umbrales puntuales.** `row_bound_at` pide `0 < L`, `1 ≤ log L` y `8·g·a/(ξ/25) ≤ log L` con
  `g = fastOrder C l D (ξ/25) = 2^{2·fastDepth+1}`: es el «`log L ≥ max(1, 8ga/(ξ/25))`» de 40 §3. `prior_bound_at`
  pide lo análogo con `δ`, más `fastOrder + 2 ≤ senders L` y la conclusión de `prior_scalar` (Part013:229) como
  hipótesis: también como dice 40.
- **`xi_inv_le`** (Todo40:984): `(xi H σ D)⁻¹ ≤ 2048·(4(1 + 16384·log 2·D/σ))^{(13H+1)·log 16}` para `1 ≤ H`,
  `0 < σ`, `0 < D`. Coincide con 40 §3.
- **`escala_iff`** (Cota40): para `δ, L, w > 0` y `a` real cualquiera,
  `(∀ K > 0, K ≤ exp(aL/w) → 2^N·log K ≤ δL/8) ⟺ 8·2^N·a/δ ≤ w`. Coincide con 40 §2.2 (con `N = d+1`).
- **`choose_fast`** (Todo40): devuelve `δ = ξ/100/(m+1)`, `exp(2δ/α) = (1 + 4000A/δ)^{40000}` y
  `u ≤ (12A + 2ξ)/ξ + 1` a la vista, como dice 40.

**Dos precisiones** (no cambian el veredicto):

1. En `parameters_fast` las cotas de `m` y de `g` se descartan (`obtain ⟨m,_,_,_,hm⟩`). El teorema final no
   enuncia ningún tamaño: que `m`, `1/δ`, `g` sean polinomiales **compuestos** (`δ` depende de `m`, y `g` de `δ`) es
   una lectura de las cotas de `eventually_row_bound_fast` y `choose_fast`, correcta lema por lema, pero no un
   enunciado único en Lean. 40 lo dice («No hay `N(C)` explícito en Lean»).
2. «Polinomial, de grado absoluto» quiere decir grado `(13H+1)·log 4` con `H` la constante de `Marton.exists_ggmt`,
   existencial y sin calcular. 40 también lo dice.

## 3. Mutaciones (todas tenían que romper; todas rompen, rc 1)

Cada una cambia **una** línea de una copia y recompila con el mismo script.

| # | Archivo, línea | Cambio | Primer error |
|---|---|---|---|
| m1 | Prior40:14 | `cap_double`: razón `13C/(13C+1)` → `12C/(13C+1)` | 45: `rewrite` no encuentra el patrón |
| m2 | Prior40:145 | `fastDepth`: `16·D·log 2` → `8·D·log 2` | 147 y 173 (`fastDepth_spec` no cierra) |
| m3 | Prior40:184 | `prior_density_at`: hipótesis `8·2^N·a/δ` → `4·2^N·a/δ` | 191: `linarith failed` |
| m4 | Prior40:149 | `fastDepth_pow`: exponente `log 4` → `log 3` | 163: `linarith failed` |
| m5 | Todo40:529 | `Deep`: `4/l ≤ …` → `2/l ≤ …` | 538: `linarith failed` (`cap_energy_fast`) |
| m6 | Todo40:985 | `xi_inv_le`: `2048` → `16` | 1020: `linarith failed` |
| m7 | Prior40:72 | `cap_decay_fast`: `exp(−k/(13C+1))` → `exp(−k/(12C+1))` | 110: `linarith failed` |

Lectura: las constantes del enunciado están usadas de verdad por las pruebas; no hay un enunciado vacío ni un
`simp` que cierre cualquier cosa. m2 muestra además que el `16` de `fastDepth` es justo el que pide `δ/8`.

## 4. Cuentas rehechas a mano (doy por bueno el Lean; esto es control independiente)

- **`cap_double`.** Con `l = 1/(1+e)`, `u = lR` y `l(R−v) ≤ 13H(v−u)`: `v(13H + l) ≥ lR(13H+1)`, o sea
  `v ≥ R(13H+1)/(13H(1+e)+1)`. Y `1 + θe = (13H+1+13He)/(13H+1)` con `θ = 13H/(13H+1)`. Coinciden. ✔
- **`cap_decay_fast`.** `θ = 1 − 1/(13H+1) ≤ exp(−1/(13H+1))`; `e = 1/l − 1 ≤ 1/l`; `1 − 1/(1+x) ≤ x`. ✔
- **`fastDepth_pow`.** `k ≤ (13C+1)·log x + 1` ⟹ `4^k ≤ 4·x^{(13C+1)log 4}` ⟹ `2^{2k+1} ≤ 8·x^{…}`. ✔
- **`fastDepth_spec`.** `exp(−k/(13C+1)) ≤ lδ/(16·D·log 2)` ⟹ `2D·log 2·(1/l)·exp(…) ≤ δ/8`. ✔
- **Cota inferior, §2.3.** `2^{1−l} − 1 = 2e^{−l·log 2} − 1 ≥ 1 − 2l·log 2`: el sesgo del ejemplo cumple la
  hipótesis `hb` de `orden_minimo`. ✔ El cap del producto: `Cap` (Part005:598) pide que toda clase de `V` tenga masa
  `≤ exp(l(log|V| − log|F|)) = 2^{−l·c}` con `c` la codimensión; fijando `c` coordenadas pivote y condicionando al
  resto, la clase tiene masa `≤ (2^{−l})^c`. ✔ (papel).
- **El momento del ejemplo** (papel, cotejado con el enunciado de `moment_labels_fast`, Prior40:118, que acota
  `∑_z |∑_x b(x)·s_z(f(x))|^g` con `s` bicarácter que separa y `|G| = |F|`, o sea los caracteres de `F`). En
  `F = F₂^n` con `b = a` la medida producto (`K = 1`), `∑_x a(x)·χ_z(x) = b^{|z|}` y la suma sobre `z` da
  `∑_z b^{g|z|} = (1 + b^g)^n`. ✔ Es una cuenta en papel de este gate, no Lean: la necesidad
  `g ≥ log(1/(2ε))/(3l)` queda PROBADA en papel + `orden_minimo`, para esa cantidad y la sola hipótesis `Cap`.

## 5. Hipótesis de más

- `prior_density_at` pide `8·2^N·a/δ ≤ log L`; Howe usa `(log L)^4 ≥ 8·2^{d+1}·a/δ` (Part013:235, vía
  `log_power_large 4`). La versión de 40 es más exigente por una raíz cuarta: **no cambia la altura** y sólo importa
  si alguien usa el umbral puntual para constantes. El propio 40 §2.2 nota que «cambia la raíz y no la altura».
- `1 ≤ log L` y `0 < L` en las versiones puntuales: necesarias para `log L ≤ (log L)^4`.
- `l ≤ 1` en `cap_decay_fast`: ya está en `cap_decay` de Howe.
- No encontré hipótesis nuevas en `eventually_row_bound_fast`, `eventually_prior_bound_fast`, `parameters_fast`
  ni `construct_sample_fast` respecto de los originales.

## Qué queda probado

- **PROBADO (Lean, recompilado por este gate, 7 mutaciones):** los enunciados de §2, en particular
  `cap_decay_fast`, `fastDepth_pow`, `row_bound_at`, `prior_bound_at`, `xi_inv_le`, `escala_iff`, `orden_minimo`,
  y que `target_fast` y `target_flat_fast` son el teorema final de Howe con los mismos tres axiomas.
- **PROBADO (lectura de la fuente):** que `RowBound`, `PriorBound`, `Parameters`, `SampleConstruction` y `PoolLemma`
  no están redefinidos, y que los reemplazos tienen el enunciado del original (más cotas).

## Qué no

- **ABIERTO para este gate:** la tabla de alturas y la tasa candidata de 40 §4. Dependen de la tabla del informe 16,
  de `D/σ = C^{O(1)}`, de los umbrales `∀ᶠ` no releídos y del tamaño de la rama `SplitLemma` (que el gate 34 dejó
  sin decidir). Siguen como **lectura candidata, no teorema**.
- No verifiqué la parte de `Todo40.lean` copiada de `Flat03` y `Sparse02` más allá de que compila y de `xi_inv_le`,
  `choose_fast`, `cap_energy_fast`: esos recortes tienen sus propios gates (14 y 15).
- No calculé `H`. No hice cómputo numérico: sólo Lean.

## Primer paso que falla o falta

En el recorte (lo que 40 marca PROBADO) no falla ninguno. Lo primero que falta para subir §4 de etiqueta es un
enunciado en Lean que **exponga** las cotas de `m`, `δ`, `g` a través de `parameters_fast` (hoy se descartan) y, aparte,
el umbral de la rama `SplitLemma`.

## Siguiente paso concreto

1. Variante de `Parameters` con campos de tamaño (`m`, `g`, `1/δ` acotados por las expresiones explícitas), para que
   la fila «`m`, `1/δ`, `g`: altura 0» deje de ser lectura.
2. Gate propio de la tabla de 40 §4, fila por fila, contra el informe 16.

ESTADO: PARCIAL — todo lo que 40 da como PROBADO en Lean pasa (recompilado, tres axiomas, enunciados cotejados con Howe, 7/7 mutaciones rompen); lo único que no se decidió es la tabla de alturas y la tasa de §4, que 40 ya etiqueta PARCIAL.
