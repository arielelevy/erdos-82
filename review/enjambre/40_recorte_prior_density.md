# Encargo 40 · Recorte de `prior_density`

24/12/2026. Un agente (Opus 5.6), sin subagentes. **Sin gate.** Fuente: `~/howe82` (existe; sólo lectura). Rutas
relativas a `Conjectures/Erdos/P82/`. Lean propio en `_gate40/`; los tres archivos compilan, rc 0, sin `sorry` y sólo
con `propext`, `Classical.choice` y `Quot.sound`.

## Respuesta corta

1. **El cuello no es la escala del banco: es `2^{d+1}`, y es un artefacto.** Cambiar la escala por otra potencia de
   `log L` no baja la altura.
2. **PROBADO (Lean).** Alcanza con `d ≍ H·log(D/(lδ))` en vez de `d ≍ (H/l)·log(D/δ)`, con `H` la constante absoluta
   de `GGMT 2 H`. Así `2^{d+1}` pasa de exponencial en `1/l` a **polinomial** en `D/(lδ)`, de grado absoluto.
3. **PROBADO (Lean).** Los consumidores se rehacen con el mismo enunciado, y `target_fast` llega al teorema final.
4. **Efecto (lectura, PARCIAL).** Con 02 y 03, `prior_density` baja de `exp₄` a `exp₃`. También bajan a `exp₃`
   `pattern_uniform` y las dos llamadas a `tilt_window`, porque todos dependían de `m`, `1/δ` y `g`.
5. **Extra (Lean).** La misma idea en la profundidad de `Flat03` deja `1/ξ` polinomial en `D/σ`, y
   `target_flat_fast` compila con 02, 03 y 40 juntos. Por lectura, esos cuatro umbrales quedan en `exp₂(C^{O(1)})` y
   el más alto pasa a ser el de la rama `SplitLemma` (el factorial), en `exp₃`.

## 1. La idea

`cap_decay` (Part008:72) itera `cap_contraction` (Part008:14) siempre con el mismo `l`, y por eso cada paso gana sólo
un factor `1 − Θ(l/H)`. Pero el cap **mejora** al convolucionar, y la contracción vale en todos los cocientes `F/V`.

**Lema (`cap_double`, PROBADO en Lean).** Sean `H ≥ 1`, `GGMT m H`, `F` un grupo abeliano finito con `m·x = 0`, `p` una
probabilidad en `F` y `e ≥ 0`. Si `Cap p (1/(1+e))`, entonces `Cap (dyad p 2) (1/(1+θe))` con `θ = 13H/(13H+1)`.

*Prueba.* Se fija `V`, con `R = log|F/V|`, `r` la imagen de `p` en `F/V` y `l = 1/(1+e)`.
- El cap da `sup r ≤ e^{−u}` con `u = lR`.
- `cap_contraction` en `F/V` da `l(R−v) ≤ 13H(v−u)`, con `v = −log energy(r∗r)`.
- Al despejar, `v ≥ R(13H+1)/(13H(1+e)+1) = R/(1+θe)`.
- Por `conv_le_energy`, `sup (dyad r 2) ≤ energy(r∗r) = e^{−v}`. ∎

Al iterar, el exceso `1/l − 1` decae como `θ^k`, con razón absoluta: `l` entra una sola vez, como factor.

**`cap_decay_fast` (PROBADO en Lean).** Para `0 < l ≤ 1`, `Cap p l` y todo `k`:
`log|F| + log energy(dyad p (2k)) ≤ log|F|·(1/l)·exp(−k/(13H+1))`.

## 2. Las tres preguntas

**1. Dónde se elige la escala y quién la usa** (leído en la fuente).
- `K = exp((c+2)L/(log L)⁴)` nace en `Slack.density` (Part014:783) como `e^{1/γ}·2·2^u`: `γ = (log L)⁴/L` y `u` es la
  cantidad de vértices del banco. `c = expandedBound C_b`.
- `u ≤ c·L/(log L)⁴` viene de `AtScale.enlarged` (Part004:1667): `2·width + s·trials·216`, con `s(log L)⁵ ≤ C_b L` y
  `trials ≍ log L`.
- La consumen `RowBound` y `PriorBound` (Part013:360, 374), por `prior_depth` (Part013:248), que es el único sitio
  que llama a `prior_density`. `γ` también aparece en Part003:1216 y Part012:1901, 2059.

