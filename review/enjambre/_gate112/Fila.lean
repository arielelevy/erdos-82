import Conjectures.Erdos.P82.Part036
/-! Frente 112 (24/12/2026). Umbral explícito para `CBS.restoration_uniform` (Part008:1355).
`Concl`, `raw_two`, `sender_log_small_at` y `concl_of_log` están copiados del frente 51. -/
namespace Gate112
open Real Filter Bounty.Regular82 Bounty.Regular82.Scale

/-- La conclusión de `pattern_uniform` en un `L` dado, copiada literalmente. -/
def Concl (δ : ℝ) (C : ℕ) (L : ℝ) : Prop :=
  ∀ v d n s : ℕ,
      (v:ℝ) ≤ exp (δ * L / 1000) → (d:ℝ) ≤ L ^ C → n ≤ senders L → s ≤ 3 →
      ((v * (d ^ n * v ^ s) : ℕ) : ℝ) ≤ exp (δ*L/100)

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

/-- La conclusión de `restoration_uniform` en un `L` dado, copiada literalmente. -/
def Rest (A δ : ℝ) (N C : ℕ) (L : ℝ) : Prop :=
  ∀ (v d n s k : ℕ) (M D : ℝ),
      (v:ℝ) ≤ exp (δ * L / 1000) → (d:ℝ) ≤ L ^ C → n ≤ senders L → s ≤ 3 →
      (k:ℝ) ≤ 2*A*L → 0 ≤ M → M ≤ exp (δ*L/100) → 0 < D → D⁻¹ ≤ exp (δ*L/100) →
      ((n:ℝ)+1) * (exp (-(δ*L))*M) / D *
        (((v * (d ^ n * v ^ s) : ℕ) : ℝ) * (1 + Angle.loss (senders L)) ^ k) ≤ 1 / L ^ N

/-- Control: `Rest` es la conclusión del original. -/
theorem original {A δ : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) (N C : ℕ) :
    ∀ᶠ L : ℝ in atTop, Rest A δ N C L := CBS.restoration_uniform hA hδ N C

/-- Umbral para `log L`. -/
noncomputable def Y0 (A δ : ℝ) (N C : ℕ) : ℝ :=
  max ((400 * C / δ) ^ ((23:ℝ)⁻¹))
    (max 480 (max (2 * log (5*N+28)) (max (log (2*A)) (2 * log ((200+2*N)/δ)))))

