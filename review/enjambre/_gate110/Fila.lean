import Conjectures.Erdos.P82.Part036
/-! Frente 110 (24/12/2026). Umbral explícito para `CBS.restoration_uniform` (Part008:1355).
`raw_two` y la cuenta de `pattern_at` siguen a `_gate51/Umbral.lean`. -/
namespace Gate110
open Real Filter Bounty.Regular82 Bounty.Regular82.Scale

/-- La conclusión de `restoration_uniform` en un `L` dado, copiada literalmente. -/
def Concl (A δ : ℝ) (N C : ℕ) (L : ℝ) : Prop :=
  ∀ (v d n s k : ℕ) (M D : ℝ),
      (v:ℝ) ≤ exp (δ * L / 1000) → (d:ℝ) ≤ L ^ C → n ≤ senders L → s ≤ 3 →
      (k:ℝ) ≤ 2*A*L → 0 ≤ M → M ≤ exp (δ*L/100) → 0 < D → D⁻¹ ≤ exp (δ*L/100) →
      ((n:ℝ)+1) * (exp (-(δ*L))*M) / D *
        (((v * (d ^ n * v ^ s) : ℕ) : ℝ) * (1 + Angle.loss (senders L)) ^ k) ≤ 1 / L ^ N

/-- Control: `Concl` es la conclusión del original. -/
theorem original {A δ : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) (N C : ℕ) :
    ∀ᶠ L : ℝ in atTop, Concl A δ N C L := CBS.restoration_uniform hA hδ N C

/-- Umbral en `L`. -/
noncomputable def L0 (A δ : ℝ) (N C : ℕ) : ℝ :=
  max (exp (max 128 ((400 * C / δ) ^ ((23:ℝ)⁻¹)))) (max A (((200 + 2 * N) / δ) ^ 2))

/-- Con `log L ≥ 128` ya vale `23 (log L)^25 ≤ L`. -/
theorem log_pow_le {L : ℝ} (hL : 0 < L) (h : 128 ≤ log L) : 23 * log L ^ 25 ≤ L := by
  have hy : 0 < log L := by linarith
  have h1 : log (log L) ≤ log L / 128 - 1 + 7 * log 2 := by
    have h2 := Real.log_le_sub_one_of_pos (show 0 < log L / 128 by positivity)
    rw [Real.log_div hy.ne' (by norm_num),
      show (128:ℝ) = (2:ℝ)^7 by norm_num, Real.log_pow] at h2
    norm_num at h2 ⊢
    linarith
  have h3 : log (23:ℝ) ≤ 5 * log 2 := by
    rw [show (5:ℝ) * log 2 = log ((2:ℝ)^5) by rw [Real.log_pow]; norm_num]
    exact Real.log_le_log (by norm_num) (by norm_num)
  have h4 := Real.log_two_lt_d9
  rw [← Real.log_le_log_iff (by positivity) hL, Real.log_mul (by norm_num) (by positivity),
    Real.log_pow]
  push_cast
  linarith

theorem raw_big {L : ℝ} (hL : 0 < L) (h : 128 ≤ log L) : 20 * log L + 3 ≤ raw L 24 := by
  have hy : 0 < log L := by linarith
  unfold raw
  rw [le_div_iff₀ (by positivity)]
  have h1 := log_pow_le hL h
  have h2 : (20 * log L + 3) * log L ^ 24 ≤ 23 * log L * log L ^ 24 :=
    mul_le_mul_of_nonneg_right (by linarith) (by positivity)
  calc
    _ ≤ _ := h2
    _ = 23 * log L ^ 25 := by ring
    _ ≤ L := h1

theorem senders_le {L : ℝ} (hL : 0 < L) (h : 128 ≤ log L) : (senders L : ℝ) ≤ L := by
  have h1 := raw_big hL h
  refine (senders_high (by linarith)).trans ?_
  have h2 : 2 ≤ log L ^ 24 := le_trans (by linarith) (le_self_pow₀ (by linarith) (by decide))
  rw [raw, ← mul_div_assoc, div_le_iff₀ (by linarith)]
  nlinarith