**2. ¿Otra escala?**
- **PROBADO (Lean, `escala_iff`).** Para todo `w > 0`, con `K ≤ exp(aL/w)` la conclusión de `prior_density` equivale a
  `w ≥ 8·2^{d+1}·a/δ`.
- Con `w = (log L)^p` y `p` fijo, cambia la raíz y no la altura.
- Con `K ≤ exp(aL/2^{d+2})` o parecidas, `prior_density` se vuelve trivial, pero el banco tiene que cumplir
  `c/(log L)⁴ ≤ a/2^{d+2}`: es la misma condición, corrida de lugar.
- Bajar un nivel por esta vía pediría `w = L^c`, o sea un banco de `L^{1−c}` vértices. **ABIERTO**, y ya no hace falta.

**3. ¿Es necesario `2^{d+1}`?**
- **No con ese tamaño.** `fastDepth_pow` (Lean): si `k = fastDepth H l D δ`, entonces
  `2^{2k+1} ≤ 8·max(1, 16·D·log 2/(lδ))^{(13H+1)·log 4}`.
- **Tampoco baja de lineal en `1/l`** (PROBADO en papel; la cuenta final, en Lean como `orden_minimo`). Ejemplo: `n`
  bits independientes con sesgo `b = 2^{1−l} − 1`.
  - Cada coordenada tiene masa máxima `2^{−l}`, y una clase de codimensión `c` tiene masa `≤ 2^{−lc}`: se fijan `c`
    coordenadas pivote condicionando al resto. Así vale `Cap` con ese `l`.
  - El momento es exactamente `(1+b^g)^n`. Pedirlo `≤ e^{εn}` obliga a `g ≥ log(1/(2ε))/(3l)`, para `0 < l ≤ 1/4` y
    `0 < ε ≤ 1`.

## 3. Lo que compila

| Archivo | Lema | Reemplaza a |
|---|---|---|
| `Prior40.lean` | `cap_double`, `cap_iter`, `cap_decay_fast` | `cap_decay` |
| | `moment_labels_fast`, `fastDepth_spec`, `fastDepth_pow` | `moment_labels`, `choose_depth` |
| | `prior_density_at`, `prior_depth_at` (puntuales, sin `∀ᶠ`) | `prior_density`, `prior_depth` |
| | `row_bound_at`, `eventually_row_bound_fast` (con cota de `g`) | `eventually_row_bound` |
| | `prior_bound_at`, `eventually_prior_bound_fast` | `eventually_prior_bound` |
| | `parameters_fast`, `construct_sample_fast`, `target_fast` | `Post.parameters`, `construct_sample`, final |
| `Todo40.lean` | lo anterior más `choose_fast`, con 02 adentro y `δ`, `α`, `u` a la vista | `ScaleCB.choose` |
| | `cap_energy_fast`, `piece_dichotomy_fast` y dos intermedios | sus versiones de Part008 y Part015 |
| | `Flat03` con `depth = 2⌈(13H+1)·log(4/capL)⌉` y `xi_inv_le` nuevo; `target_flat_fast` | `Flat03.lean` |
| `Cota40.lean` | `escala_iff`, `orden_minimo` | — |

- **Umbral nuevo de `RowBound`, puntual:** vale para todo `L > 0` con `log L ≥ max(1, 8·g·a/(ξ/25))`, donde
  `g = fastOrder H l D (ξ/25)`. `PriorBound` pide lo análogo con `δ`, más `senders L ≥ g+2` y `prior_scalar`.
- **`1/ξ` nuevo:** `1/ξ ≤ 2048·(4(1 + 16384·log 2·D/σ))^{(13H+1)·log 16}`.
- **Aguas abajo no se rompe nada, y no sólo por lectura:** `RowBound`, `PriorBound`, `Parameters`,
  `SampleConstruction` y `PoolLemma` se usan sin tocar, y los dos teoremas finales compilan.
- `Todo40.lean` no incluye el recorte de 01.

## 4. Alturas que resultan — lectura, PARCIAL

Se usa la tabla del informe 16, con `D/σ = C^{O(1)}` y `A ≍ C` tomados de las notas. Altura `k` quiere decir
`exp_k(C^{O(1)})`; altura 0, polinomial en `C`. Los grados dependen de `H`, que es absoluta y no está calculada.

| Cantidad | 02 + 03 | 02 + 03 + `Prior40` | `Todo40` |
|---|---|---|---|
| `1/ξ`, `1/l` | 1 | 1 | **0** |
| `m`, `1/δ`, `g`, `1/α` | 2 | **1** | **0** |
| `e^T`, `1/η`, `1/ρ` | 2 | **1** | **0** |

