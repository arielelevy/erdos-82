# Encargo 19 · Gate adversario de `01_tasa_tilt_window.md`

> **Etiqueta aceptada: ver `review/enjambre/LEEME.md`; lo no revisado por otro agente es PARCIAL.** Vale también para los lemas propios de este gate.

24/12/2026. Gate de **un agente** (Claude Opus 5.6; el autor de 01 es Claude Fable 5.2), solo, sin subagentes. No es
un gate multiagente. Rutas relativas a `Conjectures/Erdos/P82/` en `~/howe82` (sólo lectura, no recompilado).
Lean propio en `review/enjambre/_gate19/`, compilado con `lean_suelto.sh` contra los módulos ya compilados.
`L = log n`, `x = log log n`, `E_k = exp_k(O(j₁))`, `j₁ ≍ C⁵log⁶C`; `b = b(C) = E₄`, `B = b+3`, `M = 10b+300`.

## Veredicto por punto

| Punto | Veredicto |
|---|---|
| 1. `Trials` uniforme en `(b, M)` | **PASA**, probado en Lean (`trials_uniform`) |
| 2. Umbrales de los lemas no leídos por 01 | **PASA** para Part028–035: ninguno exponencial en `b` o `M`. Las renumeraciones de Part003–014: **no se pudo decidir** (no se reprobaron) |
| 3. `M` sólo en el error de `RefSplit` y en un `cut` | **PASA**, con un matiz: desde `cut` se propaga a otras escalas |
| 4. «Con este recorte solo no se baja de `exp₆`» | **PASA** la conclusión, como lectura. **FALLA** una de las razones: `moment_window` no manda. Manda `prior_density` |
| 5. El recorte en Lean | **PASA** como lema local (`tilt_window_b`, `tilt_window_exists`) |

Además quedó escrito el segundo paso que 01 daba por faltante: `PoolLemma` con `∃ D ξ` antes de `∀ M B`
(`pool_uniform`, `pool_reordered`).

**Lo que esto no da:** ni `N(C) ≤ exp₆(…)` ni la tasa `(log₆ n)^{1/5}/(log₇ n)^{6/5}` son teoremas. El `N₀` de los
lemas de abajo existe, pero el Lean no lo acota.

## 1. Uniformidad de `Trials` — PASA (PROBADO en Lean)

`trials_uniform` (`PoolU.lean`), con `ρ, σ ∈ (0, 1/4)` y `A > 0`:

> existen `C > 0` y `N₀` tales que para todo `n ≥ N₀` y **todos** los reales `b, M` con `1 ≤ b ≤ √(log log n)` y
> `0 < M ≤ √(log log n)`, con `τ = (log log n)^(−b)`: para todo `G` y todo `W` con `|W| = n` y `Rich5 G W ρ σ`, si no
> vale `RefSplit G W n^(1−τ/64) n^(1−τ/16) (C(1+log(1/τ))log n) exp(−(log log n)^M)`, entonces `Trial G W ⌈A log n⌉₊`.

- `C` y `N₀` se eligen antes que `b` y `M`; dependen sólo de `ρ, σ, A`.
- **Por qué sale.** Los lemas de Part028–035 ya están enunciados para una función `τ` cualquiera con `Tiny τ⁻¹`. Los
  que fijan la forma de `τ` o de `M` son `tau_extension` (Part034:14) y `cut_tiny` (Part034:187). Se rehace la cadena
  para familias `τ = f(log n)`, `M = m(log n)` (`trials_family`). Después se elige para cada `n` el peor par `(b, M)`
  de la ventana y se aplica el lema a esa familia.
- La ventana `√(log log n)` entra porque `(log L)^√(log L) = L^{o(1)}` (`slow_tiny`). No es la óptima.
- **Uso con `b = E₄`.** `Trials` se llama con exponentes `b+7` y `M+2`: pide `x ≥ (10b+302)²` y `n ≥ N₀`. Lo primero es
  `log L ≥ poly(E₄)`, o sea `n ≥ exp₆(O(j₁))`. Cumple lo que 01 pedía (`log log n ≥ poly(M, b)·E₄`).
