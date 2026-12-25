import Conjectures.Erdos.P82.Part036
/-! Gate 168: enlace de las hipótesis de Obst39 con los lemas de Howe y lema en prosa del informe 39. -/
namespace Gate168
open Real Bounty.Regular82 Bounty.Regular82.Scale

/-- Hipótesis de (O1) y (O3), obtenidas de los lemas reales con `s = senders L`. -/
theorem link_O1 {A δ : ℝ} (hδ : 0 < δ) (u : ℕ) : ∀ᶠ L : ℝ in Filter.atTop,
    (δ+16*A) * L * log L ≤ (senders L : ℝ) * log L ^ 27 ∧
    (senders L : ℝ) * (((u+1:ℕ):ℝ) * log L) ≤ δ/200 * L := by
  filter_upwards [CBS.many_regular (δ+16*A),
    CBS.sender_log_small (Nat.cast_nonneg (u+1)) (show 0 < δ/200 by positivity)] with L h1 h2
  exact ⟨h1 (senders L) (by omega), h2⟩

theorem link_O3 {A : ℝ} (hA : 1 ≤ A) : ∀ᶠ L : ℝ in Filter.atTop,
    2*A*L * (1 + tol A L) ≤ (senders L : ℝ)^2 := by
  filter_upwards [Filter.eventually_gt_atTop (0:ℝ),
    tendsto_log_atTop.eventually (Filter.eventually_gt_atTop 0),
    (raw_tendsto 80).eventually (Filter.eventually_ge_atTop 1),
    log_power_large 32 (by decide) (4*A^2)] with L h1 h2 h3 h4
  exact count_tolerance hA h1 h2 h3 h4 le_rfl

/-- Constante 3200 de (O1). -/
theorem const_O1 {A L s δ X : ℝ} (hA : 0 ≤ A) (hL : 0 < L) (he : 0 < log L) (hX : 0 ≤ X)
    (hδ : 0 < δ) (hmany : (δ+16*A) * L * log L ≤ s * log L ^ 27)
    (hpat : s * (X * log L) ≤ δ/200 * L) : 3200 * A * X ≤ δ * log L ^ 25 := by
  have h1 : (δ+16*A) * L * log L * X ≤ s * log L ^ 27 * X := mul_le_mul_of_nonneg_right hmany hX
  have h2 : s * (X * log L) * log L ^ 26 ≤ δ/200 * L * log L ^ 26 :=
    mul_le_mul_of_nonneg_right hpat (by positivity)
  have h3 : ((δ+16*A) * X) * (L * log L) ≤ (δ/200 * log L ^ 25) * (L * log L) := by
    linear_combination h1 + h2
  have h4 := le_of_mul_le_mul_right h3 (by positivity)
  have : 0 ≤ δ * X := by positivity
  linarith only [h4, this]

set_option maxRecDepth 8000 in
/-- El lema en prosa del informe 39, primera desigualdad, sin denominadores. -/
theorem prose {A L s k δ X : ℝ} (hA : 1 ≤ A) (hL : 1 < L) (hs : 0 ≤ s) (hX : 0 ≤ X)
    (hk : A*L/2 ≤ k) (hcount : k * (1 + tol A L) ≤ s^2)
    (hpat : s * (X * log L) ≤ δ/200 * L) :
    20000 * A^2 * X^2 * log L ^ 2 ≤ δ^2 * log (A*L) ^ 80 := by
  have hA0 : 0 < A := by linarith
  have hL0 : 0 < L := by linarith
  have he : 0 < log L := Real.log_pos hL
  have hAL : 1 < A*L := by nlinarith
  have hg : 0 < log (A*L) := Real.log_pos hAL
  have hp : 0 < log (A*L)^80 := by positivity
  have ht : 0 ≤ tol A L := by unfold tol; positivity
  have hk0 : 0 ≤ k := le_trans (by positivity) hk
  have h0 : 0 ≤ s * (X * log L) := by positivity
  have h1 : A*L/2 * tol A L ≤ s^2 := by
    have := mul_le_mul_of_nonneg_right hk ht
    nlinarith only [this, hcount, hk0]
  have h2 : (A*L/2 * tol A L) * (X * log L)^2 ≤ (δ/200*L)^2 := by
    calc _ ≤ s^2 * (X*log L)^2 := mul_le_mul_of_nonneg_right h1 (by positivity)
      _ = (s*(X*log L))^2 := by ring
      _ ≤ _ := pow_le_pow_left₀ h0 hpat 2
  have h3 : tol A L * log (A*L)^80 = A*L := by unfold tol; field_simp
  have h4 := mul_le_mul_of_nonneg_right h2 hp.le
  have h5 : (20000 * A^2 * X^2 * log L ^ 2) * (L^2/40000) ≤
      (δ^2 * log (A*L) ^ 80) * (L^2/40000) := by
    calc _ = (A*L/2 * (A*L)) * (X*log L)^2 := by ring
      _ = (A*L/2 * (tol A L * log (A*L)^80)) * (X*log L)^2 := by rw [h3]
      _ = (A*L/2 * tol A L) * (X * log L)^2 * log (A*L)^80 := by ring
      _ ≤ _ := h4
      _ = _ := by ring
  exact le_of_mul_le_mul_right h5 (by positivity)