| Umbral en `n` | 02 + 03 | 02 + 03 + `Prior40` | `Todo40` |
|---|---|---|---|
| `prior_density` ×3: `log L ≥ 8·2^{d+1}·a/δ*` | 4 | **3** | **2** |
| `pattern_uniform`: `log L ≥ 400(u+1)/δ` | 4 | **3** | **2** |
| `tilt_window` ×2: `log L ≥ 6A/η`, `6A/ρ` | 4 | **3** | **2** |
| `eventually_poly`: `L ≥ e(2A+1)^u + 1`, `u ≍ A/ξ` | 3 | 3 | **2** |
| `eventually_slack`, `ratio_lean`, `eventually_room`: `log L ≥ O(A/ξ)` | 3 | 3 | **2** |
| Rama `SplitLemma`, factorial (03 §3, 04 §2) | 3 | 3 | **3** |

- **`eventually_room`** (Part011:2045), que 16 dejó «no decidido», lo leí: pide `log K ≥ max(1000, 100/c, 100/e)` y
  `K ≥ 10⁴(log K)^{(2b+2)·3}`, con `b = 80` y `e = ξ/(4A)`. Es polinomial en `1/ξ`.
- **`Todo40` sin 02** dejaría `tilt_window` en `exp₃`: `T = 2δ/α ≍ A/δ` es polinomial y `e^T` tiene altura 1.
- **El recorte de 01 deja de hacer falta para la altura.** La obstrucción de 39 sigue siendo cierta como desigualdad
  (`(log L)^{25} ≳ A(u+1)/δ`); lo que cambia es el tamaño de `1/δ`.

**Tasa candidata, no teorema.** Si ningún umbral sin leer supera `exp₃(C^{O(1)})`, existe `κ > 0` absoluta con
`F(n) ≥ c·log n·(log₃ n)^κ` para `n` grande. Si además vale el tamaño `exp₃(Θ(C³ log⁴ C))` de 04, sería
`c·log n·(log₃ n)^{1/3}/(log₄ n)^{4/3}`. El gate 34 dejó ese tamaño **sin decidir**.

El factorial pasa a ser el cuello, al revés de lo que decía 04 («no gastar esfuerzo en el factorial mientras `1/ξ`
siga siendo exponencial»). Si el borrado exacto de 04 §5 cerrara, la lectura sería `exp₂(C^{O(1)})`; 34 tampoco lo decidió.

## Qué queda probado

- En Lean, todo lo de §3: el recorte de `prior_density`, sus consumidores y los dos teoremas finales.
- En Lean, que cambiar la escala equivale a mover el mismo umbral (`escala_iff`).
- En papel, que el orden del momento no puede bajar de `Ω((1/l)·log(1/ε))` con la sola hipótesis `Cap`.

## Qué no

- **PARCIAL:** la tabla de alturas y las tasas. Las filas de 16, 03 y 04 que no menciono como leídas las tomo de ahí,
  igual que `D/σ = C^{O(1)}`. Tampoco releí todos los `∀ᶠ` del proyecto.
- No hay `N(C)` explícito en Lean: `PoolLemma` y `SampleConstruction` siguen siendo enunciados con `∀ᶠ`.
- No calculé `H`, `κ` ni `c`. No hice cómputo numérico: sólo Lean.
- Busqué `cap_decay` y «logística» en `review/` y `documentos/` y no encontré este recorte ya hecho. No busqué en la
  literatura: **no afirmo novedad**.

## Primer paso que falla o falta

En el recorte no falla ninguno. Para la tasa, lo primero que falta es fijar el umbral de la rama `SplitLemma`: el
insumo `log d_q ≍ q³ log C` que 34 no pudo citar a una línea.

## Siguiente paso concreto

1. Gate de otra sesión sobre `Todo40.lean`: que los enunciados reemplazados sean los de Howe, y la tabla de §4.
2. Avisar a 38: con `Todo40` no necesita parametrizar el 80 de `Scale.tol` para bajar la altura.
3. Atacar la rama `SplitLemma`: cerrar 04 §1 (tamaño) y 04 §5 (borrado exacto).
4. Reproducir: `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate40/Todo40.lean`.

ESTADO: PROBADO — el recorte compila y llega al teorema final: `2^{d+1}` pasa a polinomial en `D/(lδ)`; que el umbral en `n` baje a `exp₃` es lectura (PARCIAL), con la rama `SplitLemma` como cuello nuevo.
