# 107 · Lean: la fila `exp₄` número 2 — `CBS.sender_log_small` (Part008:945)

Frente 107, 24/12/2026, un agente (Fable 5.2), sin gate. Sesión retomada tras un corte.
Archivo Lean: `review/enjambre/_gate107/Fila.lean`; salida del compilador: `_gate107/Fila.log`.

## Fila elegida

Filas con altura `exp₄` en las tablas 20–33, por archivo y línea, sin repetir: Part003:995 (`log_power_large`; sólo
el lector b la da `exp₄`, «en la peor llamada»), **Part008:946 (`sender_log_small`, los dos lectores)**, Part008:1033,
1340, 1356, Part009:653, 1834, 1890, 1904, Part013:22, 236, 249, 266, 274, 399, 414, Part014:1526.
Part001:1371 figura «SIN DECIDIR, al menos `exp₄`» en los dos lectores: no la conté como fila de altura `exp₄`.
Con ese criterio la número 2 es `sender_log_small`. Si se contara Part001:1371, la 2 sería `log_power_large`,
que es paramétrica (su altura la pone quien llama).

## Qué queda probado

**1. Cuenta del umbral (leída en la fuente, Part008:945–958 y Part003:616–654).** PROBADO por lectura:
`sender_log_small {C ε} (hC : 0 ≤ C) (hε : 0 < ε) : ∀ᶠ L in atTop, senders L * (C * log L) ≤ ε * L`, con
`senders L = 2⌈raw L 24 / 2⌉₊` y `raw L 24 = L/(log L)^24`. Filtros de la prueba: `raw L 24 ≥ 2`,
`log L ≥ max(2C/ε, 1)`, `L > 0`. Única llamada: `pattern_uniform` (Part008:1343) con `C = u+1` (natural) y
`ε = δ/200`, o sea `log L ≥ 400(u+1)/δ`.
Altura: `L ≥ exp(400(u+1)/δ)`; con `n = e^L`, `n ≥ exp₂(400(u+1)/δ)`. Es `exp₄` **si** `(u+1)/δ` es de altura 2.
Ese dato lo doy por bueno de los informes 16 (l. 58), 22 y 23; no lo rehice. La prueba pide `2C/ε` donde alcanza su
raíz 23 (`h2 : 2C/ε ≤ log L ^ 23` sale de `le_self_pow₀`); eso no cambia la altura (ver punto 3).

**2. `N₀` explícito (Lean).** En `Fila.lean`, `namespace Gate107`:

- `L0 C ε := exp (max (2*C/ε) 2)`.
- `sender_log_small_explicit (hC : 0 ≤ C) (hε : 0 < ε) : ∀ L, L0 C ε ≤ L → senders L * (C * log L) ≤ ε * L`.
  Misma conclusión que el original, para todo real `L ≥ L0`. No usa el filtro `raw L 24 ≥ 2` (que no es explícito):
  lo reemplaza `senders L ≤ raw L 24 + 2` y `1.8·(log L)² ≤ L`. Constantes: sólo `C` y `ε`; el `2` es absoluto.
- `original_from_explicit`: de la versión explícita sale el `∀ᶠ` con el enunciado literal del original (control).
- `necessity (hC : 0 ≤ C) (hL : 1 < L) : senders L * (C * log L) ≤ ε * L → C ≤ ε * (log L)^23`.
  Recíproca: en todo `L > 1` donde vale la conclusión, `log L ≥ (C/ε)^{1/23}`.

Los cuatro compilan (ver «Compilación»).

**3. ¿Baja a `exp₃` cambiando una constante o una definición?**

- **Cambiando una constante de este lema: no.** PROBADO (`necessity` y `sender_log_small_explicit`, compilados): el umbral verdadero
  en `L` está entre `exp((C/ε)^{1/23})` (necesario) y `exp(max(2C/ε, 2))` (suficiente). Raíz 23 o lineal, si `C/ε` es
  de altura 2 las dos son de altura 3 en `L` y `exp₄` en `n`. Cambiar el 24 de `senders` por otro exponente fijo `p`
  da raíz `p−1`: misma altura.
- **Cambiando la definición de `senders`:** PARCIAL (cuenta en papel, sin Lean). Con `senders L ≈ L/exp(√log L)` el
  lema pediría `exp(√log L) ≥ 2C·log L/ε`, o sea `log L ≳ log²(C/ε)`: altura 2 en `L` y `exp₃` en `n`. Pero el
  informe 39 (leído, l. 60–76; obstrucciones compiladas según su autor) dice que con `tol` fijo (el 80 de Part003:619)
  `count_tolerance` y `sender_log_small` juntos fuerzan `(log(AL))^80 ≥ 2·10⁴·A²·((u+1)/δ)²·(log L)²` para **toda**
  elección de `senders`. Así que cambiar sólo `senders` no alcanza: habría que cambiar también `tol` a una forma no
  polilogarítmica, y eso toca `tilt_window`, `count_tolerance` y `many_regular`. No lo estudié.