- **Límite.** `N₀` sale de un argumento por filtros y por elección: el Lean no da su tamaño. Que no supere `exp₆` es
  **lectura**: los filtros sin `b` que miré dependen de `ρ, σ, A` y quedan muy por debajo, pero no hay cota escrita.

**`PoolLemma` reordenado — PROBADO en Lean.** `pool_uniform`: para `C > 0` y `ρ, σ ∈ (0, 1/4)` existen `D, ξ > 0` y
`N₀` tales que para todo `n ≥ N₀` y todos `M ≥ 1`, `B > 0` con `2(M+2) ≤ √(log log n)` y `2(B+4) ≤ √(log log n)` vale la
conclusión de `PoolLemma`. `pool_reordered` es la forma `∃ D ξ, ∀ M B, ∀ᶠ n`. El `PoolLemma` de la fuente dice
`∀ M B, ∃ D ξ, ∀ᶠ n`. Con esto la afirmación de 01 §4 («`b` no toca `D` ni `ξ`») deja de ser lectura.

## 2. Umbral de cada lema con `b = b(C)`

Leído en la fuente. Todo lo de Part028–035 queda además cubierto por `trials_uniform`.

| Lema | Dónde | Qué pide |
|---|---|---|
| `Tiny.mono`, 1.º | Part028:1567 | `f ≤ x`; sin `b` |
| `Tiny.mono`, 2.º | Part028:1648 | `τ > 0` |
| `Tiny.mono`, 3.º | Part034:19 | `log L > 1` |
| `Tiny.mono`, 4.º | Part034:178 | `0 < τ ≤ 1` |
| `Tiny.mono`, 5.º | Part034:194 | lo anterior y `log L > 1` |
| `tau_extension` | Part034:14 | `(log L)^b ≥ 1/σ`: mejora con `b` |
| `sample_growth` | Part034:35 | `256(log L)^b ≤ L` |
| `explicit_prepared` | Part030:441 | `τ⁻¹ ≤ k^{1/128}`, más `control_power` (sólo `ρ, σ, A`) y `scheduled_eventually` (Part029:650): `(log L)^{poly(b)} ≤ L^{1/128}` |
| `mark_budget_eventually` | Part030:198 | `(cte + log)·4096τ⁻¹ ≤ L` y `log D·4096τ⁻¹ ≤ L` |
| `probability_budget` | Part030:581 | `log 32 + 2 log k + log D ≤ k^{1/3}`; el resto, sin `b` |
| `selection_window` | Part035:291 | `H`, `400H/ε`, `8H²` y `H² + HJ·log + HQ`, todos `≤ L` |
| `binary_test` | Part033:2069 | no tiene `∀ᶠ`. Hipótesis: `8 ≤ τL/32`, `n > 1`, `0 < η ≤ 1`, `rankRate ≤ D`, `PrefixOK`. Las dos últimas salen de la elección de `D`, sin `b` ni `M` |
| `moment_window` | Part008:1048 | `t ≥ (32/η')²` con `η' = e^{−R}/480`; con `b` nuevo no queda otra condición en `η'` (`moment_window_b`, Lean) |
| `gap_window` | Part009:1775 | `64 log²⁷L ≤ σL`; sin `b`, pero `1/σ = E₅` |
| `prior_density` | Part013:235 | `(log L)⁴ ≥ 8·2^{d+1}a/δ`; sin `b` |

- Las condiciones con `b` son de la forma `(log L)^{poly(b)} ≤ L^c`, es decir `log L ≥ O(poly(b)·log b)`: `L ≥ E₅`,
  `n ≥ E₆`. **La sospecha de 01 (más umbrales `2^{exponente}` en Part028–035) no se confirma:** no encontré ninguno, y
  `trials_uniform` prueba que ninguno impide la ventana.
