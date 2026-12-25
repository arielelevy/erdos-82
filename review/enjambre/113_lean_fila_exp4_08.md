# Encargo 113 · Lean: la fila `exp₄` número 8 de las tablas de umbrales

Autor: Claude Fable 5.2, un agente, sin gate. Hecho en dos sesiones (la primera se cortó por límite de uso). `~/howe82` existe y se usó sólo para leer.

## Cuál es la fila 8

Regla usada: cuenta una fila si la celda de altura de alguno de los dos lectores dice `exp₄` como valor decidido.
Ordenadas por archivo Lean y línea, sin repetir (tablas 20 a 33):

| # | Lean | Lema | Tablas |
|---|---|---|---|
| 1 | Part003:995 | `Scale.log_power_large` (en la peor llamada) | 21:86 (20:108 la da paramétrica) |
| 2 | Part008:946 | `sender_log_small` | 22:63, 23:55 |
| 3 | Part008:1033 | `tilt_window` | 22:64, 23:56 |
| 4 | Part008:1340 | `pattern_uniform` | 22:77, 23:69 |
| 5 | Part008:1356 | `restoration_uniform` | 22:78, 23:70 |
| 6 | Part009:653 | `total_uniform` | 22:91, 23:83 |
| 7 | Part009:1834 | `Arc.parameter_window` | 22:98, 23:90 |
| **8** | **Part009:1890** | **`ScaleCB.uniform`** | 22:99, 23:91 |
| 9… | Part009:1904 `choose`; Part013:22, 236, 249, 266, 274, 399, 414; Part014:1526 | | |

Dejé fuera, y cambia el conteo si se las incluye:
- Part001:1371 `SampleConstruction`: los dos lectores la dan **SIN DECIDIR** («al menos `exp₄`»). Con ella adelante, la
  octava sería `parameter_window`.
- Part004:1718 `enlarged_sublinear`: paramétrica y sin llamadores (20:126, 21:104).
- Las filas «Howe `≤ exp₄`, fuera del camino con 03» de la tabla 27 (014:1200, 1865, 1931, 1933; 015:1540): son cotas
  superiores, no alturas decididas.

## Qué queda probado

Archivo: `review/enjambre/_gate113/Fila.lean` (importa `Conjectures.Erdos.P82.Part036`; sin `sorry` ni `axiom`).
Compilado con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate113/Fila.lean`:
código de salida 0, sin errores ni avisos; salida en `_gate113/Fila.log`. Los ocho `#print axioms` dan
`[propext, Classical.choice, Quot.sound]`.

**Leído en la fuente** (`Part009.lean:1790–1898`, `Part008.lean:1025–1045` y `1136–1192`):
- `uniform` es `∃ W η₀, 0 < η₀ ∧ ∀ᶠ L, Ready A δ α B W η₀ L g v N`. Su filtro es la intersección de cinco:
  `sender_range g`, `demand_range hA`, `counts hA`, el de `Arc.parameter_window` y `total_uniform`.
- `parameter_window` toma `(T, σ, η)` de `choose_width` y filtra con `gap_window hA hδ hσ v` y `tilt_window hA hη`.
  Los testigos de `choose_width` son `T = 2δ/α`, `y = δ/(200(e^T + g))`, `σ = y²/(8A)`, `η = y/(4A)`.

**PROBADO en Lean** (para todo `A ≥ 1`, `δ > 0`, `α > 0`, `g ≥ 1`, `v, N ∈ ℕ`, `B` real; `hB` sólo en los dos que lo dicen):
1. `width_explicit`: `choose_width` con esos testigos a la vista (`Tw`, `σw`, `ηw`).
2. `tilt_real`: la conclusión de `tilt_window A η` vale en todo `L ≥ exp((6A/η)^{1/56})` (misma cuenta que el frente 49).
3. `uniform_real`: si `L ≥ L0 := exp((6A/ηw)^{1/56})` y vale `Resto A δ B σw L g v N`, entonces
   `Ready A δ α B Tw σw L g v N`. Los testigos `W = Tw`, `η₀ = σw` son los de Howe, ahora explícitos.
4. `uniform_explicit`: lo mismo en `n` natural con `L = log n`, para todo `n ≥ N0 := ⌈exp(L0)⌉`.
5. `resto_eventually` (usa `B ≥ 0`): `∀ᶠ L, Resto …`, sacado de `sender_range`, `demand_range`, `counts`,
   `gap_window` y `total_uniform`. `Resto` es entonces exactamente lo que dan los filtros que no son `tilt_window`.
