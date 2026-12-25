import Conjectures.Erdos.P82.Part036
-- Encargo 57. Umbrales explícitos de la cadena choose_sparse → choose_budget → choose_width → parameter_window.
-- `choose_sparse_log`, `tilt_umbral` y el cuerpo de `choose_width` siguen a `_gate15/Cadena15.lean`.
set_option maxRecDepth 8000
set_option maxHeartbeats 4000000
namespace Bounty.Regular82.Umbral57
noncomputable section
open Finset Filter Real Scale CBS Arc Support82 Spectrum ScaleCB
open scoped Classical

@[irreducible] def peso (A δ : ℝ) : ℝ := (1 + 4000*A/δ)^(40000:ℕ)
/-- El testigo logarítmico. -/
def alfa (A δ : ℝ) : ℝ := δ / (20000 * log (1 + 4000*A/δ))
def grado (A ξ : ℝ) : ℕ := ⌈(12 * A + 2 * ξ) / ξ⌉₊
def ancho (A δ : ℝ) (g : ℕ) : ℝ := δ^2 / (320000 * A * (peso A δ + g)^2)

/-- Umbral en `L` de `choose_budget`. El segundo término es `2/α`, el único que depende del testigo. -/
def LBudget (A ξ δ : ℝ) : ℝ :=
  max (max 1 (40000 / δ * log (1 + 4000*A/δ)))
    (max (20000 * (2*A+1) / ξ^2) (exp 1 * (2*A+1)^(grado A ξ) + 1))
def NBudget (A ξ δ : ℝ) : ℕ := ⌈exp (LBudget A ξ δ)⌉₊

def cte (p : ℕ) : ℝ := (2*(p:ℝ))^p
/-- Umbral en `L` de `gap_window`; depende del testigo por `ancho`. -/
def LGap (A δ : ℝ) (g v : ℕ) : ℝ :=
  max (max (exp 1) (max ((130/δ * cte 27)^2) ((64/ancho A δ g * cte 27)^2)))
    (max ((20*(2*1300+2) * cte (27+325))^2) ((20*(2*(10*(v:ℝ))+2) * cte (1+325))^2))
/-- Umbral en `L` de `tilt_window`; depende del testigo por `peso`. -/
def LTilt (A δ : ℝ) (g : ℕ) : ℝ := exp ((4800 * A^2 * (peso A δ + g) / δ)^((1:ℝ)/56))
def LVentana (A δ : ℝ) (g v : ℕ) : ℝ := max (LGap A δ g v) (LTilt A δ g)
def NCadena (A ξ δ : ℝ) (g v : ℕ) : ℕ := ⌈exp (max (LBudget A ξ δ) (LVentana A δ g v))⌉₊

theorem peso_pos {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) : 0 < peso A δ := by
  unfold peso; positivity
theorem log_pos' {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) : 0 < log (1 + 4000*A/δ) :=
  log_pos (by have : 0 < 4000*A/δ := by positivity
              linarith)
theorem alfa_pos {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) : 0 < alfa A δ := by
  have := log_pos' hA hδ
  unfold alfa; positivity
theorem ancho_pos {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) (g : ℕ) : 0 < ancho A δ g := by
  have := peso_pos hA hδ
  unfold ancho; positivity

theorem alfa_log {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) :
    alfa A δ * log (1 + 4000*A/δ) = δ / 20000 := by
  have h := log_pos' hA hδ
  unfold alfa
  generalize log (1 + 4000*A/δ) = l at h
  field_simp
theorem alfa_dos {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) :
    alfa A δ * (40000 / δ * log (1 + 4000*A/δ)) = 2 := by
  rw [mul_left_comm, alfa_log hA hδ]; field_simp; norm_num
