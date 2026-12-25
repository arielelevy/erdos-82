import Conjectures.Erdos.P82.Part036

/-! Umbral explícito para `CBS.tilt_window` (Part008:1032). -/
set_option maxRecDepth 8000
namespace Umbral49
open Filter Real Bounty.Regular82 Bounty.Regular82.Scale Bounty.Regular82.CBS
noncomputable section

/-- Umbral en `L`. -/
def L0 (A η : ℝ) : ℝ := exp ((6*A/η) ^ ((1:ℝ)/56))
/-- Umbral en `n`, con `L = log n`. -/
def N0 (A η : ℝ) : ℕ := ⌈exp (L0 A η)⌉₊

/-- La conclusión de `tilt_window`, copiada. -/
def Concl (A η L : ℝ) : Prop :=
  ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
    |2 * (h / (senders L : ℝ)) - 1| ≤ η

/-- Forma puntual: todo `L ≥ L0 A η` sirve. -/
theorem tilt_window_real {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) {L : ℝ} (h0 : L0 A η ≤ L) :
    ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ η := by
  intro h hh
  have hA' := zero_lt_one.trans_le hA
  have hq : 0 < 6*A/η := by positivity
  have hL : 0 < L := (exp_pos _).trans_le h0
  have hr : (6*A/η) ^ ((1:ℝ)/56) ≤ log L := (Real.le_log_iff_exp_le hL).mpr h0
  have hr0 : 0 < (6*A/η) ^ ((1:ℝ)/56) := rpow_pos_of_pos hq _
  have he : 0 < log L := hr0.trans_le hr
  have hp : 6*A/η ≤ log L ^ 56 := by
    calc 6*A/η = ((6*A/η) ^ ((1:ℝ)/56)) ^ 56 := by
          rw [← Real.rpow_natCast, ← Real.rpow_mul hq.le]; norm_num
      _ ≤ _ := pow_le_pow_left₀ hr0.le hr 56
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by unfold raw; positivity) (senders_low L)
  refine (tilt_angle ht hh).trans ((div_le_iff₀ ht).mpr ?_)
  calc
    _ ≤ (6*A) * raw L 80 := by linarith only [tol_le hA hL he]
    _ ≤ (log L ^ 56 * η) * raw L 80 :=
      mul_le_mul_of_nonneg_right ((div_le_iff₀ hη).mp hp) (by unfold raw; positivity)
    _ = η * raw L 24 := by unfold raw; field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (senders_low L) hη.le

/-- Versión en `L` real, con la forma pedida. -/
theorem tilt_window_explicit_L {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) :
    ∃ L₀ : ℝ, L₀ ≤ exp ((6*A/η) ^ ((1:ℝ)/56)) ∧ ∀ L : ℝ, L₀ ≤ L →
      ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
        |2 * (h / (senders L : ℝ)) - 1| ≤ η :=
  ⟨L0 A η, le_rfl, fun _ hL => tilt_window_real hA hη hL⟩

/-- Versión en `n` natural, con `L = log n`. -/
theorem tilt_window_explicit {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) :
    ∃ N₀ : ℕ, N₀ ≤ ⌈exp (exp ((6*A/η) ^ ((1:ℝ)/56)))⌉₊ ∧ ∀ n : ℕ, N₀ ≤ n →
      ∀ h : ℝ, |h - (senders (log n) : ℝ)/2| ≤ 3 * tol A (log n) →
        |2 * (h / (senders (log n) : ℝ)) - 1| ≤ η := by
  refine ⟨N0 A η, le_rfl, fun n hn => tilt_window_real hA hη ?_⟩
  have h1 : exp (L0 A η) ≤ (n:ℝ) := (Nat.le_ceil _).trans (by exact_mod_cast hn)
  exact (Real.le_log_iff_exp_le ((exp_pos _).trans_le h1)).mpr h1

/-- Recupera el enunciado original. -/
theorem tilt_window_again {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) :
    ∀ᶠ L : ℝ in atTop, ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ η :=
  (eventually_ge_atTop (L0 A η)).mono fun _ hL => tilt_window_real hA hη hL

/-- Altura: si `6A/η ≤ exp₂ X`, el umbral en `n` es a lo sumo `⌈exp₄ X⌉`. -/
theorem N0_le_exp4 {A η X : ℝ} (hA : 1 ≤ A) (hη : 0 < η) (hX : 6*A/η ≤ exp (exp X)) :
    N0 A η ≤ ⌈exp (exp (exp (exp X)))⌉₊ := by
  have hA' := zero_lt_one.trans_le hA
  have hq : 0 < 6*A/η := by positivity
  apply Nat.ceil_mono
  unfold L0
  apply exp_le_exp.mpr
  apply exp_le_exp.mpr
  calc _ ≤ (exp (exp X)) ^ ((1:ℝ)/56) := rpow_le_rpow hq.le hX (by norm_num)
    _ ≤ (exp (exp X)) ^ (1:ℝ) :=
      rpow_le_rpow_of_exponent_le (Real.one_le_exp (exp_pos X).le) (by norm_num)
    _ = _ := rpow_one _

