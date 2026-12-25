# Encargo 61 · `tilt_window`: ¿es necesario un umbral `exp₄`?

24/12/2026. Un agente (Claude Opus 5.6), solo, sin subagentes. **Sin gate.** Fuente: `~/howe82` (existe; sólo lectura,
nada recompilado ahí). Rutas relativas a `Conjectures/Erdos/P82/`. Lean propio: `_gate61/Nec61.lean`, pegado al final.
`L = log n`, `s = senders L`, `tol = tol A L`.

## Respuesta corta

1. **Las dos exponenciales de `η` a `n` son necesarias (PROBADO, Lean).** La conclusión de `tilt_window` en un `L`
   dado equivale a `6·tol ≤ η·s`. Por eso su umbral es `log L ≍ (A/η)^{1/56}`, o sea `n = exp₂(Θ((A/η)^{1/56}))`,
   con constantes absolutas en las dos direcciones. Ninguna otra prueba del mismo enunciado lo mejora.
2. **No hay desigualdad que afinar.** `tilt_window` es determinista: no usa Chebyshev, Chernoff ni unión de eventos.
   La única pérdida de la prueba es pedir `log L ≥ 6A/η` donde alcanza la raíz 56. Eso no cambia la altura.
3. **El `4` no es de `tilt_window`: es `2` más la altura de `1/η`.** Con la `η` que resulta de 02 + 03 (altura 2,
   lectura de 16), cualquier prueba pide `n ≥ exp₄`. Pero esa altura no es forzosa: el recorte de 40 la baja.
   Con él, el mismo `tilt_window` queda en `exp₃` o en `exp₂` (lectura de 40, sin gate).
4. **El consumidor tampoco permite saltear el umbral (PROBADO, Lean).** `ScaleCB.Ready` junto con `Budget` obliga a
   `(log L)^56 ≥ c·g·A²/δ`, sin pasar por `η`, `T` ni `choose_width`. Afinar `choose_width` no quita las dos
   exponenciales de `(gA²/δ)` a `n`.

En una frase: `exp₄` es necesario **para la `η` que se le pasa hoy**, y es una pérdida **de cómo se elige `η`**.

## 1. Dónde aparece cada exponencial

| Paso | Línea | Qué pide | ¿Evitable? |
|---|---|---|---|
| `n → L = log n` | notación | una exponencial | No, con estas escalas |
| `L → log L` | Part003:616–622; Part008:1032–1046 | `tol/s ≈ A(log L)^{−56}` (`56 = 80 − 24`) contra `η` | No con `tol` y `senders` fijos (`tilt_forces`) |
| `log_power_large 56` | Part003:994 | `log L ≥ max(6A/η, 1)` en vez de `(log L)^56 ≥ 6A/η` | Sí, pero es una potencia (`tilt_suffices`) |
| `η = y/(4A)`, `y = δ/(200(e^T+g))` | Part009:1800–1802 | `1/η` lineal en `e^T`, `g`, `1/δ` | `e^T`: sí, recorte 02. `g/δ`: no (`ready_forces`) |
| `δ = ξ'/(100(m+1))` | Part009:1134–1136 | `1/δ` lineal en `m/ξ'` | No: `Budget` trae `mδ ≤ ξ'/100` (Part009:1124) |
| `m, g = 2^{j+1}`, `j ≍ (H/l)·log(D/ε)` | Part008:417–425; Part013:252, 397 | exponencial en `1/l` | **Sí** (40): alcanza `j ≍ H·log(D/(lε))` |
| `1/ξ`, `1/l` | `Flat03` | exponencial en `D/σ` | **Sí** (40, `Todo40`) |

Las dos primeras filas son las que cuestan dos niveles para siempre. Las dos últimas son las que hacen `2 + 2 = 4`.

## 2. La cuenta

**Equivalencia (`tilt_iff`).** Sean `s > 0` y `tol ≥ 0`. Si `|h − s/2| ≤ 3·tol`, entonces `|2h/s − 1| = 2|h − s/2|/s
≤ 6·tol/s`. El valor `h = s/2 + 3·tol` está permitido y da la igualdad. Luego la conclusión vale en `L` si y sólo si
`6·tol ≤ η·s`.