theorem dos_alfa {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) :
    2*δ/alfa A δ = 40000 * log (1 + 4000*A/δ) := by
  rw [div_eq_iff (alfa_pos hA hδ).ne']
  linear_combination (-40000) * alfa_log hA hδ
theorem exp_mil {x : ℝ} (hx : 0 < x) (k : ℕ) : exp ((k:ℝ) * log x) = x^k := by
  rw [exp_nat_mul, exp_log hx]
theorem exp_alfa {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) : exp (2*δ/alfa A δ) = peso A δ := by
  have h := exp_mil (show 0 < 1 + 4000*A/δ by positivity) 40000
  rw [Nat.cast_ofNat] at h
  rw [dos_alfa hA hδ, h]
  unfold peso
  with_reducible rfl

theorem sparse {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) (L : ℝ) (hL : 0 ≤ L) :
    ∃ d : ℝ, 0 ≤ d ∧
      2 * A * L * exp (-d) + 10 * (⌊alfa A δ * L⌋₊ : ℝ) * d ≤ δ * L / 1000 := by
  have hx : 0 < 4000*A/δ := by positivity
  have hx1 : 0 < 1 + 4000*A/δ := by linarith
  have hd := log_pos' hA hδ
  have hα := alfa_pos hA hδ
  refine ⟨log (1 + 4000*A/δ), hd.le, ?_⟩
  have hdec : exp (-log (1 + 4000*A/δ)) ≤ δ / (4000*A) := by
    rw [exp_neg, exp_log hx1, show δ/(4000*A) = (4000*A/δ)⁻¹ by field_simp]
    exact inv_anti₀ hx (by linarith)
  calc
    _ ≤ 2 * A * L * (δ / (4000*A)) + 10 * (alfa A δ * L) * log (1 + 4000*A/δ) := by
      gcongr
      exact Nat.floor_le (by positivity)
    _ = _ := by
      have he : alfa A δ * log (1 + 4000*A/δ) = δ / 20000 :=
        alfa_log hA hδ
      have he' : A * (δ / (4000*A)) = δ / 4000 := by field_simp
      linear_combination 10 * L * he + 2 * L * he'

/-- `choose_budget` con `α`, `u` y umbral explícitos, en `L`. -/
theorem budget_L {A ξ δ L : ℝ} {m : ℕ} (hA : 0 < A) (hξ : 0 < ξ) (hδ : 0 < δ)
    (hd : δ ≤ ξ / 100) (hg : m * δ ≤ ξ / 100) (hu : LBudget A ξ δ ≤ L) :
    Budget A ξ δ L m (grado A ξ) ⌊alfa A δ * L⌋₊ := by
  unfold LBudget at hu
  obtain ⟨h12, h34⟩ := max_le_iff.mp hu
  obtain ⟨h1, h2⟩ := max_le_iff.mp h12
  obtain ⟨h3, h4⟩ := max_le_iff.mp h34
  have hL : 0 < L := by linarith
  have hα := alfa_pos hA hδ
  have hl := log_pos' hA hδ
  refine ⟨hA, hξ, hδ, hd, hg, (div_le_iff₀ hξ).mp (Nat.le_ceil _), h1,
    Nat.le_floor ?_, sparse hA hδ L hL.le, ?_, ?_⟩
  · push_cast
    have : alfa A δ * (40000 / δ * log (1 + 4000*A/δ)) = 2 := alfa_dos hA hδ
    rw [← this]
    exact mul_le_mul_of_nonneg_left h2 hα.le
  · have hq := quadratic_le_exp_of_nonneg (show 0 ≤ ξ*L/100 by positivity)
    have h5 : 20000 * (2*A+1) ≤ L * ξ^2 := (div_le_iff₀ (by positivity)).mp h3
    have h6 := mul_le_mul_of_nonneg_right h5 hL.le
    have h7 : 0 ≤ ξ*L/100 := by positivity
    nlinarith
  · calc
      _ ≤ exp 1 * ((2 * A + 1) * L)^(grado A ξ) + L^(grado A ξ) := by
        exact add_le_add (mul_le_mul_of_nonneg_left (pow_le_pow_left₀
          (by positivity) (by linarith only [h1]) _) (exp_pos _).le) (one_le_pow₀ h1)
      _ = (exp 1 * (2 * A + 1)^(grado A ξ) + 1) * L^(grado A ξ) := by rw [mul_pow]; ring
      _ ≤ L * L^(grado A ξ) := mul_le_mul_of_nonneg_right h4 (pow_nonneg hL.le _)
      _ = _ := (pow_succ' L _).symm

theorem le_log_of_ceil {U : ℝ} {n : ℕ} (hn : ⌈exp U⌉₊ ≤ n) : U ≤ log n := by
  have h := Nat.ceil_le.mp hn
  exact (le_log_iff_exp_le ((exp_pos U).trans_le h)).mpr h

/-- **Primer `∀ᶠ` que depende del testigo**, con `N₀ = NBudget A ξ δ`. -/
theorem budget_N {A ξ δ : ℝ} {m : ℕ} (hA : 0 < A) (hξ : 0 < ξ) (hδ : 0 < δ)
    (hd : δ ≤ ξ / 100) (hg : m * δ ≤ ξ / 100) :
    ∀ n : ℕ, NBudget A ξ δ ≤ n →
      Budget A ξ δ (log n) m (grado A ξ) ⌊alfa A δ * log n⌋₊ :=
  fun _ hn => budget_L hA hξ hδ hd hg (le_log_of_ceil hn)

/-- El término `2/α` es forzoso: el campo `cutoff` de `Budget` lo implica. -/
theorem budget_forced {A ξ δ L : ℝ} {m u : ℕ} (hA : 0 < A) (hδ : 0 < δ)
    (h : Budget A ξ δ L m u ⌊alfa A δ * L⌋₊) : 40000 / δ * log (1 + 4000*A/δ) ≤ L := by
  have hα := alfa_pos hA hδ
  have hl := log_pos' hA hδ
  have h2 : (2:ℝ) ≤ alfa A δ * L :=
    (by exact_mod_cast h.cutoff : (2:ℝ) ≤ (⌊alfa A δ * L⌋₊:ℝ)).trans
      (Nat.floor_le (mul_nonneg hα.le (zero_le_one.trans h.large)))
  have he : alfa A δ * (40000 / δ * log (1 + 4000*A/δ)) = 2 := alfa_dos hA hδ
  rw [← he] at h2
  exact le_of_mul_le_mul_left h2 hα

theorem logpow {X y : ℝ} {p : ℕ} (hX : 0 ≤ X) (hp : p ≠ 0) (hy : 1 ≤ y)
    (h : (X * cte p)^2 ≤ y) : X * (log y)^p ≤ y := by
  have hy0 : 0 < y := by linarith
  have hp' : 0 < (p:ℝ) := by exact_mod_cast Nat.pos_of_ne_zero hp
  have h1 := log_le_rpow_div hy0.le (show 0 < 1/(2*(p:ℝ)) by positivity)
  have h2 : (log y)^p ≤ cte p * √y := by
    refine (pow_le_pow_left₀ (log_nonneg hy) h1 p).trans (le_of_eq ?_)
    rw [div_pow, ← rpow_natCast (y ^ (1/(2*(p:ℝ)))) p, ← rpow_mul hy0.le,
      show 1/(2*(p:ℝ))*(p:ℝ) = 1/2 by field_simp, ← sqrt_eq_rpow, cte, one_div, inv_pow,
      div_inv_eq_mul, mul_comm]
  have h3 : X * cte p ≤ √y := le_sqrt_of_sq_le h
  calc
    _ ≤ X * (cte p * √y) := mul_le_mul_of_nonneg_left h2 hX
    _ = (X * cte p) * √y := by ring
    _ ≤ √y * √y := mul_le_mul_of_nonneg_right h3 (sqrt_nonneg _)
    _ = y := mul_self_sqrt hy0.le

theorem dominates {C σ L : ℝ} {p : ℕ} (hC : 0 ≤ C) (hσ : 0 < σ) (hp : p ≠ 0) (hL : 1 ≤ L)
    (h : (C/σ * cte p)^2 ≤ L) : C * (log L)^p ≤ σ * L := by
  have := logpow (div_nonneg hC hσ.le) hp hL h
  rwa [div_mul_eq_mul_div, div_le_iff₀ hσ, mul_comm L] at this

theorem half_cut {A C L : ℝ} {p : ℕ} (hA : 1 ≤ A) (hC : 0 ≤ C) (hL : exp 1 ≤ L)
    (h : (20*(2*C+2) * cte (p+325))^2 ≤ L) :
    C * (log L)^p ≤ ((cutoff A L / 2 : ℕ):ℝ) := by
  have hL0 : 0 < L := (exp_pos 1).trans_le hL
  have hL1 : 1 ≤ L := (one_le_exp zero_le_one).trans hL
  have he : 1 ≤ log L := (le_log_iff_exp_le hL0).mpr hL
  have hAL : L ≤ A*L := le_mul_of_one_le_left hL0.le hA
  have h0 := logpow (y := A*L) (show 0 ≤ 20*(2*C+2) by positivity)
    (show p+325 ≠ 0 by omega) (hL1.trans hAL) (h.trans hAL)
  have he' := log_le_log hL0 hAL
  have hlp : 0 < log (A*L) := by linarith
  have hz : (log L)^p ≤ (log (A*L))^p := pow_le_pow_left₀ (by linarith) he' _
  have h1 : 1 ≤ (log L)^p := one_le_pow₀ he
  have h2 : 2 * ((2*C+2) * log (A * L) ^ p) ≤ A * L / (10 * log (A * L) ^ 325) := by
    rw [le_div_iff₀ (by positivity)]
    rw [pow_add] at h0
    linarith only [h0]
  have h3 : A * L / (10 * log (A * L) ^ 325) < (cutoff A L : ℝ) + 1 := Nat.lt_floor_add_one _
  have h' : (cutoff A L:ℝ) ≤ 2*((cutoff A L / 2 : ℕ):ℝ) + 1 := by
    exact_mod_cast (show cutoff A L ≤ 2 * (cutoff A L / 2) + 1 by omega)
  have h4 := mul_le_mul_of_nonneg_left hz hC
  nlinarith

/-- `gap_window` con umbral explícito. -/
theorem gap_L {A δ L : ℝ} {g v : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ) (hu : LGap A δ g v ≤ L) :
    20 ≤ δ*L ∧ 2 * (innerRadius L + 1) ≤ δ*L ∧ innerRadius L ≤ ancho A δ g*L ∧
      20 * (innerRadius L + 1) ≤ ((cutoff A L / 2 : ℕ):ℝ) ∧
      L^v ≤ exp (((cutoff A L / 2 : ℕ):ℝ) / 10) := by
  unfold LGap at hu
  obtain ⟨ha, hb⟩ := max_le_iff.mp hu
  obtain ⟨h0, hc⟩ := max_le_iff.mp ha
  obtain ⟨k1, k2⟩ := max_le_iff.mp hc
  obtain ⟨k3, k4⟩ := max_le_iff.mp hb
  have hL : 0 < L := (exp_pos 1).trans_le h0
  have hL1 : 1 ≤ L := (one_le_exp zero_le_one).trans h0
  have he : 1 ≤ log L := (le_log_iff_exp_le hL).mpr h0
  have h1 := dominates (by norm_num) hδ (by norm_num) hL1 k1
  have h2 := dominates (by norm_num) (ancho_pos (zero_lt_one.trans_le hA) hδ g) (by norm_num) hL1 k2
  have h3 := half_cut hA (by norm_num) h0 k3
  have h4 := half_cut hA (show 0 ≤ 10*(v:ℝ) by positivity) h0 k4
  have hv := one_le_pow₀ (n := 27) he
  unfold innerRadius
  refine ⟨by linarith only [hv,h1], by linarith only [hv,h1], h2, by linarith only [hv,h3], ?_⟩
  rw [pow_one] at h4
  apply le_trans (show L^v = exp ((v:ℝ)*log L) by rw [exp_nat_mul, exp_log hL]).le
  rw [Real.exp_le_exp]
  linarith only [h4]

theorem raiz56 {X : ℝ} (hX : 0 ≤ X) : (X^((1:ℝ)/56))^56 = X := by
  rw [← rpow_natCast, ← rpow_mul hX]; norm_num

/-- `tilt_window` con umbral explícito. -/
theorem tilt_L {A δ L : ℝ} {g : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ) (hu : LTilt A δ g ≤ L) :
    ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ δ / (800 * A * (peso A δ + g)) := by
  intro h hh
  have hA' := zero_lt_one.trans_le hA
  have hp := peso_pos hA' hδ
  have hX : 0 < 4800 * A^2 * (peso A δ + g) / δ := by positivity
  have hL : 0 < L := (exp_pos _).trans_le hu
  have h1 := (le_log_iff_exp_le hL).mpr hu
  have hl : 0 < log L := (rpow_pos_of_pos hX _).trans_le h1
  have hu' : 4800 * A^2 * (peso A δ + g) / δ ≤ (log L)^56 := by
    exact (raiz56 hX.le).symm.le.trans (pow_le_pow_left₀ (rpow_nonneg hX.le _) h1 56)
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by unfold raw; positivity) (senders_low L)
  refine (tilt_angle ht hh).trans ((div_le_iff₀ ht).mpr ?_)
  have hη : 0 < δ / (800 * A * (peso A δ + g)) := by positivity
  have hk : 6*A ≤ log L ^ 56 * (δ / (800 * A * (peso A δ + g))) := by
    refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_right hu' hη.le)
    field_simp; ring
  calc
    _ ≤ (6*A) * raw L 80 := by linarith only [tol_le hA hL hl]
    _ ≤ (log L ^ 56 * (δ / (800 * A * (peso A δ + g)))) * raw L 80 :=
      mul_le_mul_of_nonneg_right hk (by unfold raw; positivity)
    _ = (δ / (800 * A * (peso A δ + g))) * raw L 24 := by unfold raw; field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (senders_low L) hη.le

/-- `choose_width` con `T = 2δ/α`, `σ` y `η` a la vista. -/
theorem width {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) (g : ℕ) {L k R w : ℝ}
    (hL : 0 ≤ L) (hk : 0 ≤ k) (hk' : k ≤ 2*A*L) (hr : R ≤ ancho A δ g*L)
    (hw : w ≤ k*(δ / (800 * A * (peso A δ + g)))) :
    2*(δ*L) ≤ ((⌊alfa A δ * L⌋₊ + 1 : ℕ):ℝ)*(2*δ/alfa A δ) ∧
    exp (2*δ/alfa A δ) * (w + √(k * (ancho A δ g * L))) ≤ δ*L/4 ∧
    (g:ℝ) * (w + √(k * R)) ≤ δ*L/200 := by
  have hα := alfa_pos hA hδ
  have hP := peso_pos hA hδ
  rw [exp_alfa hA hδ]
  let y := δ / (200 * (peso A δ + g))
  have hy : 0 < y := by unfold y; positivity
  have hσ := ancho_pos hA hδ g
  have h1 : w ≤ y*L/2 := by
    apply hw.trans
    apply (mul_le_mul_of_nonneg_right hk' (by positivity)).trans
    exact le_of_eq (by unfold y; field_simp; ring)
  have h2 : √(k * (ancho A δ g * L)) ≤ y*L/2 := by
    apply Real.sqrt_le_iff.mpr
    refine ⟨by positivity, (mul_le_mul_of_nonneg_right hk' (mul_nonneg hσ.le hL)).trans ?_⟩
    exact le_of_eq (by unfold ancho y; field_simp; ring)
  have hw' : w + √(k * (ancho A δ g * L)) ≤ y*L := by linarith only [h1,h2]
  have h3 : (peso A δ + g) * (y*L) = δ*L/200 := by unfold y; field_simp
  refine ⟨?_,?_,?_⟩
  · push_cast
    apply le_trans _ (mul_le_mul_of_nonneg_right (Nat.lt_floor_add_one (alfa A δ*L)).le
      (by positivity))
    exact le_of_eq (by field_simp)
  · apply (mul_le_mul_of_nonneg_left hw' hP.le).trans
    linarith only [h3, mul_nonneg (Nat.cast_nonneg (α := ℝ) g) (mul_nonneg hy.le hL),
      mul_nonneg hδ.le hL]
  · have he := add_le_add (le_refl w) (Real.sqrt_le_sqrt (mul_le_mul_of_nonneg_left hr hk))
    apply (mul_le_mul_of_nonneg_left (he.trans hw') (Nat.cast_nonneg g)).trans
    exact (mul_le_mul_of_nonneg_right (le_add_of_nonneg_left hP.le)
      (mul_nonneg hy.le hL)).trans_eq h3

/-- Conclusión de `Arc.parameter_window` (campo `params` de `Ready`), con todo explícito. -/
def Ventana (A δ L : ℝ) (g v : ℕ) : Prop :=
  ∀ {J : Type} [Fintype J] {ξ : ℝ} {m u d b : ℕ} (h : J → ℕ),
    Budget A ξ δ L m u ⌊alfa A δ*L⌋₊ →
    (Fintype.card J:ℝ) ≤ 2*A*L → (d:ℝ) ≤ L^v → b ≤ 3 →
    (∀ j, |(h j:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L) →
    innerRadius L ≤ ancho A δ g*L ∧
    Arc.Parameters (fun j => h j / (senders L:ℝ)) ⌊alfa A δ*L⌋₊ (cutoff A L / 2) g b d
      (peso A δ) (exp (-(δ*L))) (exp (δ*L/50)) (exp (-(δ*L)/2))
      (exp (δ*L/100)) (exp (δ*L/50)) (exp (-(innerRadius L))) (innerRadius L) (ancho A δ g*L)

theorem ventana_L {A δ L : ℝ} {g : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ) (hg : 1 ≤ g) (v : ℕ)
    (hu : LVentana A δ g v ≤ L) : Ventana A δ L g v := by
  have hA' := zero_lt_one.trans_le hA
  have htilt := tilt_L hA hδ ((le_max_right _ _).trans hu)
  have hgap := gap_L hA hδ ((le_max_left _ _).trans hu)
  intro J inst ξ m u d b h budget hk hd hb hh
  obtain ⟨hx,hxr,hrs,hs,hpoly⟩ := hgap
  have hw : ∑ j, |2 * (h j / (senders L:ℝ)) - 1| ≤
      (Fintype.card J:ℝ) * (δ / (800 * A * (peso A δ + g))) := by
    apply (Finset.sum_le_sum (fun j _ => htilt _ (hh j))).trans
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  obtain ⟨hr,hS,hR⟩ := width hA' hδ g budget.Lpos.le (Nat.cast_nonneg _) hk hrs hw
  have hcard : (countShort J ⌊alfa A δ*L⌋₊:ℝ) ≤ exp (δ * L / 1000) :=
    budget.short_count hk (show ⌊alfa A δ*L⌋₊ ≤ 10*⌊alfa A δ*L⌋₊ by omega)
  have hT : 0 ≤ 2*δ/alfa A δ := by have := alfa_pos hA' hδ; positivity
  rw [← exp_alfa hA' hδ]
  exact ⟨hrs, tune _ hx hT hr hb hS hR hg hxr hs (hd.trans hpoly) hcard le_rfl⟩

/-- **La cadena del testigo hasta `parameter_window`, con un solo `N₀` explícito.** -/
theorem cadena_N {A ξ δ : ℝ} {m g : ℕ} (hA : 1 ≤ A) (hξ : 0 < ξ) (hδ : 0 < δ)
    (hd : δ ≤ ξ / 100) (hm : m * δ ≤ ξ / 100) (hg : 1 ≤ g) (v : ℕ) :
    ∀ n : ℕ, NCadena A ξ δ g v ≤ n →
      Budget A ξ δ (log n) m (grado A ξ) ⌊alfa A δ * log n⌋₊ ∧ Ventana A δ (log n) g v := by
  intro n hn
  have h := le_log_of_ceil hn
  exact ⟨budget_L (zero_lt_one.trans_le hA) hξ hδ hd hm ((le_max_left _ _).trans h),
    ventana_L hA hδ hg v ((le_max_right _ _).trans h)⟩

/-- `Ready` completo: sólo quedan sin umbral los filtros que no reciben el testigo. -/
theorem ready_resto {A δ B : ℝ} {g : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ) (hB : 0 ≤ B) (hg : 0 < g)
    (v N : ℕ) : ∀ᶠ L : ℝ in atTop, LVentana A δ g v ≤ L →
      ScaleCB.Ready A δ (alfa A δ) B (2*δ/alfa A δ) (ancho A δ g) L g v N := by
  filter_upwards [sender_range g, demand_range hA, counts hA,
    total_uniform hA hδ hB g v N] with L ht hd hc herr hu
  refine ⟨hg, ht.1, ht.2, hd, hc, ?_, herr _ le_rfl⟩
  intro J inst ξ m u d b h hb hk hD hh hw
  rw [exp_alfa (zero_lt_one.trans_le hA) hδ]
  exact ventana_L hA hδ hg v hu h hb hk hD hh hw
end
#print axioms budget_N
#print axioms budget_forced
#print axioms cadena_N
#print axioms ready_resto
end Bounty.Regular82.Umbral57