/-- Necesidad: la conclusión obliga a `3A ≤ 2^80 · η · (log L)^56`. -/
theorem tilt_window_forces {A η L : ℝ} (hA : 1 ≤ A) (hAL : A ≤ L) (hL : 1 < L)
    (hs : 2 ≤ raw L 24) (hc : Concl A η L) :
    3*A ≤ 2^80 * η * log L ^ 56 := by
  have hA' := zero_lt_one.trans_le hA
  have hL' : 0 < L := by linarith
  have he : 0 < log L := Real.log_pos hL
  have hea : 0 ≤ log A := Real.log_nonneg hA
  have hle : log (A*L) ≤ 2 * log L := by
    rw [Real.log_mul hA'.ne' hL'.ne']
    linarith [Real.log_le_log hA' hAL]
  have hpos : 0 < log (A*L) := by
    rw [Real.log_mul hA'.ne' hL'.ne']; linarith
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by linarith) (senders_low L)
  have hup : (senders L : ℝ) ≤ 2 * raw L 24 := by
    have := Nat.ceil_lt_add_one (show 0 ≤ raw L 24 / 2 by linarith)
    unfold senders; push_cast; linarith
  have htol : 0 < tol A L := by unfold tol; positivity
  have h1 := hc ((senders L : ℝ)/2 + 3 * tol A L)
    (by rw [add_sub_cancel_left, abs_of_pos (by positivity)])
  rw [show 2 * (((senders L : ℝ)/2 + 3 * tol A L) / (senders L : ℝ)) - 1
    = 6 * tol A L / (senders L : ℝ) by field_simp; ring,
    abs_of_pos (by positivity), div_le_iff₀ ht] at h1
  have hη : 0 < η := by
    by_contra hn
    nlinarith [mul_nonneg (neg_nonneg.mpr (not_lt.mp hn)) ht.le]
  have h2 : 6 * tol A L ≤ η * (2 * raw L 24) := h1.trans (mul_le_mul_of_nonneg_left hup hη.le)
  have h3 : A * L / (2 * log L)^80 ≤ tol A L := by
    unfold tol
    exact div_le_div_of_nonneg_left (by positivity) (by positivity)
      (pow_le_pow_left₀ hpos.le hle 80)
  have h4 : 6 * (A * L / (2 * log L)^80) ≤ η * (2 * (L / log L ^ 24)) := by
    unfold raw at h2; linarith
  have h5 := mul_le_mul_of_nonneg_right h4 (show 0 ≤ 2^80 * log L ^ 80 / (2*L) by positivity)
  have e1 : 6 * (A * L / (2 * log L)^80) * (2^80 * log L ^ 80 / (2*L)) = 3*A := by
    rw [mul_pow]; field_simp; ring
  have e2 : η * (2 * (L / log L ^ 24)) * (2^80 * log L ^ 80 / (2*L)) = 2^80 * η * log L^56 := by
    field_simp
  rwa [e1, e2] at h5

/-- Cota inferior del umbral: por debajo de `exp ((3A/(2^80 η))^{1/56})` la conclusión falla. -/
theorem tilt_window_fails {A η L : ℝ} (hA : 1 ≤ A) (hη : 0 < η) (hAL : A ≤ L) (hL : 1 < L)
    (hs : 2 ≤ raw L 24) (hlt : L < exp ((3*A/(2^80*η)) ^ ((1:ℝ)/56))) : ¬ Concl A η L := by
  intro hc
  have hA' := zero_lt_one.trans_le hA
  have hf := tilt_window_forces hA hAL hL hs hc
  have hq : 0 < 3*A/(2^80*η) := by positivity
  have he : 0 < log L := Real.log_pos hL
  have hl : log L < (3*A/(2^80*η)) ^ ((1:ℝ)/56) :=
    (Real.log_lt_iff_lt_exp (by linarith)).mpr hlt
  have hp : log L ^ 56 < 3*A/(2^80*η) := by
    calc _ < ((3*A/(2^80*η)) ^ ((1:ℝ)/56)) ^ 56 := pow_lt_pow_left₀ hl he.le (by norm_num)
      _ = _ := by rw [← Real.rpow_natCast, ← Real.rpow_mul hq.le]; norm_num
  rw [lt_div_iff₀ (by positivity)] at hp
  linarith

end
end Umbral49

#print axioms Umbral49.tilt_window_explicit_L
#print axioms Umbral49.tilt_window_explicit
#print axioms Umbral49.tilt_window_again
#print axioms Umbral49.N0_le_exp4
#print axioms Umbral49.tilt_window_forces
#print axioms Umbral49.tilt_window_fails
