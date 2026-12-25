import Conjectures.Erdos.P82.Part036

/-! Encargo 53. Umbral explícito para `CBS.many_regular` (Part008:1947). -/

namespace Umbral53
open Filter Real Bounty.Regular82 Bounty.Regular82.Scale Bounty.Regular82.CBS

/-- Umbral en `L`: una sola exponencial de `√(2C)`. -/
noncomputable def L₀ (C : ℝ) : ℝ := exp (max 128 (√(2 * C)))

/-- Umbral en el número de vértices `N`, con `L = log N`. -/
noncomputable def N₀ (C : ℝ) : ℕ := ⌈exp (L₀ C)⌉₊

theorem four_pow_lt {x : ℝ} (hx : 128 ≤ x) : 4 * x ^ 24 < exp x := by
  have h1 : x ≤ 128 * exp (x / 128 - 1) := by
    linarith only [add_one_le_exp (x / 128 - 1)]
  have h2 : (2:ℝ) ≤ exp (0.7) := by
    have h := Real.log_two_lt_d9
    rw [← Real.log_le_iff_le_exp (by norm_num)]
    linarith only [h]
  calc
    4 * x ^ 24 ≤ 4 * (128 * exp (x / 128 - 1)) ^ 24 := by gcongr
    _ = 2 ^ 170 * exp (24 * (x / 128 - 1)) := by
      rw [mul_pow, ← exp_nat_mul]; push_cast; ring
    _ ≤ exp (0.7) ^ 170 * exp (24 * (x / 128 - 1)) := by gcongr
    _ = exp (170 * 0.7 + 24 * (x / 128 - 1)) := by
      rw [← exp_nat_mul, ← exp_add]; push_cast; rfl
    _ < exp x := exp_lt_exp.mpr (by linarith only [hx])

theorem senders_ge_six {L : ℝ} (hL : 0 < L) (h : 128 ≤ log L) : 6 ≤ senders L := by
  have hp : 0 < log L ^ 24 := by positivity
  have h1 : 4 < raw L 24 := by
    unfold raw
    rw [lt_div_iff₀ hp]
    exact (four_pow_lt h).trans_eq (exp_log hL)
  have h2 : (4:ℝ) < senders L := h1.trans_le (senders_low L)
  have h3 : 4 < senders L := by exact_mod_cast h2
  unfold senders at h3 ⊢
  omega

/-- `many_regular` con umbral explícito en `L`. -/
theorem many_regular_explicit (C : ℝ) :
    ∀ L : ℝ, L₀ C ≤ L → ∀ n : ℕ, senders L ≤ n + 3 →
      C * L * log L ≤ n * log L ^ 27 := by
  intro L h n hn
  have hL : 0 < L := (exp_pos _).trans_le h
  have hlog : max 128 (√(2 * C)) ≤ log L := (le_log_iff_exp_le hL).mpr h
  have h128 : 128 ≤ log L := (le_max_left _ _).trans hlog
  have he : 0 < log L := by linarith only [h128]
  have hc : 2 * C ≤ log L ^ 2 := (Real.sqrt_le_left he.le).mp ((le_max_right _ _).trans hlog)
  have ht := senders_ge_six hL h128
  have hn' : senders L ≤ 2*n := by omega
  have hn'' : raw L 24 ≤ 2*(n:ℝ) := (senders_low L).trans (by exact_mod_cast hn')
  calc
    _ ≤ (log L ^ 2 / 2) * L * log L :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (by linarith only [hc]) hL.le) he.le
    _ = raw L 24 * (log L ^ 27 / 2) := by unfold raw; field_simp
    _ ≤ 2*(n:ℝ) * (log L ^ 27 / 2) := mul_le_mul_of_nonneg_right hn'' (by positivity)
    _ = _ := by ring

/-- La forma pedida, en el número de vértices `N`, con `L = log N`. -/
theorem many_regular_threshold (C : ℝ) :
    ∃ N₀ : ℕ, (N₀ : ℝ) ≤ exp (exp (max 128 (√(2 * C)))) + 1 ∧
      ∀ N : ℕ, N₀ ≤ N → ∀ n : ℕ, senders (log N) ≤ n + 3 →
        C * log N * log (log N) ≤ n * log (log N) ^ 27 := by
  refine ⟨N₀ C, (Nat.ceil_lt_add_one (exp_pos _).le).le, fun N hN => ?_⟩
  have h : exp (L₀ C) ≤ N := Nat.ceil_le.mp hN
  exact many_regular_explicit C _ ((le_log_iff_exp_le ((exp_pos _).trans_le h)).mpr h)

/-- Control: el enunciado con umbral recupera literalmente el original. -/
theorem many_regular_again (C : ℝ) :
    ∀ᶠ L : ℝ in atTop, ∀ n : ℕ, senders L ≤ n + 3 →
      C * L * log L ≤ n * log L ^ 27 :=
  (eventually_ge_atTop (L₀ C)).mono (many_regular_explicit C)

/-- La conclusión en un `L` con `log L ≥ 128` obliga a `C ≤ log² L`. -/
theorem necessary {C L : ℝ} (hL : 0 < L) (h : 128 ≤ log L)
    (H : ∀ n : ℕ, senders L ≤ n + 3 → C * L * log L ≤ n * log L ^ 27) :
    C ≤ log L ^ 2 := by
  have he : 0 < log L := by linarith only [h]
  have h6 := senders_ge_six hL h
  have hr : 0 ≤ raw L 24 / 2 := by unfold raw; positivity
  have hs : (senders L : ℝ) ≤ raw L 24 + 2 := by
    unfold senders
    push_cast
    linarith only [Nat.ceil_lt_add_one hr]
  have hn : ((senders L - 3 : ℕ) : ℝ) ≤ raw L 24 := by
    rw [Nat.cast_sub (by omega)]
    push_cast
    linarith only [hs]
  have h1 := (H (senders L - 3) (by omega)).trans
    (mul_le_mul_of_nonneg_right hn (by positivity : 0 ≤ log L ^ 27))
  have h2 : raw L 24 * log L ^ 27 = log L ^ 2 * (L * log L) := by unfold raw; field_simp
  rw [h2, mul_assoc] at h1
  exact le_of_mul_le_mul_right h1 (mul_pos hL he)

/-- Todo umbral válido `T ≥ exp 128` cumple `T ≥ exp √C`: la altura de `L₀` es exacta. -/
theorem threshold_sharp {C T : ℝ} (hT : exp 128 ≤ T)
    (H : ∀ L : ℝ, T ≤ L → ∀ n : ℕ, senders L ≤ n + 3 →
      C * L * log L ≤ n * log L ^ 27) : exp (√C) ≤ T := by
  have hp : 0 < T := (exp_pos _).trans_le hT
  have h : 128 ≤ log T := (le_log_iff_exp_le hp).mpr hT
  apply (le_log_iff_exp_le hp).mp
  exact (Real.sqrt_le_left (by linarith only [h])).mpr (necessary hp h (H T le_rfl))

end Umbral53

#print axioms Umbral53.many_regular_explicit
#print axioms Umbral53.many_regular_threshold
#print axioms Umbral53.many_regular_again
#print axioms Umbral53.threshold_sharp
