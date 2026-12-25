# Encargo 54 · Lean: de un umbral `N(C)` a una tasa para `F(n)`

Autor: un agente (Claude Fable 5.2), 24/12/2026, en erdos4. **Sin gate.** Dos sesiones (la primera se cortó por
límite de uso antes de compilar). Archivo: `review/enjambre/_gate54/Inversion.lean` (sólo `import Mathlib`).

## Qué queda probado

**PROBADO (Lean 4, compila; axiomas `propext`, `Classical.choice`, `Quot.sound`).** `Gate54.inversion`:

```lean
theorem inversion (f : ℕ → ℝ) (C₀ K : ℝ)
    (h : ∀ C : ℝ, C₀ ≤ C → ∀ n : ℕ,
      Real.exp (Real.exp (Real.exp (Real.exp (K * C ^ 5 * (Real.log C) ^ 6)))) ≤ (n : ℝ) →
      C * Real.log n ≤ f n) :
    ∃ c : ℝ, 0 < c ∧ ∃ n₀ : ℕ, ∀ n : ℕ, n₀ ≤ n →
      c * Real.log n * (Real.log (Real.log (Real.log (Real.log n)))) ^ (1 / 5 : ℝ) /
        (Real.log (Real.log (Real.log (Real.log (Real.log n))))) ^ (6 / 5 : ℝ) ≤ f n
```

- Cuantificadores: para toda `f : ℕ → ℝ` y todos `C₀, K` reales (**sin** hipótesis de signo sobre `K` ni `C₀`).
  `exp₄` y `log₄`, `log₅` están escritos como composiciones explícitas de `Real.exp` / `Real.log`; los exponentes
  `1/5` y `6/5` son `rpow` reales.
- **El exponente y la potencia del logaritmo salen exactamente como se pedía:** `(log₄ n)^{1/5}/(log₅ n)^{6/5}`.
- Constante: el testigo es `c = 1/max(K,1)`; depende sólo de `K`. No es óptima: en papel sale
  `c = max(K,1)^{-1/5}` (usé `a⁵ ≤ a` para `a ≤ 1` y ahorrarme un `rpow`). `n₀` no es explícito (sale de
  `eventually_atTop`); depende de `K` y `C₀`.
- Lemas auxiliares, en el mismo archivo y compilados:
  - `tendsto_C`: `a·y^{1/5}/(log y)^{6/5} → ∞` para `a > 0` (por `tendsto_exp_mul_div_rpow_atTop` compuesto con `log`).
  - `clave`: si `y ≥ 1`, `log y ≥ 1` y `C := y^{1/5}/(max(K,1)·(log y)^{6/5}) ≥ 1`, entonces `K·C⁵·(log C)⁶ ≤ y`.
- Idea de la prueba: con `y = log₄ n` se elige `C = a·y^{1/5}/(log y)^{6/5}`, `a = 1/max(K,1)`. Entonces
  `C⁵ = a⁵·y/(log y)⁶` y `0 ≤ log C ≤ log y` (porque `1 ≤ C ≤ y`), así que `K·C⁵·(log C)⁶ ≤ max(K,1)·a⁵·y ≤ y`;
  por monotonía, `exp₄(K·C⁵·log⁶C) ≤ exp₄(log₄ n) = n` para `n` grande, y `C → ∞` da `C ≥ max(C₀,1)`.

Salida del compilador (`bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate54/Inversion.lean`),
completa, sin avisos ni errores:

```
'Gate54.inversion' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Qué no

- **No hay corolario para `Erdos82.F`.** El lema es abstracto; no se importó `Part036` ni se instanció en
  `f = fun n => (Erdos82.F n : ℝ)`. La instanciación es `inversion _ C₀ K h`, pero **la hipótesis `h` (el umbral
  `exp₄(K·C⁵log⁶C)`) no es un teorema**: es la lectura candidata del informe 16 (cabecera de `AGENTS.md`). Este
  archivo no la prueba ni la toca. La tasa para `F(n)` sigue siendo **lectura candidata, no teorema**.
- No se probó optimalidad de la tasa (que de ese umbral no salga más). ABIERTO; no se intentó.
- `c` y `n₀` no están calculados más allá de `c = 1/max(K,1)`.
- Sin gate de otro agente. No se hicieron mutaciones del enunciado.

## Primer paso que falla o falta

Ninguno dentro del lema pedido. Lo que falta está afuera: un teorema Lean con la forma de `h` para `Erdos82.F`
(umbral explícito `exp₄`), que hoy no existe.

## Siguiente paso concreto

1. Gate de otro modelo sobre el enunciado (que `exp₄`/`log₄`/`log₅` y los exponentes sean los pedidos) y recompilación.
2. Si alguna vez se formaliza el umbral, encadenar: `Gate54.inversion (fun n => (Erdos82.F n : ℝ)) C₀ K h`.
3. Si el umbral real fuera `exp_k(K·C^p·log^q C)` con otros `k, p, q`, la misma prueba da
   `(log_k n)^{1/p}/(log_{k+1} n)^{q/p}`; convendría generalizar el lema a `p, q` (no hecho; PARCIAL como afirmación,
   sólo está compilado el caso `k=4, p=5, q=6`).

## Separación de fuentes

- Leído en la fuente: sólo `lean_suelto.sh` y la existencia de `~/howe82` (con `Part036.lean`, `theorem target`).
- Dado por bueno: Mathlib (`tendsto_exp_mul_div_rpow_atTop`, `Real.rpow_*`), verificado por el compilador.
- No se hizo cómputo numérico.

ESTADO: PROBADO — `Gate54.inversion` compila con los tres axiomas habituales y enuncia lo pedido, con exponentes `1/5` y `6/5` y `c = 1/max(K,1)`; es el lema abstracto, no una tasa para `F(n)`.