theorem pow_half {y : ℝ} (h : 480 ≤ y) : y ^ 25 ≤ exp (y/2) := by
  have hy : 0 < y := by linarith
  have h2 := Real.log_le_sub_one_of_pos (show 0 < y / 480 by positivity)
  rw [Real.log_div hy.ne' (by norm_num)] at h2
  have h3 : log (480:ℝ) ≤ 9 * log 2 := by
    rw [show (9:ℝ) * log 2 = log ((2:ℝ)^9) by rw [Real.log_pow]; norm_num]
    exact Real.log_le_log (by norm_num) (by norm_num)
  have h4 := Real.log_two_lt_d9
  rw [← Real.log_le_iff_le_exp (by positivity), Real.log_pow]
  push_cast
  linarith

theorem normalizer_at {L : ℝ} (N : ℕ) (hL : 0 < L) (h : 480 ≤ log L)
    (hN : 5*(N:ℝ)+28 ≤ exp (log L/2)) (ht : (senders L:ℝ) ≤ L) :
    36 * √(senders L : ℝ) * (4/5:ℝ) ^ (senders L-3) ≤ 1 / L ^ (N+3) := by
  have hy : 0 < log L := by linarith
  have hL36 : 36 ≤ L := by
    have := Real.log_le_sub_one_of_pos hL
    linarith
  have hE : exp (log L/2) * exp (log L/2) = L := by
    rw [← Real.exp_add, add_halves, Real.exp_log hL]
  have h1 : log L ^ 24 * (5*((N:ℝ)+5)*log L + 3) ≤ L := by
    calc
      _ ≤ log L ^ 24 * ((5*(N:ℝ)+28)*log L) :=
        mul_le_mul_of_nonneg_left (by nlinarith) (by positivity)
      _ = log L ^ 25 * (5*(N:ℝ)+28) := by ring
      _ ≤ exp (log L/2) * exp (log L/2) :=
        mul_le_mul (pow_half h) hN (by positivity) (exp_pos _).le
      _ = L := hE
  have h2 : 5*((N:ℝ)+5)*log L + 3 ≤ senders L := by
    refine le_trans ?_ (senders_low L)
    unfold raw
    rw [le_div_iff₀ (by positivity)]
    linarith only [h1]
  have h3 : 3 ≤ senders L := by
    have : (3:ℝ) ≤ senders L := le_trans (by
      have : 0 ≤ 5*((N:ℝ)+5)*log L := by positivity
      linarith) h2
    exact_mod_cast this
  have hr : √(senders L : ℝ) ≤ L := by
    apply le_of_sq_le_sq _ hL.le
    rw [Real.sq_sqrt (by positivity)]
    nlinarith only [ht,hL36]
  refine CBS.pay_poly (m:=2) hL ?_ ?_ (by positivity)
  · rw [sq]
    exact mul_le_mul hL36 hr (by positivity) hL.le
  · apply CBS.geom_poly hL (by norm_num) (by norm_num)
    rw [Nat.cast_sub h3]
    push_cast
    have h4 : (2+((N:ℝ)+3))/(1-4/5)*log L = 5*((N:ℝ)+5)*log L := by ring
    rw [h4]
    linarith only [h2]

theorem rest_of_log {A δ L : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) (N C : ℕ) (hL : 0 < L)
    (h : 480 ≤ log L) (hp : 400 * C / δ ≤ log L ^ 23)
    (hN : 5*(N:ℝ)+28 ≤ exp (log L/2)) (hAL : 2*A ≤ L)
    (hd : (200+2*(N:ℝ))/δ ≤ exp (log L/2)) : Rest A δ N C L := by
  have hy : 0 < log L := by linarith
  have hL128 : 128 ≤ L := by
    have := Real.log_le_sub_one_of_pos hL
    linarith
  have hE : exp (log L/2) * exp (log L/2) = L := by
    rw [← Real.exp_add, add_halves, Real.exp_log hL]
  have hyE : log L ≤ exp (log L/2) := (le_self_pow₀ (by linarith) (by norm_num)).trans (pow_half h)
  -- todo lo que no es `pattern_uniform` sale de esta línea
  have hm : (200+2*(N:ℝ)) * log L ≤ δ * L := by
    have h1 := (div_le_iff₀ hδ).mp hd
    calc
      _ ≤ (exp (log L/2) * δ) * exp (log L/2) :=
        mul_le_mul h1 hyE hy.le (by positivity)
      _ = δ * (exp (log L/2) * exp (log L/2)) := by ring
      _ = _ := by rw [hE]
  have hNy : 0 ≤ (N:ℝ) * log L := by positivity
  have hx : 200 ≤ δ * L := by nlinarith
  have ht : (senders L:ℝ) ≤ L := by
    refine (senders_high (raw_two hL (by linarith))).trans ?_
    rw [raw, ← mul_div_assoc]
    have hq : 2 ≤ log L ^ 24 := (show 2 ≤ log L by linarith).trans
      (le_self_pow₀ (by linarith) (by decide))
    rw [div_le_iff₀ (by linarith only [hq])]
    nlinarith only [hq,hL]
  have hs : (senders L:ℝ) + 1 ≤ exp (δ*L/100) := by
    have h1 : 2 * log L ≤ δ*L/100 := by linarith
    apply le_trans _ (exp_le_exp.mpr h1)
    rw [two_mul, Real.exp_add, Real.exp_log hL]
    nlinarith only [hL128,ht]
  have hexp : exp (-(δ/2)*L) ≤ 1 / L ^ N := CBS.exp_poly hL (by linarith)
  intro v d n s k M D hv hd' hn hs' hk hM hM' hD hD'
  have hit : (n:ℝ)+1 ≤ exp (δ * L / 100) :=
    (add_le_add_left (by exact_mod_cast hn : (n:ℝ) ≤ senders L) 1).trans hs
  have hC : (1 + Angle.loss (senders L)) ^ k ≤ 2 := by
    have hl := Angle.loss_nonneg (senders L)
    have hl' : Angle.loss (senders L) ≤ 1 / L ^ (2+(N+1)) := by
      rw [show 2+(N+1) = N+3 by ring]
      exact (show Angle.loss (senders L) ≤ 36 * √(senders L : ℝ) * (4/5:ℝ) ^ (senders L-3)
        from le_rfl).trans (normalizer_at N hL h hN ht)
    have hk' : (k:ℝ) ≤ L ^ 2 := hk.trans (by nlinarith only [hAL,hL])
    have hz := CBS.pay_poly (m:=2) (n:=N+1) hL hk' hl' hl
    have hz' : (k:ℝ) * Angle.loss (senders L) ≤ 1/2 :=
      hz.trans ((CBS.unit_scale (by linarith only [hL128]) N).trans
        (one_div_le_one_div_of_le (by norm_num) (by linarith only [hL128])))
    exact (CBS.pow_exp hl k).trans
      ((CBS.exp_small (by positivity) hz').trans (by linarith only [hz']))
  have hP := concl_of_log hδ C hL (by linarith) hp v d n s hv hd' hn hs'
  have h := CBS.restore_bound hx (by positivity) hit hM hM' hD hD' (by positivity)
    hP (H:=0) le_rfl (by norm_num) (by have := Angle.loss_nonneg (senders L); positivity) hC
  rw [add_zero] at h
  exact h.trans (by convert hexp using 2; ring)

