# 50 · Lean: umbral explícito para `prior_density` (`Part013:235`)

Frente 50, tandas 5 a 8 del enjambre, 24/12/2026, objetivo `17442acd`. Un agente (Fable 5.2), sin gate.
Archivo: `review/enjambre/_gate50/Umbral.lean`. `~/howe82` existe y no se tocó.

## Qué queda probado

**Leído en la fuente** (`~/howe82/Conjectures/Erdos/P82/Part013.lean`, l. 235–246): el original es

```lean
theorem prior_density (hδ : 0 < δ) (d : ℕ) (a : ℝ) :
    ∀ᶠ L : ℝ in atTop, ∀ K : ℝ, 0 < K → K ≤ exp (a*L/(log L)^4) →
      (2:ℝ)^(d+1)*log K ≤ δ*L/8
```

Junta tres `∀ᶠ`: `log_power_large 4 _ (8·2^(d+1)·a/δ)` (el dominante: `B ≤ (log L)^4`), `0 < L` y `0 < log L`.
Los tres quedan cubiertos por el umbral de abajo; no queda ninguno sin explicitar.

**PROBADO (compila, Lean 4.36.0 contra los módulos de `~/howe82`; registro en `_gate50/Umbral.log`, `exit 0`).** Con `B := 8·2^(d+1)·a/δ`, para todo
`δ > 0`, `d : ℕ`, `a : ℝ` (sin restricción de signo en `a`):

1. `prior_density_core`: si `0 < L`, `0 < log L` y `B ≤ (log L)^4`, vale la conclusión del original para ese `L`.
   Es la prueba de Howe sin el filtro.
2. `prior_density_explicit`: `∃ N₀, N₀ ≤ exp (max 1 B) ∧ ∀ L ≥ N₀, ∀ K, 0 < K → K ≤ exp (a*L/(log L)^4) →
   2^(d+1)*log K ≤ δ*L/8`.
3. `prior_density_explicit_root` (más fino): lo mismo con `N₀ ≤ exp (max 1 ((max 0 B)^(1/4)))`.
4. `prior_density_of_explicit`: de (3) se recupera el `∀ᶠ` original, con el mismo tipo que
   `Bounty.Regular82.CBS.prior_density` (el `example` final los junta con `.and`, lo que fuerza igualdad de tipos).

5. `choose_depth_explicit`: `Ent.choose_depth` (Part008:417, de donde `prior_depth` saca `d`) con testigo acotado.
   Para `D > 0`, `ε > 0`, `C ≥ 1`, `l > 0`: `∃ j : ℕ, j ≤ max 0 X + 1 ∧ 2·D·exp(−(l/(100C))·j) ≤ ε/2`, con
   `X = −log(ε/2/(2D)) / ((1/(100C))·l) = (100C/l)·log(4D/ε)`. O sea `d ≤ (100C/l)·log(4D/ε) + 1`: lineal en `C`.

`#print axioms` de los cinco: `[propext, Classical.choice, Quot.sound]`. Sin `sorry`, sin errores ni avisos.

**Expresión de `N₀`** (en la variable `L` del lema, que es real): `N₀ = exp(max(1, (max(0, 8·2^(d+1)·a/δ))^{1/4}))`.
El testigo es exactamente esa expresión (la cota `N₀ ≤ …` se prueba con `le_rfl`).

**Altura.** En los parámetros del lema (`d`, `a`, `δ`), `N₀` es **una** exponencial de `(2^(d+1)·a/δ)^{1/4}`: una
exponencial en `a/δ` y doble exponencial en `d`. En `n` (con `L = log n`) eso es `n ≥ exp₂(max(1, B^{1/4}))`.

## Qué no