6. `uniform_again` (usa `B ≥ 0`): `∃ L₁, ∀ L ≥ max(L0, L₁), Ready …`; recupera el enunciado de Howe.
7. `six_over_eta`: `6A/ηw = 4800·A²·(e^{2δ/α} + g)/δ`.
8. `N0_le_exp4`: si `6A/ηw ≤ exp₂ X`, entonces `N0 ≤ ⌈exp₄ X⌉`.

## Qué no

- **El `N₀` no es explícito para toda la fila.** Lo es para el filtro de `tilt_window`; los otros cinco entran como
  la hipótesis `Resto`, y su umbral `L₁` sale de `eventually_atTop` (existe, sin fórmula). Por eso el estado es PARCIAL.
- Dentro de `Resto`, `total_uniform` arrastra el otro cuello `exp₄` de la fila (`pattern_uniform`, vía
  `restoration_uniform`). Según el frente 51, que no recompilé, ese filtro es
  `log L ≥ max(120, (400·v/δ)^{1/23})`. `integrated_uniform` (Part008:2044), `tail_uniform`, `norm_power`,
  `gap_window`, `counts` y los demás no los leí por dentro: sus alturas (`≤ exp₃` en las tablas 22 y 23) las doy por buenas.
- **La cuenta del umbral (punto 1 del encargo): `exp₄` condicionado.** Lo que rehice: el filtro de `tilt` pide
  `log L ≥ (6A/η)^{1/56}` con `6A/η = 4800A²(e^{2δ/α}+g)/δ`. La raíz 56 no baja la altura, así que la altura en `n`
  es la de ese cociente más 2. Que el cociente tenga altura 2 depende de las alturas de `g` (Part014:1542), `1/δ`
  y `δ/α` (`choose_delta`, `choose_budget`), que **no rederivé**: las tomo de las tablas 22, 23 y del informe 16.
  Con eso es `exp₄`, no menos. ABIERTO acá: la altura de `e^{2δ/α}`; si `δ/α` tuviera altura ≥ 2, el término
  `e^{2δ/α}` subiría la fila a `exp₅`. Las tablas no lo señalan y no lo verifiqué.
- No probé una recíproca para `uniform` (que `Ready` obligue a ese umbral). El frente 49 dice tenerla para
  `tilt_window` solo (`tilt_window_forces`), con `η` dado; no dice nada de si `Ready` necesita ese `η`.

## ¿Se puede bajar a `exp₃` cambiando una constante o una definición? (punto 3)

- **No con una constante de esta fila** (PARCIAL, argumento de alturas, sin Lean): los exponentes 24, 80, 56 y las
  constantes 200, 8, 4 de `choose_width` sólo cambian la raíz o un factor de `6A/η`, y eso no cambia la altura.
- **Sí bajaría cambiando las alturas de lo que entra**: `N0_le_exp4` es monótono en `6A/ηw`, y el mismo cálculo con
  `6A/ηw ≤ exp X` da `N0 ≤ ⌈exp₃ X⌉` (no lo compilé; es la misma prueba con una exponencial menos). O sea: haría
  falta que `g`, `1/δ` y `e^{2δ/α}` fueran de altura ≤ 1, y además lo mismo para `v/δ` en el filtro de
  `pattern_uniform`. `g` viene de `eventually_row_bound` (Part013:399, vía `choose_depth`): el cambio está ahí
  arriba, no en `uniform`. Los frentes 62 y 64 tratan eso; no los cotejé.

## Primer paso que falla o falta

Un umbral explícito para `Resto`, es decir para `total_uniform` (sobre todo `integrated_uniform`, Part008:2044, que
no leí) y `gap_window` (`log_power`, `cutoff_large`). Sin eso el enunciado tiene `N₀` explícito sólo en un filtro.

## Siguiente paso concreto

1. Probar `∀ L ≥ L₁(A, δ, σw, g, v, N), Resto …` con `L₁` en fórmula, empezando por pegar el `pattern_uniform`
   explícito de `_gate51/Umbral.lean` y siguiendo por `integrated_uniform`.
2. Rederivar en Part014:1526–1547 las alturas de `g`, `δ`, `α` y `u` que recibe `uniform`, y decidir la de `e^{2δ/α}`.

Sin cómputo numérico: no hay script. El código Lean está en `_gate113/Fila.lean`.

ESTADO: PARCIAL — `ScaleCB.uniform` (fila 8) compila con testigos explícitos y `N₀ = ⌈exp(exp((6A/η)^{1/56}))⌉` para el filtro de `tilt_window`, con los tres axiomas habituales, pero los otros filtros quedan como hipótesis `Resto` sin umbral explícito, y la altura `exp₄` depende de alturas de `g`, `δ`, `α` tomadas de las tablas.
