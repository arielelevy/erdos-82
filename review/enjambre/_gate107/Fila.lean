import Conjectures.Erdos.P82.Part036
/-! Frente 107 (24/12/2026). `N₀` explícito para `CBS.sender_log_small` (Part008:945). -/
namespace Gate107
open Real Filter Bounty.Regular82 Bounty.Regular82.Scale

/-- Umbral en `L`: el de la prueba de Howe (`log L ≥ max (2C/ε) 1`) con `2` en lugar de `1`, y sin el
filtro no explícito `raw L 24 ≥ 2`. -/
noncomputable def L0 (C ε : ℝ) : ℝ := exp (max (2 * C / ε) 2)

/-- `senders L ≤ raw L 24 + 2` cuando `raw L 24 ≥ 0`. -/
theorem senders_le_add_two {L : ℝ} (h : 0 ≤ raw L 24) : (senders L : ℝ) ≤ raw L 24 + 2 := by
  unfold senders
  push_cast
  linarith only [h, Nat.ceil_lt_add_one (show 0 ≤ raw L 24 / 2 by linarith only [h])]

/-- `(9/5)·(log L)² ≤ L` para `L > 0` con `log L ≥ 0`. -/
theorem sq_log_le {L : ℝ} (hL : 0 < L) (ht : 0 ≤ log L) : 9/5 * log L ^ 2 ≤ L := by
  have e1 : log L / 2 ≤ exp (log L / 2 - 1) := by
    linarith only [Real.add_one_le_exp (log L / 2 - 1)]
  have e2 : exp (log L / 2) = exp 1 * exp (log L / 2 - 1) := by
    rw [← Real.exp_add]; ring_nf
  have e0 : (27/10:ℝ) ≤ exp 1 := by linarith only [Real.exp_one_gt_d9]
  have e3 : 27/20 * log L ≤ exp (log L / 2) := by
    rw [e2]
    have := mul_le_mul e0 e1 (by positivity) (exp_pos 1).le
    linarith only [this]
  have e4 : L = exp (log L / 2) * exp (log L / 2) := by
    rw [← Real.exp_add, add_halves, Real.exp_log hL]
  have e5 := mul_le_mul e3 e3 (by positivity) (exp_pos (log L / 2)).le
  rw [← e4] at e5
  nlinarith only [e5, sq_nonneg (log L)]