- **PARCIAL: la altura en `C`.** El lema no menciona `C`; depende de cómo se instancian `d`, `a`, `δ`.
  - Probado acá (5): en `prior_depth` (Part013:248–252) `d` sale de `choose_depth` con `D ↦ 2D·log 2`, `ε ↦ δ/4`,
    así que se puede tomar `d ≤ (100C/l)·log(16·D·log 2/δ) + 1`. Entonces `2^(d+1)` es exponencial en
    `(C/l)·log(D/δ)` y `N₀` (en `L`) es **doble exponencial** en esa cantidad: `n ≥ exp₃((C/l)·log(D/δ)·O(1))`
    si `a`, `l`, `D`, `δ` fueran de altura 0. **No compuse (5) con (3) en Lean**: `prior_depth` usa el `d` de
    `choose_depth` tal como viene (`∃` opaco), y habría que reescribir `prior_depth` con el testigo.
  - Lectura ajena, sin verificar acá (informe 16, tabla §1): en las tres llamadas `(2^{d+1}, δ*)` vale `(m, ξ'/25)`,
    `(g, δ/25)`, `(2^{d+1}, δ)`, con `1/δ*` de altura 2 tras los recortes 02 y 03; de ahí `B` de altura 2 y
    `n ≥ exp₄`. Lo de acá **confirma la forma del umbral** que 16 leyó (`log L ≥ max(B, 1)`) y la mejora a
    `log L ≥ max(1, B^{1/4})`; la raíz cuarta no cambia la altura (potencia fija de altura ≥ 1). La altura de `B`
    en `C` sigue siendo lectura de 16.
- No se explicitaron los otros `∀ᶠ` de la cadena `prior_*` (`prior_scalar_pow`, con `log_power 1099` y
  `exp_linear`; `senders_tendsto` en `prior_depth`). El informe 16 pone el cuello `exp₄` en esta zona; con lo de
  acá, `prior_density` solo no lo explica: su umbral propio es una exponencial de `B^{1/4}`. Si el `exp₄` atribuido
  a «`prior_density` (Part013:235)» es real, viene de la altura de `d`/`a`/`δ` o de los vecinos, no del `∀ᶠ` del lema.
- El umbral no es óptimo en constantes (el `max 1` sobra cuando `B` es grande; para `a ≤ 0` basta `L > 1`).

## Primer paso que falla o falta

Ninguno falla en lo pedido. Falta: componer (5) con (3) en un `prior_depth` con umbral cerrado (hay que reescribir
`prior_depth`, que además trae `senders L ≥ 2^(d+1)+2` por `senders_tendsto`, sin tasa), y fijar en Lean las
alturas de `a`, `l`, `D`, `δ` en las tres llamadas (Part013:401, 415).

## Siguiente paso concreto

1. `prior_depth` con testigo: `∃ d ≤ (100C/l)·log(16D·log 2/δ)+1, ∀ a, ∃ N₀ ≤ …, ∀ L ≥ N₀, …`, usando (5) y (3)
   más un umbral explícito para `senders L ≥ 2^(d+1)+2` (`senders L = 2⌈L/(2 log²⁴ L)⌉`, Part003:622 según 16).
2. Lo mismo para `prior_scalar_pow`: su umbral pide `(log L)^1099 ≤ δL/4`, que es el candidato a dominar.

## Reproducir

```
bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate50/Umbral.lean
```

Salida obtenida (completa):

```
'Umbral50.prior_density_core' depends on axioms: [propext, Classical.choice, Quot.sound]
'Umbral50.prior_density_explicit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Umbral50.prior_density_explicit_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'Umbral50.prior_density_of_explicit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Umbral50.choose_depth_explicit' depends on axioms: [propext, Classical.choice, Quot.sound]
exit 0
```

`sha256(Umbral.lean) = 4b309c35e95ddb5a4b0eb8825c5856fe37bb5a0f5f56a79c73652122f2530a18`. Nota de proceso: la sesión se cortó una vez y la VM se reinició; la compilación
final se hizo después del reinicio, con la máquina cargada (por eso no doy tiempo).

ESTADO: PROBADO — `prior_density` con umbral explícito `N₀ = exp(max(1, (max(0, 8·2^(d+1)·a/δ))^{1/4}))` compila con los tres axiomas habituales; además `choose_depth` con testigo `d ≤ (100C/l)·log(4D/ε)+1`; la altura en `C` de `B` queda PARCIAL (sin componer en Lean).