- **Bajando la altura de `(u+1)/δ` en la llamada:** ABIERTO. `u` y `δ` salen de `ScaleCB.choose hA hξ' hB m 7`
  (Part014:1542), después de `m` (de `eventually_row_bound`). Si `(u+1)/δ` fuera de altura 1, esta fila sería `exp₃`
  sin tocar el lema. No leí `ScaleCB.choose` para decidirlo.

## Qué no

- No rehice la altura 2 de `(u+1)/δ`.
- No hay versión explícita de `pattern_uniform` acá (la tiene el frente 51, `_gate51/Umbral.lean`, con otro umbral).
- No probé que el umbral no baje por otra prueba de `pattern_uniform` que no pase por este lema; `necessity` sólo
  habla del enunciado de `sender_log_small`.

## Primer paso que falla o falta

Decidir la altura de `(u+1)/δ` leyendo `ScaleCB.choose` (Part009:1904) y lo que fija `δ`.

## Siguiente paso concreto

Leer `ScaleCB.choose` y escribir `u` y `δ` en función de `m`, `A`, `ξ`; con eso `L0 (u+1) (δ/200)` da el umbral
numérico de esta fila.

## Compilación

`bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate107/Fila.lean` (Lean 4.36.0, contra
`~/howe82` sin tocarlo), 24/12 21:5x UTC. Salida completa (`_gate107/Fila.log`):

```
Fila.lean:40:4: warning: Unused tactic linter: `unfold L0 at this` does not change the goal.

Note: This linter can be disabled with `set_option linter.unusedTactic false`
'Gate107.sender_log_small_explicit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Gate107.original_from_explicit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Gate107.necessity' depends on axioms: [propext, Classical.choice, Quot.sound]
rc=0
```

Sin errores ni `sorry`; los tres teoremas dependen sólo de `propext`, `Classical.choice` y `Quot.sound`. El único
aviso es del linter (`unfold L0 at this` «no cambia el objetivo»: actúa sobre una hipótesis; sin esa línea el
`rwa` falla, lo vi en la corrida anterior). Corridas previas de esta sesión: una con dos errores (desplegar `L0`;
un `linarith` con el decimal `1.8`), corregidos cambiando `1.8` por `9/5`.

Archivo completo:

