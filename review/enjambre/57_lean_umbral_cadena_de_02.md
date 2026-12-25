# Encargo 57 · Lean: el umbral de la cadena de `choose_sparse`

24/12/2026. Un agente (`claude-opus-5-6`), sin subagentes. **Sin gate.** Archivo: `_gate57/Umbral02.lean`; registro:
`_gate57/Umbral02.log`. Rutas `PartNNN:línea` relativas a `~/howe82/Conjectures/Erdos/P82/`, que no se tocó. Lean 4.36.0.

**Respuesta corta.** El primer `∀ᶠ` que depende del testigo logarítmico es el de `choose_budget` (Part009:1189), por
`L ≥ 2/α`. Está probado con `N₀` explícito. También lo están los dos siguientes, `gap_window` y `tilt_window`, así que
toda la cadena hasta `parameter_window` (Part009:1832) tiene un solo `N₀` explícito. De los que reciben el testigo quedan
sin umbral en Lean los dos que lo hacen a través de `ρ`: `eventually_sampling` y `envelope`.

## Qué queda probado

Compila sin `sorry`, con `propext`, `Classical.choice` y `Quot.sound`. Definiciones, todas con valor explícito:

- `P = (1+4000A/δ)^40000`, `α = δ/(20000·log(1+4000A/δ))`, `u = ⌈(12A+2ξ)/ξ⌉`, `σ = δ²/(320000·A·(P+g)²)`;
- `c_p = (2p)^p`, `R(L) = 64(log L)^27` (`innerRadius`).

### 1. `budget_N`: el primer `∀ᶠ` — PROBADO (Lean)
Para todo `A, ξ, δ > 0` reales y `m ∈ ℕ` con `δ ≤ ξ/100` y `mδ ≤ ξ/100`, y para **todo** `n ≥ N₀ = ⌈exp(L_B)⌉`, vale
`Budget A ξ δ (log n) m u ⌊α·log n⌋`, con

`L_B = max{ 1, (40000/δ)·log(1+4000A/δ), 20000(2A+1)/ξ², e(2A+1)^u + 1 }`.

`N₀` depende sólo de `A, ξ, δ`, no de `m`. Sólo el segundo término, que es `2/α`, viene del testigo.

**`budget_forced` — PROBADO (Lean).** Ese término es necesario con este `α`: para `A, δ > 0` y cualquier `ξ, L, m, u`, si vale
`Budget A ξ δ L m u ⌊αL⌋`, entonces `L ≥ (40000/δ)·log(1+4000A/δ)`. No dice nada sobre otros `α` ni sobre `F(n)`.

### 2. `cadena_N`: hasta `parameter_window` — PROBADO (Lean)
Con las mismas hipótesis, `A ≥ 1`, `g ≥ 1` y `v ∈ ℕ`: para todo `n ≥ ⌈exp(max(L_B, L_G, L_T))⌉` valen a la vez `Budget` y la
conclusión de `parameter_window` con ese `α`, `exp T = P` y ese `σ`.

| Lema propio | Reemplaza a | Umbral en `L` |
|---|---|---|
| `gap_L` | `gap_window`, Part009:1775 | `L_G = max{ e, (130c₂₇/δ)², (64c₂₇/σ)², (20·2602·c₃₅₂)², (20(20v+2)c₃₂₆)² }` |
| `tilt_L` | `tilt_window` con `η = δ/(800A(P+g))`, Part008:1032 | `L_T = exp( (4800A²(P+g)/δ)^(1/56) )` |

- `L_B` y `L_G` son polinomiales en `1/δ` y `g`, con `A`, `ξ` y `v` fijos. `L_T` es la exponencial de una potencia: es el
  único que agrega un nivel. En `n`, `L_T` pide `n ≥ exp(exp((4800A²(P+g)/δ)^(1/56)))`.
- La raíz 56 mejora la condición del código, que usa `log L ≥ max(6A/η, 1)`. No cambia la altura.
- `J` se toma en `Type`, que es como lo usa el campo `params` de `Ready`; el original dice `Type*`.

### 3. `ready_resto`: qué falta para `Ready` — PROBADO (Lean)
Para `A ≥ 1`, `δ > 0`, `B ≥ 0`, `g ≥ 1`, `v, N ∈ ℕ`: `∀ᶠ L`, si `L ≥ max(L_G, L_T)`, vale `Ready A δ α B T σ L g v N`. El `∀ᶠ`
que queda sale sólo de `sender_range`, `demand_range`, `counts` y `total_uniform`, y ninguno recibe `α`, `T` ni `σ`.

### 4. Lista del resto

Leída en la fuente. La altura es **lectura, no Lean**. Toma del informe 15 `1/δ`, `g`, `P` de altura 4 con el recorte 02
solo, y del informe 16 altura 2 con 02 y 03. La columna da `k` en `n ≥ exp_k`.

**a. Dependen del testigo**

