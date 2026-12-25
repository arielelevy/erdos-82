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