/-- `pattern_uniform` puntual (como en el frente 51). -/
theorem pattern_at {δ : ℝ} (hδ : 0 < δ) (C : ℕ) {L : ℝ} (hL : 0 < L)
    (h : 128 ≤ log L) (hp : 400 * C / δ ≤ log L ^ 23) (v d n s : ℕ)
    (hv : (v:ℝ) ≤ exp (δ * L / 1000)) (hd : (d:ℝ) ≤ L ^ C) (hn : n ≤ senders L) (hs : s ≤ 3) :
    ((v * (d ^ n * v ^ s) : ℕ) : ℝ) ≤ exp (δ*L/100) := by
  have he : 0 < log L := by linarith
  have hr := raw_big hL h
  have h3 := (div_le_iff₀ hδ).mp hp
  have hk : (senders L : ℝ) * (C * log L) ≤ δ * L / 200 := by
    calc
      _ ≤ 2 * raw L 24 * (C * log L) :=
        mul_le_mul_of_nonneg_right (senders_high (by linarith)) (by positivity)
      _ = L / log L ^ 23 * (400 * C) / 200 := by unfold raw; field_simp; ring
      _ ≤ L / log L ^ 23 * (log L ^ 23 * δ) / 200 := by gcongr
      _ = δ * L / 200 := by field_simp
  apply CBS.count_bound (Y:=(C:ℝ)*log L) hv _ hs (by positivity)
  · exact (mul_le_mul_of_nonneg_right (show (n:ℝ) ≤ senders L by exact_mod_cast hn)
      (by positivity)).trans hk
  · rw [exp_nat_mul,exp_log hL]
    exact hd

/-- La mitad de `norm_power` que usa el lema, puntual: `A ≤ L` y `log L ≥ 128`. -/
theorem loss_pow {A L : ℝ} (hL : 0 < L) (h : 128 ≤ log L) (hA : A ≤ L)
    {k : ℕ} (hk : (k:ℝ) ≤ 2*A*L) : (1 + Angle.loss (senders L)) ^ k ≤ 2 := by
  have h1 := raw_big hL h
  have h2 := senders_low L
  have h3 : 3 ≤ senders L := by
    have : (3:ℝ) ≤ senders L := by linarith
    exact_mod_cast this
  have hb : 144 ≤ L := by
    have := Real.add_one_le_exp (log L)
    rw [exp_log hL] at this
    have h5 := log_pow_le hL h
    have h6 : log L ≤ log L ^ 25 := le_self_pow₀ (by linarith) (by decide)
    linarith
  have hg : (4/5:ℝ) ^ (senders L - 3) ≤ 1 / L ^ 4 := by
    apply CBS.geom_poly hL (by norm_num) (by norm_num)
    rw [Nat.cast_sub h3]
    push_cast
    linarith
  have hr : √(senders L : ℝ) ≤ L := by
    apply le_of_sq_le_sq _ hL.le
    rw [Real.sq_sqrt (by positivity)]
    nlinarith [senders_le hL h]
  have hl : Angle.loss (senders L) ≤ 36 * L * (1 / L ^ 4) := by
    unfold Angle.loss
    gcongr
  have hq : (k:ℝ) * Angle.loss (senders L) ≤ 1/2 := by
    have hk' : (k:ℝ) ≤ 2*L*L := hk.trans (by gcongr)
    calc
      _ ≤ (2*L*L) * (36 * L * (1 / L ^ 4)) :=
        mul_le_mul hk' hl (Angle.loss_nonneg _) (by positivity)
      _ = 72 / L := by field_simp; ring
      _ ≤ 1/2 := by rw [div_le_iff₀ hL]; linarith
  have h0 := Angle.loss_nonneg (senders L)
  exact (CBS.pow_exp h0 k).trans
    ((CBS.exp_small (by positivity) hq).trans (by linarith only [hq]))

/-- Todos los filtros, puntuales. -/
theorem concl_of_log {A δ : ℝ} (hδ : 0 < δ) (N C : ℕ) {L : ℝ} (hL : 0 < L)
    (h : 128 ≤ log L) (hp : 400 * C / δ ≤ log L ^ 23) (hA : A ≤ L)
    (hlin : (200 + 2 * N) * log L ≤ δ * L) : Concl A δ N C L := by
  intro v d n s k M D hv hd hn hs hk hM hM' hD hD'
  have hN : 0 ≤ 2 * (N:ℝ) * log L := by positivity
  have hx : 200 ≤ δ * L := by nlinarith
  have hs' := senders_le hL h
  have hL2 : 2 ≤ L := by
    have := Real.add_one_le_exp (log L)
    rw [exp_log hL] at this
    linarith
  have hit : (n:ℝ)+1 ≤ exp (δ * L / 100) := by
    have h1 : (n:ℝ) ≤ senders L := by exact_mod_cast hn
    have h2 : exp (2 * log L) ≤ exp (δ * L / 100) := exp_le_exp.mpr (by nlinarith)
    rw [two_mul, Real.exp_add, Real.exp_log hL] at h2
    nlinarith
  have hy : exp (-(δ*L)/2) ≤ 1 / L ^ N := CBS.exp_poly hL (by nlinarith)
  have hP := pattern_at hδ C hL h hp v d n s hv hd hn hs
  have hC := loss_pow hL h hA hk
  have hr := CBS.restore_bound hx (by positivity) hit hM hM' hD hD' (by positivity)
    hP (H:=0) le_rfl (by norm_num) (by have := Angle.loss_nonneg (senders L); positivity) hC
  rw [add_zero] at hr
  exact hr.trans hy