**Necesidad (`tilt_forces`, `threshold_lower`).** Hipótesis: `A ≥ 1`, `η > 0`, `L ≥ max(A, e)` y `L/(log L)^24 ≥ 2`.
- Como `A ≤ L`, vale `log(AL) ≤ 2 log L`, y entonces `tol ≥ AL/(2 log L)^80`.
- Como `L/(log L)^24 ≥ 2`, vale `s ≤ 2L/(log L)^24` (`senders_high`).
- De `6·tol ≤ η·s` sale `6A/η ≤ 2^81·(log L)^56`, es decir `log L ≥ (6A/η)^{1/56}/2,73`.

Si la conclusión vale para todo `L ≥ L₀`, entonces `L₀ > L₁` para todo `L₁` que cumpla las hipótesis y
`2^81(log L₁)^56 < 6A/η`. La cota sirve cuando `(6A/η)^{1/56}/2,73 > max(log A, 565)`. Con `1/η` de altura 2 en `C` y
`A ≍ C`, eso pasa para todo `C` grande.

**Suficiencia (`tilt_suffices`).** Si `A ≥ 1`, `L > 1` y `(log L)^56 ≥ 6A/η`, la conclusión vale. Es la prueba de
Part008:1038–1046 sin el filtro. Las dos cotas difieren en un factor 2,73 sobre `log L`.

**Las dos llamadas.** Part009:1845 usa la `η` de `choose_width`. Part013:28 usa `ρ` y repite la conclusión literal como
el campo `Envelope.tilt`. Lo anterior se aplica a las dos.

**El consumidor (`ready_forces_raw`, `ready_forces`).** `Ready.params` (Part009:1876) vale para todo `J` con
`|J| ≤ 2AL` y toda `h : J → ℕ` dentro de la ventana. Hipótesis: `A ≥ 1`, `L ≥ 1`, `tol ≥ 1`, `s > 0` y
`Budget A ξ δ L m u ⌊αL⌋` en el mismo `L`.
- Se toman `|J| = ⌊2AL⌋ ≥ AL` y `h_j = s/2 + ⌊3·tol⌋` (entero, porque `s` es par), con `⌊3·tol⌋ ≥ 2·tol`.
- Entonces `width ≥ Σ|2h_j/s − 1| ≥ 4AL·tol/s`.
- El campo `Parameters.moment` (Part009:950) dice `e^{δL/100}·e^{g·width} ≤ e^{δL/50}`, o sea `g·width ≤ δL/100`.
- Queda `400·g·A·tol ≤ δ·s`. Con las escalas de arriba, `400·g·A²/δ ≤ 2^81·(log L)^56`.
- `Budget` trae `δ ≤ ξ/100` y `mδ ≤ ξ/100`. Así también `40000·g·max(1,m)·A²/ξ ≤ 2^81·(log L)^56`
  (`ready_forces_xi`; ahí `ξ` es el argumento de `Budget`, que en `Post.parameters` vale `ξ/8`).

Con `L ≥ max(A, e^565)` se cumplen `tol ≥ 1` y `L/(log L)^24 ≥ 2`: en `x = log L = 565` valen `x > 80·log(2x)` y
`x > 24·log x + log 2`, y las dos diferencias crecen con `x`. Este último punto es cuenta en papel, no está en Lean.

## 3. Qué dice esto sobre `exp₄`

- **Con las constantes de 02 + 03:** `1/η`, `1/ρ`, `g` y `1/δ` son de altura 2 (tabla de 16, lectura). Por §2, tanto
  `tilt_window` como `Ready` piden entonces `n ≥ exp₄`. Ninguna prueba nueva de esos dos enunciados lo evita.
- **Con 40:** la altura de `g`, `m` y `1/δ` baja a 1 (`Prior40`) o a 0 (`Todo40`), y `tilt_window` pasa a `exp₃` o
  `exp₂` sin tocar su enunciado. Por eso la frase «la arquitectura necesita `exp₄` en `tilt_window`» no se sostiene.
