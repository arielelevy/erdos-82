import Conjectures.Erdos.P82.Part036
/-! Frente 51 (24/12/2026). Umbral explícito para `CBS.pattern_uniform` (Part008:1339). -/
namespace Gate51
open Real Filter Bounty.Regular82 Bounty.Regular82.Scale

/-- Umbral en `L`. -/
noncomputable def L0 (δ : ℝ) (C : ℕ) : ℝ := exp (max 120 ((400 * C / δ) ^ ((23:ℝ)⁻¹)))

/-- La conclusión de `pattern_uniform` en un `L` dado, copiada literalmente. -/
def Concl (δ : ℝ) (C : ℕ) (L : ℝ) : Prop :=
  ∀ v d n s : ℕ,
      (v:ℝ) ≤ exp (δ * L / 1000) → (d:ℝ) ≤ L ^ C → n ≤ senders L → s ≤ 3 →
      ((v * (d ^ n * v ^ s) : ℕ) : ℝ) ≤ exp (δ*L/100)

/-- Control: `Concl` es la conclusión del original. -/
theorem original {δ : ℝ} (hδ : 0 < δ) (C : ℕ) : ∀ᶠ L : ℝ in atTop, Concl δ C L :=
  CBS.pattern_uniform hδ C

/-- El `∀ᶠ` de `raw L 24 ≥ 2`, explícito: basta `log L ≥ 120`. -/
theorem raw_two {L : ℝ} (hL : 0 < L) (h : 120 ≤ log L) : 2 ≤ raw L 24 := by
  have hy : 0 < log L := by linarith
  have h1 : log (log L) ≤ log L / 120 - 1 + 7 * log 2 := by
    have h2 := Real.log_le_sub_one_of_pos (show 0 < log L / 120 by positivity)
    rw [Real.log_div hy.ne' (by norm_num)] at h2
    have h3 : log (120:ℝ) ≤ 7 * log 2 := by
      rw [show (7:ℝ) * log 2 = log ((2:ℝ)^7) by rw [Real.log_pow]; norm_num]
      exact Real.log_le_log (by norm_num) (by norm_num)
    linarith
  have h4 := Real.log_two_lt_d9
  unfold raw
  rw [le_div_iff₀ (by positivity)]
  rw [← Real.log_le_log_iff (by positivity) hL, Real.log_mul (by norm_num) (by positivity),
    Real.log_pow]
  push_cast
  linarith

/-- `sender_log_small` puntual. -/
theorem sender_log_small_at {C ε L : ℝ} (hC : 0 ≤ C) (hε : 0 < ε) (hL : 0 < L)
    (h : 120 ≤ log L) (hp : 2 * C / ε ≤ log L ^ 23) :
    (senders L : ℝ) * (C * log L) ≤ ε * L := by
  have h1 : 0 < log L := by linarith
  have h3 := (div_le_iff₀ hε).mp hp
  calc
    _ ≤ 2 * raw L 24 * (C * log L) :=
      mul_le_mul_of_nonneg_right (senders_high (raw_two hL h)) (by positivity)
    _ = L / log L ^ 23 * (2*C) := by unfold raw; field_simp
    _ ≤ L / log L ^ 23 * (log L ^ 23 * ε) := mul_le_mul_of_nonneg_left h3 (by positivity)
    _ = ε * L := by field_simp

theorem concl_of_log {δ : ℝ} (hδ : 0 < δ) (C : ℕ) {L : ℝ} (hL : 0 < L)
    (h : 120 ≤ log L) (hp : 400 * C / δ ≤ log L ^ 23) : Concl δ C L := by
  intro v d n s hv hd hn hs
  have he : 0 < log L := by linarith
  have hk := sender_log_small_at (Nat.cast_nonneg C) (show 0 < δ/200 by positivity) hL h
    (le_trans (le_of_eq (by field_simp; ring)) hp)
  apply CBS.count_bound (Y:=(C:ℝ)*log L) hv _ hs (by positivity)
  · apply (mul_le_mul_of_nonneg_right (show (n:ℝ) ≤ senders L by exact_mod_cast hn)
      (by positivity)).trans
    linarith only [hk]
  · rw [exp_nat_mul,exp_log hL]
    exact hd

/-- `pattern_uniform` con umbral explícito en `L`. -/
theorem pattern_uniform_explicit {δ : ℝ} (hδ : 0 < δ) (C : ℕ) :
    ∀ L : ℝ, L0 δ C ≤ L → ∀ v d n s : ℕ,
      (v:ℝ) ≤ exp (δ * L / 1000) → (d:ℝ) ≤ L ^ C → n ≤ senders L → s ≤ 3 →
      ((v * (d ^ n * v ^ s) : ℕ) : ℝ) ≤ exp (δ*L/100) := by
  intro L h
  have hL : 0 < L := (exp_pos _).trans_le h
  have h1 := (Real.le_log_iff_exp_le hL).mpr h
  have h2 := (le_max_left _ _).trans h1
  have h3 := (le_max_right _ _).trans h1
  refine concl_of_log hδ C hL h2 ?_
  have h0 : 0 ≤ 400 * (C:ℝ) / δ := by positivity
  have h4 := pow_le_pow_left₀ (rpow_nonneg h0 _) h3 23
  have h5 : ((400 * (C:ℝ) / δ) ^ ((23:ℝ)⁻¹)) ^ 23 = 400 * (C:ℝ) / δ := by
    exact_mod_cast Real.rpow_inv_natCast_pow h0 (show (23:ℕ) ≠ 0 by norm_num)
  rwa [h5] at h4

/-- La forma pedida, sobre `n` natural con `L = log n`. -/
theorem pattern_uniform_nat {δ : ℝ} (hδ : 0 < δ) (C : ℕ) :
    ∃ N₀ : ℕ, (N₀:ℝ) ≤ exp (exp (max 120 ((400 * C / δ) ^ ((23:ℝ)⁻¹)))) + 1 ∧
      ∀ N : ℕ, N₀ ≤ N → ∀ v d n s : ℕ,
        (v:ℝ) ≤ exp (δ * log N / 1000) → (d:ℝ) ≤ log N ^ C → n ≤ senders (log N) → s ≤ 3 →
        ((v * (d ^ n * v ^ s) : ℕ) : ℝ) ≤ exp (δ * log N/100) := by
  refine ⟨⌈exp (L0 δ C)⌉₊, (Nat.ceil_lt_add_one (exp_pos _).le).le, fun N hN => ?_⟩
  have h : exp (L0 δ C) ≤ N := (Nat.le_ceil _).trans (by exact_mod_cast hN)
  exact pattern_uniform_explicit hδ C _
    ((Real.le_log_iff_exp_le ((exp_pos _).trans_le h)).mpr h)

/-- Recíproca: si la conclusión vale en `L ≥ 4` y `C ≥ 1`, entonces `50·C/δ ≤ (log L)^23`. -/
theorem necessary {δ : ℝ} (hδ : 0 < δ) {C : ℕ} (hC : 1 ≤ C) {L : ℝ} (hL : 4 ≤ L)
    (h : Concl δ C L) : 50 * C / δ ≤ log L ^ 23 := by
  have hL0 : 0 < L := by linarith
  have he : 0 < log L := Real.log_pos (by linarith)
  have hx : 4 ≤ L ^ C := hL.trans (le_self_pow₀ (by linarith) (by omega))
  have h1 := h 1 ⌊L ^ C⌋₊ (senders L) 0 (by simpa using (by positivity : 0 ≤ δ * L / 1000))
    (Nat.floor_le (by positivity)) le_rfl (by norm_num)
  simp only [pow_zero, mul_one, one_mul, Nat.cast_pow] at h1
  have hf : L ^ C / 2 ≤ (⌊L ^ C⌋₊ : ℝ) := by
    have := Nat.lt_floor_add_one (L ^ C)
    linarith
  have hf0 : (0:ℝ) < (⌊L ^ C⌋₊ : ℝ) := by linarith
  have h2 : (C:ℝ) * log L / 2 ≤ log (⌊L ^ C⌋₊ : ℝ) := by
    have h3 : L ^ C ≤ (⌊L ^ C⌋₊ : ℝ) ^ 2 := by nlinarith
    have h4 := Real.log_le_log (by positivity) h3
    rw [Real.log_pow, Real.log_pow] at h4
    push_cast at h4
    linarith
  have h5 := (Real.log_le_iff_le_exp (by positivity)).mpr h1
  rw [Real.log_pow] at h5
  have h6 : raw L 24 * ((C:ℝ) * log L / 2) ≤ δ * L / 100 :=
    (mul_le_mul (senders_low L) h2 (by positivity) (by positivity)).trans h5
  have h7 : raw L 24 * ((C:ℝ) * log L / 2) = L * (C / 2) / log L ^ 23 := by
    unfold raw; field_simp
  rw [h7, div_le_iff₀ (by positivity)] at h6
  rw [div_le_iff₀ hδ]
  have h8 : L * (50 * (C:ℝ)) ≤ L * (log L ^ 23 * δ) := by linarith
  exact le_of_mul_le_mul_left h8 hL0

/-- Todo umbral válido `T ≥ 4` cumple `T ≥ exp((50·C/δ)^(1/23))`. -/
theorem threshold_lower {δ : ℝ} (hδ : 0 < δ) {C : ℕ} (hC : 1 ≤ C) {T : ℝ} (hT : 4 ≤ T)
    (h : ∀ L : ℝ, T ≤ L → Concl δ C L) : exp ((50 * C / δ) ^ ((23:ℝ)⁻¹)) ≤ T := by
  have h1 := necessary hδ hC hT (h T le_rfl)
  have hT0 : 0 < T := by linarith
  have he : 0 < log T := Real.log_pos (by linarith)
  rw [← Real.le_log_iff_exp_le hT0]
  refine le_of_pow_le_pow_left₀ (show (23:ℕ) ≠ 0 by norm_num) he.le ?_
  have h5 : ((50 * (C:ℝ) / δ) ^ ((23:ℝ)⁻¹)) ^ 23 = 50 * (C:ℝ) / δ := by
    exact_mod_cast Real.rpow_inv_natCast_pow (show 0 ≤ 50 * (C:ℝ) / δ by positivity)
      (show (23:ℕ) ≠ 0 by norm_num)
  rwa [h5]

/-- Altura: si `400·C/δ ≤ exp₂ X` con `X ≥ 2`, basta `N ≥ exp₄ X`. -/
theorem pattern_uniform_height {δ X : ℝ} (hδ : 0 < δ) (C : ℕ) (hX : 2 ≤ X)
    (h : 400 * C / δ ≤ exp (exp X)) :
    ∀ N : ℕ, exp (exp (exp (exp X))) ≤ N → Concl δ C (log N) := by
  intro N hN
  have h2 : (7:ℝ) ≤ exp X := by
    have h1 := Real.exp_one_gt_d9
    have h3 : exp 2 = exp 1 * exp 1 := by rw [← exp_add]; norm_num
    exact le_trans (by rw [h3]; nlinarith) (exp_le_exp.mpr hX)
  have h3 : (120:ℝ) ≤ exp (exp X) := by
    refine le_trans ?_ (exp_le_exp.mpr h2)
    have h4 : exp 7 = exp 1 ^ 7 := by rw [← Real.exp_nat_mul]; norm_num
    rw [h4]
    exact le_trans (by norm_num) (pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 2)
      (by linarith [Real.exp_one_gt_d9] : (2:ℝ) ≤ exp 1) 7)
  have h5 : (400 * (C:ℝ) / δ) ^ ((23:ℝ)⁻¹) ≤ exp (exp X) :=
    (rpow_le_rpow (by positivity) h (by norm_num)).trans
      (rpow_le_self_of_one_le (by linarith) (by norm_num))
  have h6 : L0 δ C ≤ exp (exp (exp X)) := exp_le_exp.mpr (max_le h3 h5)
  exact pattern_uniform_explicit hδ C _
    (h6.trans ((Real.le_log_iff_exp_le ((exp_pos _).trans_le hN)).mpr hN))

end Gate51
#print axioms Gate51.original
#print axioms Gate51.pattern_uniform_explicit
#print axioms Gate51.pattern_uniform_nat
#print axioms Gate51.necessary
#print axioms Gate51.threshold_lower
#print axioms Gate51.pattern_uniform_height