| `∀ᶠ` | Entra por | Condición | 02 | 02+03 | Umbral en Lean |
|---|---|---|---|---|---|
| `choose_budget`, Part009:1189 | `α` | `L ≥ 2/α` | 5 | 3 | **sí** |
| `gap_window`, Part009:1775 | `σ` | `σL ≥ 64(log L)^27` | 5 | 3 | **sí** |
| `tilt_window` con `η`, Part008:1032; llamada Part009:1832 | `η` | `(log L)^56 ≥ 6A/η` | 6 | 4 | **sí** |
| `parameter_window`, Part009:1832 | los dos anteriores | máximo de ellos | 6 | 4 | **sí** |
| `uniform` y `choose`, Part009:1888 y 1900 | `parameter_window` | ese y los cuatro de §3 | 6 | 4 | sólo la parte del testigo |
| `rounds` con `β`, Part012:942 | `β = α_f σ/(1024Md)`, `d = 1024M/σ` | `βL ≥ 1` | 5 | 3 | no |
| `budget` con `σ_f`, Part012:960 | `σ_f` de `far_constants` | `σ_f L ≥ max(4, 2 log M)`, `(2/σ_f)(log L)^27 ≤ L` | 5 | 3 | no |
| `far_global_cost`, `eventual_suite`, `eventually_sampling`, Part012:1068, 1122, 1155 | los dos anteriores | máximo de ellos | 5 | 3 | no |
| `tilt_window` con `ρ = σ_f/M`, en `envelope`, Part013:21 | `ρ` | `(log L)^56 ≥ 6A/ρ` | 6 | 4 | no |
| `Post.parameters`, Part014:1524 | junta todo | máximo | 6 | 4 | no |
| `construct_sample`, Part017:544 (llamada en 550) | `Post.parameters` | máximo con b | ≥ 6 | ≥ 4 | no |

Acá `M = 2A + D' + ξ'`, con `D' = spaceRate D` y `ξ' = ξ/8`; `α_f = ξ'/16`.

**b. No dependen del testigo, pero están en la misma cadena**

| `∀ᶠ` | Condición | 02 | 02+03 |
|---|---|---|---|
| `prior_density`, Part013:235, por `eventually_row_bound` (397) y `eventually_prior_bound` (412) | `(log L)^4 ≥ 8·2^(d+1)·a/δ` | 6 | 4 |
| `pattern_uniform`, Part008:1339, por `total_uniform` (Part009:651) | `log L ≥ 400(u+1)/δ` (informes 15 y 16) | 6 | 4 |
| `sender_range`, Part008:1187 | `senders L ≥ 12+2g` | 5 | 3 |
| `demand_range`, `counts`, Part008:1176 y 1164 | sólo reciben `A` | no los calculé | no los calculé |
| `eventually_window`, `eventually_select`, `eventually_tests`, Part012:228, 189, 279 | reciben `A`, `ξ` | no los calculé | no los calculé |
| `bank_preparation`, Part014:1461; `eventually_matrix`, en Part017:544 | reciben `ρ`, `σ`, `D`, `ξ`, `A` externos | no los calculé | no los calculé |

Después de `construct_sample`, `conditional_limit` (Part001:1407) recibe `SampleConstruction`, que no menciona `α`.

## Qué no
- No hay `N₀` explícito para `Post.parameters` ni para `target`, y no hay tasa. `cadena_N` **no** es una tasa de `F(n)`.
- Las alturas `exp₆` y `exp₄` siguen siendo lectura: el Lean deja los umbrales en función de `A, ξ, δ, g, v`, y no prueba
  cuánto valen `δ` y `g` en función de la constante `C` de `F ≤ C log n`.
- No probé que `L_G` ni `L_T` sean necesarios. Sólo es necesario el término `2/α` de `L_B`.
- `tilt_window` con `ρ` no sale de aplicar `tilt_L`, que tiene `η` fijo.

## Primer paso que falla o falta
No falla ninguno de los pedidos. El primero que falta para seguir es `far_global_cost` (Part012:1068): entrega `ρ` como
existencial, y sin su valor no se puede escribir el umbral de `envelope`.

## Siguiente paso concreto
1. Repetir `far_constants` y `far_global_cost` con `ρ = σ_f/M` explícito. Bastan `logpow` y `dominates`, ya probados acá,
   más un umbral para `senders_upper`, que es absoluto. Generalizar `tilt_L` a `η` cualquiera cubre `envelope`.
2. Con eso, los `∀ᶠ` de `Post.parameters` que quedarían son los de la tabla b, donde están los otros dos cuellos.

## Controles
- **Compilación:** `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh "$PWD/review/enjambre/_gate57/Umbral02.lean"`;
  código 0. El último bloque del archivo imprime los axiomas de los cuatro teoremas principales.
- **Mutaciones:** cambiar 40000 por 39999 en `L_B`, o 4800 por 4799 en `L_T`, rompe la compilación en `budget_L` y en `tilt_L`.
  Eso muestra que la prueba usa esas constantes. Sólo para la primera está probado además que son necesarias.
- El script no se pega acá porque el archivo tiene más de 300 líneas; queda en la carpeta.

## Leído y dado por bueno
- **Leído en el Lean:** Part008:1028–1046, 1185–1192, 881–915; Part009:1112–1203, 1748–1909; Part012:905–985, 1064–1166;
  Part013:18–42, 232–262; Part014:1461–1550; Part017:544–563.
- **De otros informes, sin releer:** las alturas de `δ`, `g`, `P` (15 y 16), y la condición de `pattern_uniform`.
- **Tomado de `_gate15/Cadena15.lean`:** la prueba del testigo y los cuerpos de `tilt_umbral` y `choose_width_log`, adaptados.
  Son propios los umbrales de `choose_budget`, `gap_window` y `parameter_window`, `budget_forced` y `ready_resto`.

ESTADO: PROBADO — `choose_budget`, primer `∀ᶠ` que depende del testigo, compila con `N₀` explícito, igual que la cadena hasta `parameter_window`; los umbrales que pasan por `ρ` quedan listados y sin formalizar, y las alturas son lectura.