- **Piso relativo a `ξ`:** `ready_forces_xi` da `n ≥ exp₂(c(A²/ξ)^{1/56})` para todo `g ≥ 1` y todo `m`. Si `1/ξ` es
  exponencial (altura 1), `Ready` con `Budget` no baja de `exp₃`. Para llegar a `exp₂` hace falta `1/ξ` polinomial,
  que es lo que hace `Todo40`.
- **Alternativa ya conocida:** el recorte de 01 cambia `tol` (`80 → b`). Eso cambia la interfaz, así que no contradice
  la cota. Es la otra salida, y según 40 deja de hacer falta para la altura.

## Qué queda probado

- **PROBADO (Lean, `rc 0`, sólo `propext`, `Classical.choice` y `Quot.sound`):** los siete lemas de §2, con las
  hipótesis escritas ahí. Las constantes 6, 400, 40000 y `2^81` son absolutas.
- **REFUTADO:** que un Chernoff, una unión más cuidadosa u otra prueba del mismo enunciado baje la altura de
  `tilt_window` para `η` dada. Es la consecuencia directa de `threshold_lower`.

## Qué no

- **PARCIAL:** las alturas. `1/η` de altura 2 es lectura de 16; que baje es lectura de 40, cuyo Lean no tiene gate y yo
  no recompilé. Leí en la fuente las líneas de la tabla de §1, salvo la fila de `1/ξ`, que tomo de 16 y 40.
- **No probado:** que la `h` real de la construcción llegue al extremo de la ventana en muchos `j`. La cota es sobre la
  interfaz, que cuantifica sobre toda `h`. Con una hipótesis sobre `Σ_j |2h_j/s − 1|` el umbral podría ser otro.
- **No probado:** nada sobre `N(C)`, sobre `F(n)` ni sobre pruebas de #82 que no pasen por `Ready`.

## Primer paso que falla o falta

Ningún paso de §2 falla. Para que «`tilt_window` no necesita `exp₄`» sea más que lectura falta el gate de
`_gate40/Todo40.lean` y una versión con umbral explícito de `Post.parameters`.

## Siguiente paso concreto

1. En el gate de 40, verificar la altura de `1/η` y `1/ρ` en `Post.parameters`: es lo único que decide el `4`.
2. No gastar esfuerzo en reprobar `tilt_window`: su umbral en `η` ya es óptimo salvo constantes y una potencia fija. En
   `choose_width` sólo sobra `e^T`, que 02 ya vuelve polinomial; la dependencia en `gA²/δ` no se puede quitar.
3. Si se quiere bajar más que `exp₂`, hay que cambiar `tol/s`, es decir la familia `Scale`. Es el punto abierto de 39.

## Reproducir

`bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate61/Nec61.lean`

Salida (`_gate61/Nec61.log`):

```
'Nec61.tilt_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nec61.tilt_forces' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nec61.ready_forces_raw' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nec61.ready_forces' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nec61.threshold_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nec61.ready_forces_xi' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nec61.tilt_suffices' depends on axioms: [propext, Classical.choice, Quot.sound]
rc 0
```

`_gate61/Nec61.lean`, completo (la entrega es este archivo; la carpeta es copia de trabajo):