theorem log_le_sqrt {L : ℝ} (hL : 0 < L) : log L ≤ √L := by
  have h := Real.add_one_le_exp (log L / 2 - 1)
  have h1 : exp (log L / 2) = √L := by
    rw [Real.sqrt_eq_rpow, Real.rpow_def_of_pos hL]; ring_nf
  have h2 : exp (log L / 2) = exp (log L / 2 - 1) * exp 1 := by rw [← exp_add]; ring_nf
  have h3 := Real.exp_one_gt_d9
  have h4 := exp_pos (log L / 2 - 1)
  rw [← h1, h2]
  nlinarith

/-- `restoration_uniform` con umbral explícito en `L`. -/
theorem restoration_uniform_explicit {A δ : ℝ} (hδ : 0 < δ) (N C : ℕ) :
    ∀ L : ℝ, L0 A δ N C ≤ L → Concl A δ N C L := by
  intro L h
  have ha := (le_max_left _ _).trans h
  have hb := (le_max_right _ _).trans h
  have hL : 0 < L := (exp_pos _).trans_le ha
  have h1 := (Real.le_log_iff_exp_le hL).mpr ha
  have h2 := (le_max_left _ _).trans h1
  have h3 := (le_max_right _ _).trans h1
  have h0 : 0 ≤ 400 * (C:ℝ) / δ := by positivity
  have h4 := pow_le_pow_left₀ (rpow_nonneg h0 _) h3 23
  have h5 : ((400 * (C:ℝ) / δ) ^ ((23:ℝ)⁻¹)) ^ 23 = 400 * (C:ℝ) / δ := by
    exact_mod_cast Real.rpow_inv_natCast_pow h0 (show (23:ℕ) ≠ 0 by norm_num)
  rw [h5] at h4
  refine concl_of_log hδ N C hL h2 h4 ((le_max_left _ _).trans hb) ?_
  have h6 := (le_max_right _ _).trans hb
  have h7 : (200 + 2 * (N:ℝ)) / δ ≤ √L := Real.le_sqrt_of_sq_le h6
  have h8 := (div_le_iff₀ hδ).mp h7
  have h9 := Real.mul_self_sqrt hL.le
  calc
    _ ≤ (√L * δ) * √L := mul_le_mul h8 (log_le_sqrt hL) (by linarith) (by positivity)
    _ = δ * L := by rw [mul_right_comm, h9, mul_comm]

/-- La forma pedida: `N₀` natural explícito, con `L = log n`. -/
theorem restoration_uniform_nat {A δ : ℝ} (hδ : 0 < δ) (N C : ℕ) :
    ∀ m : ℕ, ⌈exp (L0 A δ N C)⌉₊ ≤ m → Concl A δ N C (log m) := by
  intro m hm
  have h : exp (L0 A δ N C) ≤ m := (Nat.le_ceil _).trans (by exact_mod_cast hm)
  exact restoration_uniform_explicit hδ N C _
    ((Real.le_log_iff_exp_le ((exp_pos _).trans_le h)).mpr h)

/-- Altura: si `Y ≥ 128` acota a `A`, `400C/δ` y `(200+2N)/δ`, basta `m ≥ exp (exp Y)`.
Con `Y = exp (exp X)` es `exp₄ X`; con `Y = exp X`, `exp₃ X`. -/
theorem restoration_uniform_height {A δ Y : ℝ} (hδ : 0 < δ) (N C : ℕ) (hY : 128 ≤ Y)
    (h1 : A ≤ Y) (h2 : 400 * C / δ ≤ Y) (h3 : (200 + 2 * N) / δ ≤ Y) :
    ∀ m : ℕ, exp (exp Y) ≤ m → Concl A δ N C (log m) := by
  intro m hm
  have h4 : (400 * (C:ℝ) / δ) ^ ((23:ℝ)⁻¹) ≤ Y :=
    (rpow_le_rpow (by positivity) h2 (by norm_num)).trans
      (rpow_le_self_of_one_le (by linarith) (by norm_num))
  have h5 : Y ^ 2 ≤ exp Y := by
    have h := Real.pow_div_factorial_le_exp Y (by linarith) 3
    norm_num [Nat.factorial] at h
    nlinarith [sq_nonneg Y]
  have h6 : A ≤ exp Y := by linarith [Real.add_one_le_exp Y]
  have h7 : ((200 + 2 * (N:ℝ)) / δ) ^ 2 ≤ exp Y :=
    (pow_le_pow_left₀ (by positivity) h3 2).trans h5
  have h8 : L0 A δ N C ≤ exp Y :=
    max_le (exp_le_exp.mpr (max_le hY h4)) (max_le h6 h7)
  exact restoration_uniform_explicit hδ N C _
    (h8.trans ((Real.le_log_iff_exp_le ((exp_pos _).trans_le hm)).mpr hm))

