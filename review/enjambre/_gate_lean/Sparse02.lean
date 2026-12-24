import Conjectures.Erdos.P82.Part009

open Real

theorem choose_sparse_log {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) :
    ∃ α : ℝ, 0 < α ∧ exp (2*δ/α) = (1 + 4000*A/δ)^(40000:ℕ) ∧ ∀ L : ℝ, 0 ≤ L →
      ∃ d : ℝ, 0 ≤ d ∧ 2 * A * L * exp (-d) + 10 * (⌊α * L⌋₊ : ℝ) * d ≤ δ * L / 1000 := by
  have hx : 0 < 4000*A/δ := by positivity
  have hx1 : 0 < 1 + 4000*A/δ := by linarith
  let d := log (1 + 4000*A/δ)
  have hd : 0 < d := log_pos (by linarith)
  let α := δ / (20000 * d)
  have hα : 0 < α := by unfold α; positivity
  refine ⟨α, hα, ?_, fun L hL => ⟨d, hd.le, ?_⟩⟩
  · have h : 2*δ/α = (40000:ℕ) * d := by unfold α; push_cast; field_simp; ring
    rw [h, exp_nat_mul, exp_log hx1]
  · have hdec : exp (-d) ≤ δ / (4000*A) := by
      rw [exp_neg, exp_log hx1, show δ/(4000*A) = (4000*A/δ)⁻¹ by field_simp]
      exact inv_anti₀ hx (by linarith)
    calc
      _ ≤ 2 * A * L * (δ / (4000*A)) + 10 * (α * L) * d := by
        gcongr
        exact Nat.floor_le (by positivity)
      _ = _ := by
        have he : α * d = δ / 20000 := by unfold α; field_simp
        have he' : A * (δ / (4000*A)) = δ / 4000 := by field_simp
        linear_combination 10 * L * he + 2 * L * he'

theorem weight_forced {Q W X c : ℝ} {r : ℕ} (hQ : 1 ≤ Q) (hW : 0 ≤ W) (hc : 0 ≤ c)
    (h : exp (Q * W) / Q^(r+1) + c ≤ exp (-X/2)) : X/2 ≤ (r+1 : ℕ) * log Q := by
  have hQ0 : 0 < Q := by linarith
  have hp : 0 < Q^(r+1) := by positivity
  have h1 : 1 / Q^(r+1) ≤ exp (-X/2) := by
    have : 1 / Q^(r+1) ≤ exp (Q*W) / Q^(r+1) := by
      gcongr
      exact one_le_exp (by positivity)
    linarith
  have h2 : exp (X/2) ≤ Q^(r+1) := by
    rw [div_le_iff₀ hp] at h1
    have h3 : exp (X/2) * exp (-X/2) = 1 := by rw [← exp_add]; ring_nf; simp
    nlinarith [exp_pos (X/2), exp_pos (-X/2)]
  have h4 := log_le_log (exp_pos _) h2
  rw [log_exp, log_pow] at h4
  exact h4

#print axioms choose_sparse_log
#print axioms weight_forced