```lean
import Conjectures.Erdos.P82.Part013

namespace Nec61
open Real Bounty.Regular82 Bounty.Regular82.Scale

/-- Umbral exacto de la conclusión de `tilt_window` en un `L` dado. -/
theorem tilt_iff {A η L : ℝ} (hs : 0 < (senders L : ℝ)) (ht : 0 ≤ tol A L) :
    (∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ η) ↔ 6 * tol A L ≤ η * senders L := by
  constructor
  · intro H
    have h := H ((senders L : ℝ)/2 + 3 * tol A L) (by
      rw [add_sub_cancel_left, abs_of_nonneg (by positivity)])
    rw [show 2 * (((senders L : ℝ)/2 + 3 * tol A L) / (senders L : ℝ)) - 1
      = 6 * tol A L / senders L by field_simp; ring, abs_of_nonneg (by positivity)] at h
    exact (div_le_iff₀ hs).mp h
  · intro H h hh
    refine (CBS.tilt_angle hs hh).trans ((div_le_iff₀ hs).mpr ?_)
    linarith

/-- Paso de escalas común: `c·tol ≤ e·senders` obliga a una potencia 56 de `log L`. -/
theorem scale_forces {A c e L : ℝ} (hA : 1 ≤ A) (hc : 0 ≤ c) (he : 0 ≤ e) (hAL : A ≤ L)
    (hL : exp 1 ≤ L) (hr : 2 ≤ raw L 24) (H : c * tol A L ≤ e * senders L) :
    c * A ≤ e * (2 ^ 81 * log L ^ 56) := by
  have hL0 : 0 < L := (exp_pos 1).trans_le hL
  have hA0 : 0 < A := by linarith
  have hx : 1 ≤ log L := (le_log_iff_exp_le hL0).mpr hL
  have hx0 : 0 < log L := by linarith
  have hla : log A ≤ log L := log_le_log hA0 hAL
  have hla0 : 0 ≤ log A := log_nonneg hA
  have hm : log (A * L) = log A + log L := log_mul hA0.ne' hL0.ne'
  have hy : 0 < log (A * L) := by linarith
  have h80 : log (A * L) ^ 80 ≤ (2 * log L) ^ 80 :=
    pow_le_pow_left₀ hy.le (by linarith) 80
  have ht : A * L / (2 * log L) ^ 80 ≤ tol A L := by
    unfold tol
    exact div_le_div_of_nonneg_left (by positivity) (by positivity) h80
  have h1 : c * (A * L / (2 * log L) ^ 80) ≤ e * (2 * raw L 24) :=
    (mul_le_mul_of_nonneg_left ht hc).trans
      (H.trans (mul_le_mul_of_nonneg_left (senders_high hr) he))
  have h2 := mul_le_mul_of_nonneg_right h1
    (show 0 ≤ (2 * log L) ^ 80 / L by positivity)
  have e1 : c * (A * L / (2 * log L) ^ 80) * ((2 * log L) ^ 80 / L) = c * A := by
    field_simp
  have e2 : e * (2 * raw L 24) * ((2 * log L) ^ 80 / L) = e * (2 ^ 81 * log L ^ 56) := by
    unfold raw
    rw [mul_pow]
    field_simp
  rwa [e1, e2] at h2

/-- La conclusión de `tilt_window` en `L` obliga a `log L ≥ c (A/η)^{1/56}`. -/
theorem tilt_forces {A η L : ℝ} (hA : 1 ≤ A) (hη : 0 < η) (hAL : A ≤ L)
    (hL : exp 1 ≤ L) (hr : 2 ≤ raw L 24)
    (H : ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ η) :
    6 * A / η ≤ 2 ^ 81 * log L ^ 56 := by
  have hs : 0 < (senders L : ℝ) := by linarith [senders_low L]
  have hL0 : 0 < L := (exp_pos 1).trans_le hL
  have hy : 0 ≤ log (A * L) :=
    log_nonneg (by nlinarith [add_one_le_exp (1:ℝ)])
  have ht : 0 ≤ tol A L := by unfold tol; positivity
  rw [div_le_iff₀ hη]
  have := scale_forces hA (by norm_num) hη.le hAL hL hr ((tilt_iff hs ht).mp H)
  linarith

/-- El consumidor `Ready.params`, sin pasar por `η` ni por `choose_width`. -/
theorem ready_forces_raw {A δ α B W η₀ L : ℝ} {g v N : ℕ} (hA : 1 ≤ A) (hL : 1 ≤ L)
    (R : ScaleCB.Ready A δ α B W η₀ L g v N) {ξ : ℝ} {m u : ℕ}
    (hb : Support82.Budget A ξ δ L m u ⌊α * L⌋₊) (ht : 1 ≤ tol A L)
    (hs : 0 < (senders L : ℝ)) :
    400 * g * A * tol A L ≤ δ * senders L := by
  have hA0 : 0 < A := by linarith
  have hL0 : 0 < L := by linarith
  have hAL1 : 1 ≤ A * L := by nlinarith
  obtain ⟨r, hr⟩ := senders_even L
  have hr' : (senders L : ℝ) = r + r := by exact_mod_cast hr
  let c : ℕ := ⌊3 * tol A L⌋₊
  have hc1 : (c : ℝ) ≤ 3 * tol A L := Nat.floor_le (by linarith)
  have hc2 : 2 * tol A L ≤ c := by
    have := Nat.lt_floor_add_one (3 * tol A L)
    change _ < (c : ℝ) + 1 at this
    linarith
  let k : ℕ := ⌊2 * A * L⌋₊
  have hk1 : (k : ℝ) ≤ 2 * A * L := Nat.floor_le (by positivity)
  have hk2 : A * L ≤ k := by
    have := Nat.lt_floor_add_one (2 * A * L)
    change _ < (k : ℝ) + 1 at this
    linarith
  have hp := (R.params (J := Fin k) (d := 0) (b := 0) (fun _ => r + c) hb
    (by simpa using hk1) (by simp; positivity) (by norm_num) (by
      intro _
      push_cast
      rw [hr', show ((r:ℝ) + c - (r + r)/2) = c by ring, abs_of_nonneg (by positivity)]
      exact hc1)).2.moment
  have hq : |2 * (((r + c : ℕ) : ℝ) / senders L) - 1| = 2 * c / senders L := by
    rw [show 2 * (((r + c : ℕ) : ℝ) / senders L) - 1 = 2 * c / senders L by
      push_cast; field_simp; rw [hr']; ring, abs_of_nonneg (by positivity)]
  have hw : (k : ℝ) * (2 * c / senders L) ≤
      Arc.width (ScaleCB.tilt L (fun _ : Fin k => r + c)) (Arc.innerRadius L) := by
    unfold Arc.width ScaleCB.tilt
    simp only [hq, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    exact le_add_of_nonneg_right (sqrt_nonneg _)
  rw [← exp_nat_mul, ← exp_add, exp_le_exp] at hp
  have h1 : (A * L) * (2 * (2 * tol A L) / senders L) ≤ (k:ℝ) * (2 * c / senders L) := by
    gcongr
  have h2 := mul_le_mul_of_nonneg_left (h1.trans hw) (Nat.cast_nonneg (α := ℝ) g)
  have h3 : (g:ℝ) * ((A * L) * (2 * (2 * tol A L) / senders L)) ≤ δ * L / 100 := by
    linarith
  have h4 : (g:ℝ) * ((A * L) * (2 * (2 * tol A L) / senders L))
      = (4 * g * A * tol A L) * L / senders L := by ring
  rw [h4, div_le_iff₀ hs] at h3
  have h5 : (400 * g * A * tol A L) * L ≤ (δ * senders L) * L := by linarith
  exact le_of_mul_le_mul_right h5 hL0

/-- Con escalas: `log L ≥ c (g A²/δ)^{1/56}`. -/
theorem ready_forces {A δ α B W η₀ L : ℝ} {g v N : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ)
    (hAL : A ≤ L) (hL : exp 1 ≤ L) (hr : 2 ≤ raw L 24) (ht : 1 ≤ tol A L)
    (R : ScaleCB.Ready A δ α B W η₀ L g v N) {ξ : ℝ} {m u : ℕ}
    (hb : Support82.Budget A ξ δ L m u ⌊α * L⌋₊) :
    400 * g * A ^ 2 / δ ≤ 2 ^ 81 * log L ^ 56 := by
  have hs : 0 < (senders L : ℝ) := by linarith [senders_low L]
  have h := ready_forces_raw hA (by linarith) R hb ht hs
  rw [div_le_iff₀ hδ]
  have := scale_forces (c := 400 * g * A) hA (by positivity) hδ.le hAL hL hr h
  linarith

/-- Dirección contraria, puntual: es la prueba de `tilt_window` sin el filtro. -/
theorem tilt_suffices {A η L : ℝ} (hA : 1 ≤ A) (hη : 0 < η) (hL : 1 < L)
    (H : 6 * A / η ≤ log L ^ 56) :
    ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ η := by
  intro h hh
  have hL0 : 0 < L := by linarith
  have he : 0 < log L := log_pos hL
  have hs : 0 < (senders L : ℝ) :=
    lt_of_lt_of_le (by unfold raw; positivity) (senders_low L)
  refine (CBS.tilt_angle hs hh).trans ((div_le_iff₀ hs).mpr ?_)
  calc
    _ ≤ (6*A) * raw L 80 := by linarith only [tol_le hA hL0 he]
    _ ≤ (log L ^ 56 * η) * raw L 80 :=
      mul_le_mul_of_nonneg_right ((div_le_iff₀ hη).mp H) (by unfold raw; positivity)
    _ = η * raw L 24 := by unfold raw; field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (senders_low L) hη.le

set_option maxRecDepth 8000 in
/-- Todo umbral `L₀` válido para la interfaz de `tilt_window` queda por encima de `L₁`. -/
theorem threshold_lower {A η L₀ L₁ : ℝ} (hA : 1 ≤ A) (hη : 0 < η)
    (H : ∀ L : ℝ, L₀ ≤ L → ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ η)
    (hAL : A ≤ L₁) (hL : exp 1 ≤ L₁) (hr : 2 ≤ raw L₁ 24)
    (h1 : 2 ^ 81 * log L₁ ^ 56 < 6 * A / η) : L₁ < L₀ := by
  by_contra h
  have h2 := tilt_forces hA hη hAL hL hr (H L₁ (not_lt.mp h))
  exact lt_irrefl _ (h1.trans_le h2)

/-- Lo mismo sólo con `ξ` y `m`: `Budget` ya trae `δ ≤ ξ/100` y `mδ ≤ ξ/100`. -/
theorem ready_forces_xi {A δ α B W η₀ L : ℝ} {g v N : ℕ} (hA : 1 ≤ A)
    (hAL : A ≤ L) (hL : exp 1 ≤ L) (hr : 2 ≤ raw L 24) (ht : 1 ≤ tol A L)
    (R : ScaleCB.Ready A δ α B W η₀ L g v N) {ξ : ℝ} {m u : ℕ}
    (hb : Support82.Budget A ξ δ L m u ⌊α * L⌋₊) :
    40000 * g * max 1 (m:ℝ) * A ^ 2 / ξ ≤ 2 ^ 81 * log L ^ 56 := by
  have hδ := hb.δpos
  have hξ := hb.ξpos
  have hm : max 1 (m:ℝ) * δ ≤ ξ / 100 := by
    rcases max_cases 1 (m:ℝ) with ⟨h, _⟩ | ⟨h, _⟩ <;> rw [h]
    · linarith [hb.δsmall]
    · exact hb.moment
  refine le_trans ?_ (ready_forces hA hδ hAL hL hr ht R hb)
  rw [div_le_div_iff₀ hξ hδ]
  have := mul_le_mul_of_nonneg_left hm (show 0 ≤ 40000 * (g:ℝ) * A ^ 2 by positivity)
  linarith

end Nec61
#print axioms Nec61.tilt_iff
#print axioms Nec61.tilt_forces
#print axioms Nec61.ready_forces_raw
#print axioms Nec61.ready_forces
#print axioms Nec61.threshold_lower
#print axioms Nec61.ready_forces_xi
#print axioms Nec61.tilt_suffices
```

ESTADO: PARCIAL — probado en Lean que de `η` a `n` hacen falta dos exponenciales, `log L ≍ (A/η)^{1/56}`, y que `Ready` obliga a lo mismo con `gA²/δ`; el `exp₄` sale además de que `1/η` tenga altura 2, y eso es una pérdida según el recorte de 40, que es lectura sin gate.
