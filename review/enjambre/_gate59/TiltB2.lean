import Conjectures.Erdos.P82.Part036
/-! Gate 19 (24/12/2026). Variante local de `CBS.tilt_window` con exponente `b` libre y umbral explícito. -/
namespace Gate19
open Real Filter Bounty.Regular82 Bounty.Regular82.Scale
noncomputable section

/-- `tol` con `b` en lugar de 80. -/
def tolB (b : ℕ) (A L : ℝ) := A * L / (log (A * L)) ^ b

theorem tolB_eighty (A L : ℝ) : tolB 80 A L = tol A L := rfl

theorem tolB_le {A L : ℝ} (b : ℕ) (hA : 1 ≤ A) (hL : 0 < L) (he : 0 < log L) :
    tolB b A L ≤ A * raw L b := by
  have ha := lt_of_lt_of_le zero_lt_one hA
  have he' := Real.log_le_log hL (le_mul_of_one_le_left hL.le hA)
  unfold tolB raw
  rw [← mul_div_assoc]
  exact div_le_div_of_nonneg_left (by positivity) (by positivity) (pow_le_pow_left₀ he.le he' _)

/-- Umbral absoluto `L ≥ exp (exp 1)`: ni `A` ni `η` entran en él, sólo en `b`. -/
theorem tilt_window_b {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) (p : ℕ) (hp : log (6*A/η) ≤ p)
    {L : ℝ} (hL : exp (exp 1) ≤ L) (h : ℝ)
    (hh : |h - (senders L : ℝ)/2| ≤ 3 * tolB (24+p) A L) :
    |2 * (h / (senders L : ℝ)) - 1| ≤ η := by
  have hA' := zero_lt_one.trans_le hA
  have hL0 : 0 < L := (exp_pos _).trans_le hL
  have hl : exp 1 ≤ log L := (le_log_iff_exp_le hL0).mpr hL
  have he : 0 < log L := (exp_pos _).trans_le hl
  have hη' : 6*A/η ≤ log L ^ p := by
    calc
      _ = exp (log (6*A/η)) := (exp_log (by positivity)).symm
      _ ≤ exp ((p:ℝ) * 1) := exp_le_exp.mpr (by linarith)
      _ = exp 1 ^ p := exp_nat_mul 1 p
      _ ≤ _ := pow_le_pow_left₀ (exp_pos _).le hl _
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by unfold raw; positivity) (senders_low L)
  refine (CBS.tilt_angle ht hh).trans ((div_le_iff₀ ht).mpr ?_)
  calc
    _ ≤ (6*A) * raw L (24+p) := by linarith only [tolB_le (24+p) hA hL0 he]
    _ ≤ (log L ^ p * η) * raw L (24+p) :=
      mul_le_mul_of_nonneg_right ((div_le_iff₀ hη).mp hη') (by unfold raw; positivity)
    _ = η * raw L 24 := by unfold raw; rw [pow_add]; field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (senders_low L) hη.le

/-- La forma `∃ b (de A, η)`. -/
theorem tilt_window_exists {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) :
    ∃ b : ℕ, 24 ≤ b ∧ (b:ℝ) ≤ 25 + max 0 (log (6*A/η)) ∧
      ∀ L : ℝ, exp (exp 1) ≤ L → ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tolB b A L →
        |2 * (h / (senders L : ℝ)) - 1| ≤ η := by
  refine ⟨24 + ⌈max 0 (log (6*A/η))⌉₊, by omega, ?_, fun L hL h hh =>
    tilt_window_b hA hη _ ((le_max_right _ _).trans (Nat.le_ceil _)) hL h hh⟩
  push_cast
  linarith [Nat.ceil_lt_add_one (le_max_left 0 (log (6*A/η)))]

/-- `moment_window` con `b`: queda el umbral `senders L ≥ (32/η)²`, que no depende de `b`. -/
theorem moment_window_b {A : ℝ} (hA : 1 ≤ A) (R : ℝ) (p : ℕ)
    (hp : log (6*A/(exp (-R)/480)) ≤ p) (hp' : log (6*A/(1/2)) ≤ p)
    {L : ℝ} (hL : exp (exp 1) ≤ L) (hs : (32/(exp (-R)/480))^2 ≤ (senders L : ℝ)) (h : ℝ)
    (hh : |h - (senders L : ℝ)/2| ≤ 3 * tolB (24+p) A L) :
    1/4 ≤ h / (senders L : ℝ) ∧ h / (senders L : ℝ) ≤ 3/4 ∧
      240 * (|2 * (h / (senders L : ℝ)) - 1| + 32 / √(senders L : ℝ)) ≤ exp (-R) := by
  have hη : 0 < exp (-R)/480 := by positivity
  have h1 := tilt_window_b hA hη p hp hL h hh
  obtain ⟨hl,hu⟩ := abs_le.mp (tilt_window_b hA (by norm_num : (0:ℝ) < 1/2) p hp' hL h hh)
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by positivity) hs
  have h4 : 32/(exp (-R)/480) ≤ √(senders L : ℝ) := Real.le_sqrt_of_sq_le hs
  have h5 : 32 / √(senders L : ℝ) ≤ exp (-R)/480 := by
    rw [div_le_iff₀ (by positivity), mul_comm]
    exact (div_le_iff₀ hη).mp h4
  exact ⟨by linarith only [hl], by linarith only [hu], by linarith only [h5,h1]⟩

/-- Necesidad: la conclusión de `gap_window` que usa `σ` ya obliga a `L ≥ 64/σ`. -/
theorem gap_forces {σ L : ℝ} (hσ : 0 < σ) (he : 1 ≤ log L)
    (h : Arc.innerRadius L ≤ σ * L) : 64/σ ≤ L := by
  unfold Arc.innerRadius at h
  rw [div_le_iff₀ hσ]
  linarith [one_le_pow₀ (n := 27) he]

/-- Necesidad: la conclusión de `prior_density` obliga a `(log L)^4 ≥ 8·2^(d+1)·a/δ`. -/
theorem prior_forces {δ a L : ℝ} (d : ℕ) (hδ : 0 < δ) (hL : 0 < L) (he : 0 < log L)
    (h : ∀ K : ℝ, 0 < K → K ≤ exp (a*L/(log L)^4) → (2:ℝ)^(d+1)*log K ≤ δ*L/8) :
    8*(2:ℝ)^(d+1)*a/δ ≤ (log L)^4 := by
  have h' := h _ (exp_pos _) le_rfl
  rw [log_exp, ← mul_div_assoc, div_le_iff₀ (by positivity)] at h'
  rw [div_le_iff₀ hδ]
  apply le_of_mul_le_mul_right _ hL
  linarith

#print axioms gap_forces
#print axioms prior_forces
#print axioms tilt_window_exists
#print axioms moment_window_b
end
end Gate19

#print axioms Gate19.tilt_window_b
#print axioms Gate19.tolB_eighty
#check @Gate19.tilt_window_b
/-- Con exponente fijo 24 y cualquier `A ≥ 1`, la hipótesis se cumple en `h = senders/2`: no es vacua. -/
example (A L : ℝ) (b : ℕ) (hA : 1 ≤ A) (hL : 1 < L) :
    |(Bounty.Regular82.Scale.senders L : ℝ)/2 - (Bounty.Regular82.Scale.senders L : ℝ)/2| ≤ 3 * Gate19.tolB b A L := by
  have : 0 < Real.log (A*L) := Real.log_pos (by nlinarith)
  have h2 : 0 < A*L := by nlinarith
  unfold Gate19.tolB; simp only [sub_self, abs_zero]; positivity