```lean
import Conjectures.Erdos.P82.Part036
/-! Frente 107 (24/12/2026). `N₀` explícito para `CBS.sender_log_small` (Part008:945). -/
namespace Gate107
open Real Filter Bounty.Regular82 Bounty.Regular82.Scale

/-- Umbral en `L`: el de la prueba de Howe (`log L ≥ max (2C/ε) 1`) con `2` en lugar de `1`, y sin el
filtro no explícito `raw L 24 ≥ 2`. -/
noncomputable def L0 (C ε : ℝ) : ℝ := exp (max (2 * C / ε) 2)

/-- `senders L ≤ raw L 24 + 2` cuando `raw L 24 ≥ 0`. -/
theorem senders_le_add_two {L : ℝ} (h : 0 ≤ raw L 24) : (senders L : ℝ) ≤ raw L 24 + 2 := by
  unfold senders
  push_cast
  linarith only [h, Nat.ceil_lt_add_one (show 0 ≤ raw L 24 / 2 by linarith only [h])]

/-- `(9/5)·(log L)² ≤ L` para `L > 0` con `log L ≥ 0`. -/
theorem sq_log_le {L : ℝ} (hL : 0 < L) (ht : 0 ≤ log L) : 9/5 * log L ^ 2 ≤ L := by
  have e1 : log L / 2 ≤ exp (log L / 2 - 1) := by
    linarith only [Real.add_one_le_exp (log L / 2 - 1)]
  have e2 : exp (log L / 2) = exp 1 * exp (log L / 2 - 1) := by
    rw [← Real.exp_add]; ring_nf
  have e0 : (27/10:ℝ) ≤ exp 1 := by linarith only [Real.exp_one_gt_d9]
  have e3 : 27/20 * log L ≤ exp (log L / 2) := by
    rw [e2]
    have := mul_le_mul e0 e1 (by positivity) (exp_pos 1).le
    linarith only [this]
  have e4 : L = exp (log L / 2) * exp (log L / 2) := by
    rw [← Real.exp_add, add_halves, Real.exp_log hL]
  have e5 := mul_le_mul e3 e3 (by positivity) (exp_pos (log L / 2)).le
  rw [← e4] at e5
  nlinarith only [e5, sq_nonneg (log L)]

/-- **Versión con `N₀` explícito de `CBS.sender_log_small`**: misma conclusión, para todo `L ≥ L0 C ε`. -/
theorem sender_log_small_explicit {C ε : ℝ} (hC : 0 ≤ C) (hε : 0 < ε) :
    ∀ L : ℝ, L0 C ε ≤ L → (senders L : ℝ) * (C * log L) ≤ ε * L := by
  intro L hL
  have hL0 : 0 < L := (exp_pos _).trans_le hL
  have ht : max (2 * C / ε) 2 ≤ log L := by
    have := Real.log_le_log (exp_pos _) hL
    unfold L0 at this
    rwa [Real.log_exp] at this
  have ht2 : 2 ≤ log L := (le_max_right _ _).trans ht
  have h3 : 2 * C ≤ log L * ε := (div_le_iff₀ hε).mp ((le_max_left _ _).trans ht)
  have htp : 0 < log L := by linarith only [ht2]
  have hraw : 0 ≤ raw L 24 := by unfold raw; positivity
  have hsq := sq_log_le hL0 htp.le
  have h22 : (4:ℝ) ≤ log L ^ 22 :=
    calc (4:ℝ) ≤ 2 ^ 22 := by norm_num
      _ ≤ log L ^ 22 := pow_le_pow_left₀ (by norm_num) ht2 22
  -- primer término: `raw L 24 * (C log L) ≤ εL/8`
  have T1 : raw L 24 * (C * log L) ≤ ε * L / 8 := by
    unfold raw
    rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    have a1 : L * (C * log L) ≤ L * (log L * ε / 2 * log L) := by
      apply mul_le_mul_of_nonneg_left _ hL0.le
      apply mul_le_mul_of_nonneg_right _ htp.le
      linarith only [h3]
    have a2 := mul_le_mul_of_nonneg_left h22 (show 0 ≤ ε * L * log L ^ 2 / 8 by positivity)
    have a3 : ε * L / 8 * log L ^ 24 = ε * L * log L ^ 2 / 8 * log L ^ 22 := by ring
    have a4 : L * (log L * ε / 2 * log L) = ε * L * log L ^ 2 / 8 * 4 := by ring
    rw [a3]; rw [a4] at a1; exact a1.trans a2
  -- segundo término: `2·(C log L) ≤ (5/9)·εL`
  have T2 : 2 * (C * log L) ≤ ε * L * (5/9) := by
    have b1 : 2 * C * log L ≤ log L * ε * log L := mul_le_mul_of_nonneg_right h3 htp.le
    have b2 := mul_le_mul_of_nonneg_left hsq hε.le
    have b3 : ε * (9/5 * log L ^ 2) = 9/5 * (log L * ε * log L) := by ring
    rw [b3] at b2
    linarith only [b1, b2]
  have hCt : 0 ≤ C * log L := mul_nonneg hC htp.le
  calc (senders L : ℝ) * (C * log L)
      ≤ (raw L 24 + 2) * (C * log L) := mul_le_mul_of_nonneg_right (senders_le_add_two hraw) hCt
    _ = raw L 24 * (C * log L) + 2 * (C * log L) := by ring
    _ ≤ ε * L / 8 + ε * L * (5/9) := add_le_add T1 T2
    _ ≤ ε * L := by
        have : 0 ≤ ε * L := by positivity
        linarith only [this]

/-- Control: la forma explícita devuelve el `∀ᶠ` del original, con el mismo enunciado. -/
theorem original_from_explicit {C ε : ℝ} (hC : 0 ≤ C) (hε : 0 < ε) :
    ∀ᶠ L : ℝ in atTop, (senders L : ℝ) * (C * log L) ≤ ε * L :=
  (eventually_ge_atTop (L0 C ε)).mono (sender_log_small_explicit hC hε)

/-- Control de tipo: es literalmente el enunciado de `CBS.sender_log_small`. -/
example {C ε : ℝ} (hC : 0 ≤ C) (hε : 0 < ε) :
    ∀ᶠ L : ℝ in atTop, (senders L : ℝ) * (C * log L) ≤ ε * L := CBS.sender_log_small hC hε

/-- **Necesidad**: en un `L > 1` donde vale la conclusión, `C ≤ ε·(log L)^23`. O sea, el umbral
verdadero es `log L ≥ (C/ε)^{1/23}`: la prueba de Howe pide `2C/ε` donde basta su raíz 23, pero ninguna
prueba baja de esa raíz. -/
theorem necessity {C ε L : ℝ} (hC : 0 ≤ C) (hL : 1 < L)
    (h : (senders L : ℝ) * (C * log L) ≤ ε * L) : C ≤ ε * log L ^ 23 := by
  have hL0 : 0 < L := zero_lt_one.trans hL
  have ht : 0 < log L := Real.log_pos hL
  have h1 : raw L 24 * (C * log L) ≤ ε * L :=
    (mul_le_mul_of_nonneg_right (senders_low L) (mul_nonneg hC ht.le)).trans h
  have h2 : raw L 24 * (C * log L) = L * (C / log L ^ 23) := by
    unfold raw; field_simp
  rw [h2, mul_comm ε L] at h1
  have h4 := le_of_mul_le_mul_left h1 hL0
  exact (div_le_iff₀ (by positivity)).mp h4

end Gate107
#print axioms Gate107.sender_log_small_explicit
#print axioms Gate107.original_from_explicit
#print axioms Gate107.necessity
```

ESTADO: PROBADO — `Fila.lean` compila con los tres axiomas habituales y da `sender_log_small` para todo `L ≥ exp(max(2C/ε, 2))`, más la recíproca `C ≤ ε·(log L)^23`; la altura `exp₄` de la fila depende de que `(u+1)/δ` sea de altura 2, que no rehice, y no baja cambiando una constante del lema.