set_option maxRecDepth 8000 in
/-- La segunda parte («en particular») con la hipótesis que falta: `A ≤ L`. -/
theorem prose_fixed {A L s k δ X : ℝ} (hA : 1 ≤ A) (hL : 1 < L) (hAL : A ≤ L) (hs : 0 ≤ s)
    (hX : 0 ≤ X) (hk : A*L/2 ≤ k) (hcount : k * (1 + tol A L) ≤ s^2)
    (hpat : s * (X * log L) ≤ δ/200 * L) :
    20000 * A^2 * X^2 ≤ δ^2 * 2^80 * log L ^ 78 := by
  have h := prose hA hL hs hX hk hcount hpat
  have hA0 : 0 < A := by linarith
  have hL0 : 0 < L := by linarith
  have he : 0 < log L := Real.log_pos hL
  have h1 : log (A*L) ≤ 2 * log L := by
    rw [Real.log_mul hA0.ne' hL0.ne']
    linarith [Real.log_le_log hA0 hAL]
  have h0 : 0 ≤ log (A*L) := Real.log_nonneg (by nlinarith)
  have h2 := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ h0 h1 80) (sq_nonneg δ)
  have h3 : (20000 * A^2 * X^2) * log L ^ 2 ≤ (δ^2 * 2^80 * log L ^ 78) * log L ^ 2 := by
    calc _ ≤ _ := h
      _ ≤ _ := h2
      _ = _ := by ring
  exact le_of_mul_le_mul_right h3 (by positivity)

set_option maxRecDepth 8000 in
/-- Sin `A ≤ L` la segunda parte no vale punto a punto: con `A = e`, para todo `X ≥ 0` y `δ > 0`
hay `L ∈ (1,2)` (y `s`, `k`) con las dos hipótesis. -/
theorem prose_pointwise_false (δ X : ℝ) (hδ : 0 < δ) (hX : 0 ≤ X) :
    ∃ L s k : ℝ, 1 < L ∧ L < 2 ∧ 0 ≤ s ∧ exp 1 * L / 2 ≤ k ∧
      k * (1 + tol (exp 1) L) ≤ s^2 ∧ s * (X * log L) ≤ δ/200 * L := by
  let t := min (1/2) (δ/(200*(10*(X+1))))
  have ht : 0 < t := by
    apply lt_min (by norm_num); positivity
  have ht1 : t ≤ 1/2 := min_le_left _ _
  have ht2 : t * (200*(10*(X+1))) ≤ δ := (le_div_iff₀ (by positivity)).mp (min_le_right _ _)
  have e3 : exp 1 < 3 := by linarith [Real.exp_one_lt_d9]
  have e0 := Real.exp_pos 1
  have hlog : log (1+t) ≤ t := by linarith [Real.log_le_sub_one_of_pos (show 0 < 1+t by linarith)]
  have hlog0 : 0 < log (1+t) := Real.log_pos (by linarith)
  refine ⟨1+t, 10, exp 1*(1+t)/2, by linarith, by linarith, by norm_num, le_rfl, ?_, ?_⟩
  · have h1 : exp 1*(1+t) ≤ 9/2 := by nlinarith
    have h2 : tol (exp 1) (1+t) ≤ 9/2 := by
      unfold tol
      refine (div_le_self (by positivity) (one_le_pow₀ ?_)).trans h1
      rw [Real.log_mul e0.ne' (by linarith), Real.log_exp]; linarith
    have h3 : 0 ≤ tol (exp 1) (1+t) := by
      unfold tol
      have : 0 ≤ log (exp 1*(1+t)) := by
        rw [Real.log_mul e0.ne' (by linarith), Real.log_exp]; linarith
      positivity
    have h4 : 0 ≤ exp 1*(1+t)/2 := by positivity
    nlinarith
  · have : X * log (1+t) ≤ X * t := mul_le_mul_of_nonneg_left hlog hX
    nlinarith

/-- El corte `w` SÍ tiene un techo sublineal: `cutoff A L ≤ A·L/(10 log^325)`. -/
theorem cutoff_ceiling {A L w : ℝ} (h0 : 0 ≤ A*L / (10*log (A*L)^325))
    (h : 20*(64*w+1) ≤ ((CBS.cutoff A L / 2 : ℕ):ℝ)) :
    2560*w ≤ A*L / (10*log (A*L)^325) := by
  have h1 : ((CBS.cutoff A L / 2 : ℕ):ℝ) ≤ (CBS.cutoff A L : ℝ)/2 := Nat.cast_div_le
  have h2 : (CBS.cutoff A L : ℝ) ≤ A*L / (10*log (A*L)^325) := Nat.floor_le h0
  linarith
end Gate168
#print axioms Gate168.link_O1
#print axioms Gate168.link_O3
#print axioms Gate168.const_O1
#print axioms Gate168.prose
#print axioms Gate168.prose_fixed
#print axioms Gate168.prose_pointwise_false
#print axioms Gate168.cutoff_ceiling