- Dos de los cuatro lemas exponenciales de 01 §5 están reescritos en Lean: `tau_le_step_u` (umbral `x ≥ 2(B+4)`) y
  `error_window_u` (umbral `x ≥ max(6, 2(M+2))`). Coinciden con 01, que en el segundo ya tenía `x ≥ 6`.
  `log_power_large` no hace falta reescribirlo para `tilt_window`: `tilt_window_b` lo evita. `eventually_power`
  (Part012:92) **no** lo pasé a Lean.
- **No se pudo decidir:** las ~70 renumeraciones de Part003–014 (80→`b`, etc.). Busqué los exponentes numéricos y
  coinciden con la lista de 01. No reprobé esos lemas.

## 3. Dónde aparece `M` — PASA con matiz

- En Part016–036 el exponente `M` figura en el error `exp(−(log log n)^M)` de `RefSplit` (Part017:520, Part034:55, 62,
  323, 330, 717, 752) y en `cut` (Part034:187, 323).
- **Matiz:** `cut` alimenta el costo, éste a `W`, y `W` a `J`, `Q` y `D`. Así que `M` mueve los umbrales de
  `selection_window` y `pretrial_eventually`. No mueve la constante de rango: en `trials_family`, `K` se elige antes.
- En `choose_fixed` (Part035:1741) sólo figura en el tipo. `single_lists` (Part036:219) es puntual en `M` y en `n`.

## 4. ¿Se puede bajar de `exp₆` con este recorte solo? — PASA la conclusión, FALLA una razón

- **`moment_window` no manda.** 01 §6 le atribuye `1/η = E₅`. Se instancia sólo con `R = log 16` (Part008:1076 y
  1169), así que su `η'` es la constante absoluta `1/7680`. La `η` de `choose_width` es otra.
- **`gap_window` fuerza `exp₆`.** Su conclusión `innerRadius L ≤ σL` implica `L ≥ 64/σ` si `log L ≥ 1` (`gap_forces`, Lean).
  Con `1/σ = E₅` (lectura), `n ≥ exp₆`.
- **`prior_density` también.** Su conclusión implica `(log L)⁴ ≥ 8·2^{d+1}a/δ` (`prior_forces`, Lean). Con
  `1/δ = E₄` (lectura), `L ≥ E₅`.
- **Cuál manda: `prior_density`** (cuenta mía sobre lo leído, con elecciones mínimas; no es teorema). `gap_window`
  pide `log L ≳ 2T`, con `T = 2δ/α ≍ A/δ`, lineal en `1/δ`. `prior_density` pide `log L ≳ 2^{d/4}` con
  `d ≍ (100C_g/l)·log(1/δ)`: una potencia de `1/δ` con exponente `≍ C_g/l`, muy grande.
- El recorte agrega `x ≥ 4(10b+302)²`, con `b ≈ log(6A/min(η, ρ))`. Es la misma altura `exp₆`.
- «No se baja» vale para esta arquitectura y estas elecciones mínimas. No es una cota inferior para otra prueba.

## 5. El recorte en Lean — PASA como lema local

`TiltB.lean` usa `tolB b A L = A·L/(log(A·L))^b` (`tolB 80 = tol`, por `rfl`):

```lean
theorem tilt_window_b {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) (p : ℕ) (hp : log (6*A/η) ≤ p)
    {L : ℝ} (hL : exp (exp 1) ≤ L) (h : ℝ)
    (hh : |h - (senders L : ℝ)/2| ≤ 3 * tolB (24+p) A L) :
    |2 * (h / (senders L : ℝ)) - 1| ≤ η

theorem tilt_window_exists {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) :
    ∃ b : ℕ, 24 ≤ b ∧ (b:ℝ) ≤ 25 + max 0 (log (6*A/η)) ∧
      ∀ L : ℝ, exp (exp 1) ≤ L → ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tolB b A L →
        |2 * (h / (senders L : ℝ)) - 1| ≤ η
```

