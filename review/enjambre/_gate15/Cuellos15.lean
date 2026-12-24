import Conjectures.Erdos.P82.Part013
open Real Bounty.Regular82 Bounty.Regular82.Scale

/-- La conclusión de `prior_density` (no sólo su prueba) obliga a `(log L)^4 ≥ 8·2^(d+1)·a/δ`. -/
theorem prior_density_forzosa {δ a L : ℝ} {d : ℕ} (hδ : 0 < δ) (hL : 0 < L) (hl : 0 < log L)
    (h : ∀ K : ℝ, 0 < K → K ≤ exp (a*L/(log L)^4) → (2:ℝ)^(d+1)*log K ≤ δ*L/8) :
    8*(2:ℝ)^(d+1)*a/δ ≤ (log L)^4 := by
  have h1 := h _ (exp_pos _) le_rfl
  rw [log_exp, ← mul_div_assoc, div_le_iff₀ (by positivity)] at h1
  rw [div_le_iff₀ hδ]
  refine le_of_mul_le_mul_right ?_ hL
  linarith only [h1]

/-- La conclusión de `sender_log_small` obliga a `(log L)^23 ≥ C/ε`. -/
theorem sender_log_forzosa {C ε L : ℝ} (hC : 0 ≤ C) (hε : 0 < ε) (hL : 0 < L) (hl : 0 < log L)
    (h : (senders L : ℝ) * (C * log L) ≤ ε * L) : C/ε ≤ (log L)^23 := by
  have h1 := (mul_le_mul_of_nonneg_right (senders_low L) (by positivity : 0 ≤ C * log L)).trans h
  have h2 : raw L 24 * (C * log L) = L * C / log L ^ 23 := by unfold raw; field_simp
  rw [h2, div_le_iff₀ (by positivity)] at h1
  rw [div_le_iff₀ hε]
  refine le_of_mul_le_mul_right ?_ hL
  linarith only [h1]

#print axioms prior_density_forzosa
#print axioms sender_log_forzosa