/-- `restoration_uniform` con umbral explícito en `L`. -/
theorem restoration_uniform_explicit {A δ : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) (N C : ℕ) :
    ∀ L : ℝ, exp (Y0 A δ N C) ≤ L → Rest A δ N C L := by
  intro L h
  have hL : 0 < L := (exp_pos _).trans_le h
  have h1 := (Real.le_log_iff_exp_le hL).mpr h
  obtain ⟨h2, h1⟩ := max_le_iff.mp h1
  obtain ⟨h3, h1⟩ := max_le_iff.mp h1
  obtain ⟨h4, h1⟩ := max_le_iff.mp h1
  obtain ⟨h5, h6⟩ := max_le_iff.mp h1
  refine rest_of_log hA hδ N C hL h3 ?_ ?_ ?_ ?_
  · have h0 : 0 ≤ 400 * (C:ℝ) / δ := by positivity
    have h7 := pow_le_pow_left₀ (rpow_nonneg h0 _) h2 23
    have h8 : ((400 * (C:ℝ) / δ) ^ ((23:ℝ)⁻¹)) ^ 23 = 400 * (C:ℝ) / δ := by
      exact_mod_cast Real.rpow_inv_natCast_pow h0 (show (23:ℕ) ≠ 0 by norm_num)
    rwa [h8] at h7
  · exact (Real.log_le_iff_le_exp (by positivity)).mp (by linarith)
  · exact (Real.log_le_log_iff (by linarith) hL).mp h5
  · exact (Real.log_le_iff_le_exp (by positivity)).mp (by linarith)

/-- La forma pedida: `N₀` natural explícito, con `L = log n`. -/
theorem restoration_uniform_nat {A δ : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) (N C : ℕ) :
    ∀ n : ℕ, ⌈exp (exp (Y0 A δ N C))⌉₊ ≤ n → Rest A δ N C (log n) := by
  intro n hn
  have h : exp (exp (Y0 A δ N C)) ≤ n := (Nat.le_ceil _).trans (by exact_mod_cast hn)
  exact restoration_uniform_explicit hA hδ N C _
    ((Real.le_log_iff_exp_le ((exp_pos _).trans_le h)).mpr h)

/-- Recíproca: si la conclusión vale en `L ≥ 4` y `C ≥ 1`, entonces `C/(2δ) ≤ (log L)^23`. -/
theorem necessary {A δ : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) {N C : ℕ} (hC : 1 ≤ C) {L : ℝ}
    (hL : 4 ≤ L) (h : Rest A δ N C L) : C / (2*δ) ≤ log L ^ 23 := by
  have hL0 : 0 < L := by linarith
  have he : 0 < log L := Real.log_pos (by linarith)
  have hx : 4 ≤ L ^ C := hL.trans (le_self_pow₀ (by linarith) (by omega))
  have hone : (1:ℝ) ≤ exp (δ*L/100) := Real.one_le_exp (by positivity)
  have h1 := h 1 ⌊L ^ C⌋₊ (senders L) 0 0 1 1
    (by simpa using (by positivity : 0 ≤ δ * L / 1000))
    (Nat.floor_le (by positivity)) le_rfl (by norm_num) (by push_cast; positivity)
    (by norm_num) hone (by norm_num) (by simpa using hone)
  simp only [pow_zero, mul_one, one_mul, div_one, Nat.cast_pow] at h1
  have hf : L ^ C / 2 ≤ (⌊L ^ C⌋₊ : ℝ) := by
    have := Nat.lt_floor_add_one (L ^ C)
    linarith
  have hf0 : (0:ℝ) < (⌊L ^ C⌋₊ : ℝ) := by linarith
  have hr : 1 / L ^ N ≤ 1 := by
    rw [div_le_one (by positivity)]
    exact one_le_pow₀ (by linarith)
  have hg : (⌊L ^ C⌋₊ : ℝ) ^ senders L ≤ exp (δ*L) := by
    have hq : exp (-(δ*L)) * (⌊L ^ C⌋₊ : ℝ) ^ senders L ≤ 1 := by
      refine le_trans ?_ (h1.trans hr)
      have h0 : 0 ≤ (senders L:ℝ) * (exp (-(δ*L)) * (⌊L ^ C⌋₊ : ℝ) ^ senders L) := by positivity
      linarith
    rw [Real.exp_neg, inv_mul_le_iff₀ (exp_pos _), mul_one] at hq
    exact hq
  have h2 : (C:ℝ) * log L / 2 ≤ log (⌊L ^ C⌋₊ : ℝ) := by
    have h3 : L ^ C ≤ (⌊L ^ C⌋₊ : ℝ) ^ 2 := by nlinarith
    have h4 := Real.log_le_log (by positivity) h3
    rw [Real.log_pow, Real.log_pow] at h4
    push_cast at h4
    linarith
  have h5 := (Real.log_le_iff_le_exp (by positivity)).mpr hg
  rw [Real.log_pow] at h5
  have h6 : raw L 24 * ((C:ℝ) * log L / 2) ≤ δ * L :=
    (mul_le_mul (senders_low L) h2 (by positivity) (by positivity)).trans h5
  have h7 : raw L 24 * ((C:ℝ) * log L / 2) = L * (C / 2) / log L ^ 23 := by
    unfold raw; field_simp
  rw [h7, div_le_iff₀ (by positivity)] at h6
  rw [div_le_iff₀ (by positivity)]
  have h8 : L * (C:ℝ) ≤ L * (log L ^ 23 * (2*δ)) := by linarith
  exact le_of_mul_le_mul_left h8 hL0