/-- **Versión con `N₀` explícito de `CBS.sender_log_small`**: misma conclusión, para todo `L ≥ L0 C ε`. -/
theorem sender_log_small_explicit {C ε : ℝ} (hC : 0 ≤ C) (hε : 0 < ε) :
    ∀ L : ℝ, L0 C ε ≤ L → (senders L : ℝ) * (C * log L) ≤ ε * L := by
  intro L hL
  have hL0 : 0 < L := (exp_pos _).trans_le hL
  have ht : max (2 * C / ε) 2 ≤ log L := by
    have := Real.log_le_log (exp_pos _) hL
    unfold L0 at this
    rwa [Real.log_exp] at this
  have ht2 : 2 ≤ log L := (le_max_right _ _).trans ht
  have h3 : 2 * C ≤ log L * ε := (div_le_iff₀ hε).mp ((le_max_left _ _).trans ht)
  have htp : 0 < log L := by linarith only [ht2]
  have hraw : 0 ≤ raw L 24 := by unfold raw; positivity
  have hsq := sq_log_le hL0 htp.le
  have h22 : (4:ℝ) ≤ log L ^ 22 :=
    calc (4:ℝ) ≤ 2 ^ 22 := by norm_num
      _ ≤ log L ^ 22 := pow_le_pow_left₀ (by norm_num) ht2 22
  -- primer término: `raw L 24 * (C log L) ≤ εL/8`
  have T1 : raw L 24 * (C * log L) ≤ ε * L / 8 := by
    unfold raw
    rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    have a1 : L * (C * log L) ≤ L * (log L * ε / 2 * log L) := by
      apply mul_le_mul_of_nonneg_left _ hL0.le
      apply mul_le_mul_of_nonneg_right _ htp.le
      linarith only [h3]
    have a2 := mul_le_mul_of_nonneg_left h22 (show 0 ≤ ε * L * log L ^ 2 / 8 by positivity)
    have a3 : ε * L / 8 * log L ^ 24 = ε * L * log L ^ 2 / 8 * log L ^ 22 := by ring
    have a4 : L * (log L * ε / 2 * log L) = ε * L * log L ^ 2 / 8 * 4 := by ring
    rw [a3]; rw [a4] at a1; exact a1.trans a2
  -- segundo término: `2·(C log L) ≤ (5/9)·εL`
  have T2 : 2 * (C * log L) ≤ ε * L * (5/9) := by
    have b1 : 2 * C * log L ≤ log L * ε * log L := mul_le_mul_of_nonneg_right h3 htp.le
    have b2 := mul_le_mul_of_nonneg_left hsq hε.le
    have b3 : ε * (9/5 * log L ^ 2) = 9/5 * (log L * ε * log L) := by ring
    rw [b3] at b2
    linarith only [b1, b2]
  have hCt : 0 ≤ C * log L := mul_nonneg hC htp.le
  calc (senders L : ℝ) * (C * log L)
      ≤ (raw L 24 + 2) * (C * log L) := mul_le_mul_of_nonneg_right (senders_le_add_two hraw) hCt
    _ = raw L 24 * (C * log L) + 2 * (C * log L) := by ring
    _ ≤ ε * L / 8 + ε * L * (5/9) := add_le_add T1 T2
    _ ≤ ε * L := by
        have : 0 ≤ ε * L := by positivity
        linarith only [this]

/-- Control: la forma explícita devuelve el `∀ᶠ` del original, con el mismo enunciado. -/
theorem original_from_explicit {C ε : ℝ} (hC : 0 ≤ C) (hε : 0 < ε) :
    ∀ᶠ L : ℝ in atTop, (senders L : ℝ) * (C * log L) ≤ ε * L :=
  (eventually_ge_atTop (L0 C ε)).mono (sender_log_small_explicit hC hε)

/-- Control de tipo: es literalmente el enunciado de `CBS.sender_log_small`. -/
example {C ε : ℝ} (hC : 0 ≤ C) (hε : 0 < ε) :
    ∀ᶠ L : ℝ in atTop, (senders L : ℝ) * (C * log L) ≤ ε * L := CBS.sender_log_small hC hε

/-- **Necesidad**: en un `L > 1` donde vale la conclusión, `C ≤ ε·(log L)^23`. O sea, el umbral
verdadero es `log L ≥ (C/ε)^{1/23}`: la prueba de Howe pide `2C/ε` donde basta su raíz 23, pero ninguna
prueba baja de esa raíz. -/
theorem necessity {C ε L : ℝ} (hC : 0 ≤ C) (hL : 1 < L)
    (h : (senders L : ℝ) * (C * log L) ≤ ε * L) : C ≤ ε * log L ^ 23 := by
  have hL0 : 0 < L := zero_lt_one.trans hL
  have ht : 0 < log L := Real.log_pos hL
  have h1 : raw L 24 * (C * log L) ≤ ε * L :=
    (mul_le_mul_of_nonneg_right (senders_low L) (mul_nonneg hC ht.le)).trans h
  have h2 : raw L 24 * (C * log L) = L * (C / log L ^ 23) := by
    unfold raw; field_simp
  rw [h2, mul_comm ε L] at h1
  have h4 := le_of_mul_le_mul_left h1 hL0
  exact (div_le_iff₀ (by positivity)).mp h4

end Gate107
#print axioms Gate107.sender_log_small_explicit
#print axioms Gate107.original_from_explicit
#print axioms Gate107.necessity
