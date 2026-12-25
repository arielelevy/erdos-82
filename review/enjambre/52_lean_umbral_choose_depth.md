# Encargo 52 · Lean: umbral explícito para `choose_depth` (`Part008:417`) y `choose_budget` (`Part009:1189`)

Autor: Fable 5.2, un agente, **sin gate**. La sesión se cortó una vez por límite de uso y se retomó a las 16:45 UTC
del 24/12. `~/howe82` existe; se leyó y no se tocó.

Archivo: `review/enjambre/_gate52/Umbral.lean` (importa `Conjectures.Erdos.P82.Part036`). Compilado con
`bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate52/Umbral.lean`: código de salida 0,
ningún error ni aviso, y la salida completa fue

```
'Gate52.choose_depth_explicit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Gate52.choose_budget_explicit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Gate52.choose_budget_of_explicit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Qué queda probado

**Leído en la fuente.** `Ent.choose_depth` (`Part008:417`) **no tiene `∀ᶠ`**: es
`∃ j : ℕ, 2*D*exp(-(1/(100*C))*l*j) ≤ ε/2`, con `j` sacado de `exists_nat_gt`, sin cota. Su versión «con umbral» es
acotar el testigo. `Support82.choose_budget` (`Part009:1189`) sí es un `∀ᶠ L in atTop`, y junta cuatro:
`L ≥ 1`, `L ≥ 2/α`, `linear_exp` (por `tendsto_exp_div_pow_atTop`, sin umbral) y `eventually_poly`.

**1. PROBADO (Lean) — `Gate52.choose_depth_explicit`.** Para todos `C, l, D, ε : ℝ` con `0 < D`, `0 < ε`, `1 ≤ C`,
`0 < l`:

```lean
∃ j : ℕ, (j : ℝ) ≤ max 0 (100 * C / l * log (4 * D / ε)) + 1 ∧
  2*D*exp (-(1/(100*C))*l*j) ≤ ε/2
```

Testigo: `j = ⌈max 0 (100·C/l · log(4D/ε))⌉₊`. Misma conclusión que el original, más la cota.
**Altura en `C`: lineal** (`j ≤ 100·C·log(4D/ε)/l + 1`), con `l, D, ε` fijos. No hay constante oculta.

**2. PROBADO (Lean) — `Gate52.choose_budget_explicit`.** Para todos `A, ξ, δ : ℝ`, `g : ℕ` con `0 < A`, `0 < ξ`,
`0 < δ`, `δ ≤ ξ/100`, `g·δ ≤ ξ/100`, y con

- `α₀ = δ / (20000 * (4000 * A / δ))` (`= δ²/(8·10⁷·A)`; es el mismo `α` que elige `choose_sparse`),
- `u₀ = ⌈(12A + 2ξ)/ξ⌉₊`,
- `N₀ = max (max 1 (2/α₀)) (max (20000·(2A+1)/ξ²) (e·(2A+1)^{u₀} + 1))`,

vale `0 < α₀` y `∀ L : ℝ, N₀ ≤ L → Budget A ξ δ L g u₀ ⌊α₀ * L⌋₊`. No queda ningún `∀ᶠ` ni existencial: los
cuatro `∀ᶠ` del original están cubiertos (`linear_exp` se reemplazó por `1 + x + x²/2 ≤ exp x`, que da el umbral
`20000·(2A+1)/ξ²`). `N₀` no depende de `g`.

**3. PROBADO (Lean) — `Gate52.choose_budget_of_explicit`.** De (2) se recupera el enunciado original
`∃ α u, 0 < α ∧ ∀ᶠ L in atTop, Budget A ξ δ L g u ⌊α*L⌋₊`. Control de que (2) no es más débil que el original.

**Altura de `N₀` de `choose_budget`.** El lema no menciona `C`. En sus propios parámetros:
`N₀ ≤ max(1.6·10⁸·A/δ², 20000(2A+1)/ξ², e·(2A+1)^{(12A+2ξ)/ξ + 1} + 1)`: polinomial en `1/δ`, y **una sola
exponencial** en `(A/ξ)·log A` (el término de `eventually_poly`, dominante cuando `A/ξ` es grande).

## Qué no

- **ABIERTO: la altura de `N₀` de `choose_budget` en `C`.** Depende de cómo `A, ξ, δ` dependen de `C` en el
  llamador (`Part009:1906`), que no leí. No afirmo ninguna altura `exp_k` en `C` para ese lema.
- **PARCIAL (lectura, no teorema):** en `cb_moment` (`Part008:427`) el `j` de `choose_depth` entra como
  `g = 2^(j+1)` y `δ = ε/2/2^(j+1)`; con (1) eso daría `g ≤ 2^(100·C·log(4D/ε)/l + 2)`, una exponencial en `C`.
  No lo compilé como lema: `cb_moment` con cota explícita sobre `g` y `δ` queda sin hacer.
- No coteje estos números con la tabla de `review/enjambre/16_umbral_con_los_dos_recortes.md`.
- La cota de (1) no es ajustada para `4D ≤ ε` (ahí `j = 0`, y la cota da `1`); es inocuo.

## Primer paso que falla o falta

Ninguno en lo pedido: los dos lemas compilan. Falta propagar: (a) `cb_moment` con `g, δ` explícitos; (b) leer en
`Part009:1906` y `Part013:253` qué `A, ξ, δ, D, ε, l` se pasan, para traducir las dos cotas a altura en `C`.

## Siguiente paso concreto

Enunciar `cb_moment_explicit` con `g = 2^(⌈max 0 (100·C/l·log(4D/ε))⌉₊ + 1)` y `δ = ε/2/g` como testigos (la
prueba del original sirve casi literal usando `choose_depth_explicit`), y luego seguir los parámetros en
`Part009:1906`.

ESTADO: PROBADO — `Umbral.lean` compila con los tres axiomas habituales; `choose_depth` con testigo `j ≤ 100·C/l·log(4D/ε) + 1` (lineal en `C`) y `choose_budget` con `α`, `u` y `N₀` en forma cerrada, sin `∀ᶠ` restante; la altura de ese `N₀` en `C` queda abierta porque depende del llamador.