/-- Recíproca: la conclusión en un `L ≥ 4` fuerza `C/(2δ) ≤ (log L)^23`. -/
theorem necessary {A δ : ℝ} (hA : 0 ≤ A) (hδ : 0 < δ) (N : ℕ) {C : ℕ} (hC : 1 ≤ C) {L : ℝ}
    (hL : 4 ≤ L) (h : Concl A δ N C L) : C / (2 * δ) ≤ log L ^ 23 := by
  have hL0 : 0 < L := by linarith
  have he : 0 < log L := Real.log_pos (by linarith)
  have hx : 4 ≤ L ^ C := hL.trans (le_self_pow₀ (by linarith) (by omega))
  have h1 := h 1 ⌊L ^ C⌋₊ (senders L) 0 0 1 1
    (by simpa using (by positivity : 0 ≤ δ * L / 1000))
    (Nat.floor_le (by positivity)) le_rfl (by norm_num)
    (by simpa using (by positivity : 0 ≤ 2 * A * L)) zero_le_one
    (one_le_exp_iff.mpr (by positivity)) one_pos
    (by rw [inv_one]; exact one_le_exp_iff.mpr (by positivity))
  simp only [pow_zero, mul_one, one_mul, Nat.cast_pow, div_one] at h1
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
  have hone : 1 / L ^ N ≤ 1 := by
    rw [div_le_one (by positivity)]
    exact one_le_pow₀ (by linarith)
  have h5 : (⌊L ^ C⌋₊ : ℝ) ^ senders L ≤ exp (δ * L) := by
    have hP : 0 ≤ (⌊L ^ C⌋₊ : ℝ) ^ senders L := by positivity
    have h6 : exp (-(δ*L)) * (⌊L ^ C⌋₊ : ℝ) ^ senders L ≤ 1 := by
      refine le_trans ?_ (h1.trans hone)
      have h7 : (0:ℝ) ≤ senders L := by positivity
      exact mul_le_mul_of_nonneg_right
        (le_mul_of_one_le_left (exp_pos _).le (by linarith)) hP
    calc
      _ = exp (δ*L) * (exp (-(δ*L)) * (⌊L ^ C⌋₊ : ℝ) ^ senders L) := by
        rw [← mul_assoc, ← exp_add]; simp
      _ ≤ exp (δ*L) * 1 := mul_le_mul_of_nonneg_left h6 (exp_pos _).le
      _ = _ := mul_one _
  have h8 := (Real.log_le_iff_le_exp (by positivity)).mpr h5
  rw [Real.log_pow] at h8
  have h9 : raw L 24 * ((C:ℝ) * log L / 2) ≤ δ * L :=
    (mul_le_mul (senders_low L) h2 (by positivity) (by positivity)).trans h8
  have h10 : raw L 24 * ((C:ℝ) * log L / 2) = L * (C / 2) / log L ^ 23 := by
    unfold raw; field_simp
  rw [h10, div_le_iff₀ (by positivity)] at h9
  rw [div_le_iff₀ (by positivity)]
  have h11 : L * (C:ℝ) ≤ L * (log L ^ 23 * (2 * δ)) := by linarith
  exact le_of_mul_le_mul_left h11 hL0

/-- Todo umbral válido `T ≥ 4` cumple `T ≥ exp((C/(2δ))^(1/23))`. -/
theorem threshold_lower {A δ : ℝ} (hA : 0 ≤ A) (hδ : 0 < δ) (N : ℕ) {C : ℕ} (hC : 1 ≤ C)
    {T : ℝ} (hT : 4 ≤ T) (h : ∀ L : ℝ, T ≤ L → Concl A δ N C L) :
    exp ((C / (2 * δ)) ^ ((23:ℝ)⁻¹)) ≤ T := by
  have h1 := necessary hA hδ N hC hT (h T le_rfl)
  have hT0 : 0 < T := by linarith
  have he : 0 < log T := Real.log_pos (by linarith)
  rw [← Real.le_log_iff_exp_le hT0]
  refine le_of_pow_le_pow_left₀ (show (23:ℕ) ≠ 0 by norm_num) he.le ?_
  have h5 : (((C:ℝ) / (2 * δ)) ^ ((23:ℝ)⁻¹)) ^ 23 = (C:ℝ) / (2 * δ) := by
    exact_mod_cast Real.rpow_inv_natCast_pow (show 0 ≤ (C:ℝ) / (2 * δ) by positivity)
      (show (23:ℕ) ≠ 0 by norm_num)
  rwa [h5]

end Gate110
#print axioms Gate110.original
#print axioms Gate110.restoration_uniform_explicit
#print axioms Gate110.restoration_uniform_nat
#print axioms Gate110.necessary
#print axioms Gate110.threshold_lower
#print axioms Gate110.restoration_uniform_height
