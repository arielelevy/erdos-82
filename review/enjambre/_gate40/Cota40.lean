import Conjectures.Erdos.P82.Part013
open Real

/-- Con cualquier escala `K ≤ exp(a*L/w)`, la conclusión de `prior_density` equivale a `w ≥ 8*2^N*a/δ`. -/
theorem escala_iff {a δ L w : ℝ} {N : ℕ} (hδ : 0 < δ) (hL : 0 < L) (hw : 0 < w) :
    (∀ K : ℝ, 0 < K → K ≤ exp (a*L/w) → (2:ℝ)^N*log K ≤ δ*L/8) ↔ 8*(2:ℝ)^N*a/δ ≤ w := by
  have key : (2:ℝ)^N*(a*L/w) ≤ δ*L/8 ↔ 8*(2:ℝ)^N*a/δ ≤ w := by
    rw [← mul_div_assoc, div_le_iff₀ hw, div_le_iff₀ hδ]
    constructor
    · intro h
      refine le_of_mul_le_mul_right ?_ hL
      linarith only [h]
    · intro h
      linarith only [mul_le_mul_of_nonneg_right h hL.le]
  rw [← key]
  constructor
  · intro h
    simpa only [log_exp] using h _ (exp_pos _) le_rfl
  · intro h K hK hK'
    exact (mul_le_mul_of_nonneg_left ((log_le_iff_le_exp hK).mpr hK') (by positivity)).trans h

/-- Cota inferior: si un sesgo `b ≥ 1 - 2 l log 2` y `(1+b^g)^n ≤ exp(ε n)`, entonces `g ≥ log(1/(2ε))/(3l)`. -/
theorem orden_minimo {l ε b : ℝ} {n g : ℕ} (hn : 0 < n) (hl : 0 < l) (hl' : l ≤ 1/4)
    (hε : 0 < ε) (hε' : ε ≤ 1) (hb : 1 - 2*l*log 2 ≤ b)
    (h : (1+b^g)^n ≤ exp (ε*n)) : log (1/(2*ε)) / (3*l) ≤ g := by
  have h2 : log 2 < 0.6931471808 := log_two_lt_d9
  have h20 : 0 < log 2 := log_pos (by norm_num)
  have hll : l * log 2 ≤ l * 0.6931471808 := mul_le_mul_of_nonneg_left h2.le hl.le
  have hb0 : 0 < b := by nlinarith
  have h1 : 1 + b^g ≤ exp ε := by
    rw [mul_comm, exp_nat_mul] at h
    exact le_of_pow_le_pow_left₀ hn.ne' (exp_pos _).le h
  have h3 : exp ε ≤ 1 + 2*ε := by
    have := abs_exp_sub_one_le (x := ε) (by rw [abs_of_pos hε]; exact hε')
    rw [abs_of_pos hε] at this
    linarith [le_abs_self (exp ε - 1)]
  have h4 : g * log b ≤ log (2*ε) := by
    rw [← log_pow]
    exact log_le_log (by positivity) (by linarith)
  have h5 : -(3*l) ≤ log b := by
    have h6 := one_sub_inv_le_log_of_pos hb0
    refine le_trans ?_ h6
    have : b⁻¹ ≤ 1 + 3*l := by
      rw [inv_le_iff_one_le_mul₀ hb0]
      nlinarith
    linarith
  rw [div_le_iff₀ (by positivity), one_div, log_inv]
  nlinarith [mul_le_mul_of_nonneg_left h5 (Nat.cast_nonneg (α := ℝ) g)]
#print axioms escala_iff
#print axioms orden_minimo