El umbral es absoluto, `L ≥ e^e`: ni `A` ni `η` entran en él. Todo el costo pasa a `b`. El lema no está
enchufado en `exclude`: para eso faltan las renumeraciones del punto 2.

## Controles

- `TiltB.lean` y `PoolU.lean`: `exit 0`. Los ocho `#print axioms` dan sólo `propext`, `Classical.choice` y `Quot.sound`.
  Sin `sorry`, `axiom`, `native_decide` ni `unsafe` (búsqueda de texto).
- Tres mutantes, todos rechazados: `log(3A/η) ≤ p` en `tilt_window_b`; `(log L)^(log L)` en `slow_tiny`;
  `(M+2)/2` en lugar de `2(M+2)` en `pool_uniform`. Muestran que la prueba usa esas hipótesis, no que sean óptimas.
- No se corrió ningún cálculo numérico.

Para repetir, desde la raíz de la copia:

```
bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate19/TiltB.lean
bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate19/PoolU.lean
```

`PoolU.lean` tiene unas 960 líneas y no se pega acá; las salidas están en `TiltB.log` y `PoolU.log`. SHA-256:

```
d65d9b14906eff44585c58d0aa87102ca98020469f031fbca36e8c610978af4b  review/enjambre/_gate19/PoolU.lean
28e9fdd682221a3da083c5133797a823118afa0dee780efc411801657ccca9db  review/enjambre/_gate19/TiltB.lean
```

## Qué queda probado

- **PROBADO (Lean, lema local):** para todo `A ≥ 1` y `η > 0` hay `b ≤ 25 + max(0, log(6A/η))` con el que la ventana
  de inclinación vale para todo `L ≥ e^e`.
- **PROBADO (Lean):** `Trials` y `PoolLemma` uniformes en los exponentes, con las constantes elegidas antes y un solo
  `N₀`, en las ventanas `≤ √(log log n)` y `≤ √(log log n)/2` (salvo constantes aditivas).
- **PROBADO (Lean):** las dos implicaciones necesarias `gap_forces` y `prior_forces`.
- **Leído en la fuente:** los umbrales del punto 2, los lugares donde aparece `M` y las instancias de `moment_window`.

## Qué no

- **ABIERTO:** el umbral global `exp₆` y la tasa candidata. Faltan las renumeraciones y una cota efectiva de `N₀`.
- **Dado por bueno, sin rehacer:** las alturas `E₃, E₄, E₅` de `ξ, δ, η, σ` (de `L_contraste.md` y del frente 04, con
  elecciones mínimas donde el Lean usa `.exists`), y que las constantes de `Post.parameters` no ven 80/83/1100.
- **REFUTADO, sólo como razón:** que `moment_window` pida `L ≥ (1/η)^{O(1)}` con `1/η = E₅` (01 §6).

## Primer paso que falla o falta

La cadena Part003–014 con `b` en lugar de 80, hasta `exclude` (Part001). El primer lema a reescribir es
`eventually_power` (Part012:92), que todavía tiene umbral `log L ≥ 2^a`.

## Siguiente paso concreto

Copiar a un archivo propio `tol`, `cutoff` y `SamplingScale` con `b` como parámetro. Reprobar `eventually_power` con
umbral `log L ≥ max(a·log A, e)`, y después `eventually_scales`, `parameter_window` y `envelope` usando `tilt_window_b`
y `pool_uniform`. Si llega a `exclude`, el recorte queda en Lean en forma cualitativa. Para bajar de `exp₆` hay que
atacar `prior_density` primero y `gap_window` después.

ESTADO: PROBADO — el recorte `b = b(C)` compila como lema local y `Trials` es uniforme en `(b, M)` en Lean; el umbral global `exp₆` y la tasa siguen siendo lectura candidata, no teorema.