/-- Todo umbral natural válido `n₀ ≥ exp 4` cumple `n₀ ≥ exp (exp ((C/(2δ))^(1/23)))`. -/
theorem threshold_lower {A δ : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) {N C : ℕ} (hC : 1 ≤ C) {n₀ : ℕ}
    (hn : exp 4 ≤ n₀) (h : ∀ n : ℕ, n₀ ≤ n → Rest A δ N C (log n)) :
    exp (exp ((C / (2*δ)) ^ ((23:ℝ)⁻¹))) ≤ n₀ := by
  have hn0 : (0:ℝ) < n₀ := (exp_pos _).trans_le hn
  have h4 : 4 ≤ log (n₀:ℝ) := (Real.le_log_iff_exp_le hn0).mpr hn
  have h1 := necessary hA hδ hC h4 (h n₀ le_rfl)
  have hT0 : 0 < log (n₀:ℝ) := by linarith
  have he : 0 < log (log (n₀:ℝ)) := Real.log_pos (by linarith)
  rw [← Real.le_log_iff_exp_le hn0, ← Real.le_log_iff_exp_le hT0]
  refine le_of_pow_le_pow_left₀ (show (23:ℕ) ≠ 0 by norm_num) he.le ?_
  have h5 : (((C:ℝ) / (2*δ)) ^ ((23:ℝ)⁻¹)) ^ 23 = (C:ℝ) / (2*δ) := by
    exact_mod_cast Real.rpow_inv_natCast_pow (show 0 ≤ (C:ℝ) / (2*δ) by positivity)
      (show (23:ℕ) ≠ 0 by norm_num)
  rwa [h5]

/-- Altura por arriba: si los datos son `≤ H`, con `H ≥ 480`, basta `n ≥ exp (exp H)`.
Con `H = exp (exp X)` es `exp₄ X`; con `H = exp X` es `exp₃ X`. -/
theorem height {A δ H : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) (N C : ℕ) (hH : 480 ≤ H)
    (h1 : 400 * C / δ ≤ H) (h2 : 2 * (5*(N:ℝ)+28) ≤ H) (h3 : 2*A ≤ H)
    (h4 : 2 * ((200+2*(N:ℝ))/δ) ≤ H) :
    ∀ n : ℕ, exp (exp H) ≤ n → Rest A δ N C (log n) := by
  intro n hn
  have hl : ∀ x : ℝ, 0 < x → log x ≤ x := fun x hx => by
    linarith [Real.log_le_sub_one_of_pos hx]
  have hY : Y0 A δ N C ≤ H := by
    refine max_le ?_ (max_le hH (max_le ?_ (max_le ?_ ?_)))
    · exact (rpow_le_rpow (by positivity) h1 (by norm_num)).trans
        (rpow_le_self_of_one_le (by linarith) (by norm_num))
    · linarith [hl (5*(N:ℝ)+28) (by positivity)]
    · linarith [hl (2*A) (by linarith)]
    · linarith [hl ((200+2*(N:ℝ))/δ) (by positivity)]
  exact restoration_uniform_explicit hA hδ N C _ ((exp_le_exp.mpr hY).trans
    ((Real.le_log_iff_exp_le ((exp_pos _).trans_le hn)).mpr hn))

end Gate112
#print axioms Gate112.original
#print axioms Gate112.restoration_uniform_explicit
#print axioms Gate112.restoration_uniform_nat
#print axioms Gate112.necessary
#print axioms Gate112.threshold_lower
#print axioms Gate112.height
