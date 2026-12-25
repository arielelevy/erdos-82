import Conjectures.Erdos.P82.Part036
/-! Encargo 109 (24/12/2026). Fila `exp₄` número 4 de las tablas 20–33: `CBS.pattern_uniform`
(Part008:1339–1340). Versión con `N₀` explícito, recíproca, y versión con cota de emisores libre. -/
namespace Gate109
open Real Filter Bounty.Regular82 Bounty.Regular82.Scale

/-- La conclusión de `pattern_uniform` en un `L` dado, copiada literalmente. -/
def Concl (δ : ℝ) (C : ℕ) (L : ℝ) : Prop :=
  ∀ v d n s : ℕ,
      (v:ℝ) ≤ exp (δ * L / 1000) → (d:ℝ) ≤ L ^ C → n ≤ senders L → s ≤ 3 →
      ((v * (d ^ n * v ^ s) : ℕ) : ℝ) ≤ exp (δ*L/100)

/-- Control: `Concl` es exactamente la conclusión del original. -/
theorem original {δ : ℝ} (hδ : 0 < δ) (C : ℕ) : ∀ᶠ L : ℝ in atTop, Concl δ C L :=
  CBS.pattern_uniform hδ C

/-- Lo único que la prueba usa de `senders`: una cota `S` con `S·C·log L ≤ δL/200`. -/
theorem concl_of_bound {δ : ℝ} (hδ : 0 < δ) (C : ℕ) {L S : ℝ} (hL : 1 < L)
    (hS : S * (C * log L) ≤ δ / 200 * L) :
    ∀ v d n s : ℕ,
      (v:ℝ) ≤ exp (δ * L / 1000) → (d:ℝ) ≤ L ^ C → (n:ℝ) ≤ S → s ≤ 3 →
      ((v * (d ^ n * v ^ s) : ℕ) : ℝ) ≤ exp (δ*L/100) := by
  intro v d n s hv hd hn hs
  have hL' : 0 < L := zero_lt_one.trans hL
  have he := Real.log_pos hL
  apply CBS.count_bound (Y:=(C:ℝ)*log L) hv _ hs (by positivity)
  · apply (mul_le_mul_of_nonneg_right hn (by positivity)).trans
    linarith only [hS]
  · rw [exp_nat_mul,exp_log hL']
    exact hd

/-- `raw L 24 ≥ 2` explícito: basta `log L ≥ 120`. -/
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

theorem concl_of_log {δ : ℝ} (hδ : 0 < δ) (C : ℕ) {L : ℝ} (hL : 0 < L)
    (h : 120 ≤ log L) (hp : 400 * C / δ ≤ log L ^ 23) : Concl δ C L := by
  intro v d n s hv hd hn hs
  have h1 : 0 < log L := by linarith
  have hL1 : 1 < L := by
    rw [← Real.log_pos_iff hL.le]; exact h1
  have h3 := (div_le_iff₀ hδ).mp hp
  refine concl_of_bound hδ C (S := senders L) hL1 ?_ v d n s hv hd (by exact_mod_cast hn) hs
  calc
    (senders L : ℝ) * (C * log L) ≤ 2 * raw L 24 * (C * log L) :=
      mul_le_mul_of_nonneg_right (senders_high (raw_two hL h)) (by positivity)
    _ = L / log L ^ 23 * (2*C) := by unfold raw; field_simp
    _ ≤ L / log L ^ 23 * (log L ^ 23 * δ / 200) :=
      mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    _ = δ / 200 * L := by field_simp

/-- Umbral en `L`. -/
noncomputable def L0 (δ : ℝ) (C : ℕ) : ℝ := exp (max 120 ((400 * C / δ) ^ ((23:ℝ)⁻¹)))

/-- `pattern_uniform` con umbral explícito en `L`. -/
theorem pattern_uniform_explicit {δ : ℝ} (hδ : 0 < δ) (C : ℕ) :
    ∀ L : ℝ, L0 δ C ≤ L → Concl δ C L := by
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

/-- **Fila 4, con `N₀` explícito** (`L = log N`): `N₀ = ⌈exp (exp (max 120 ((400C/δ)^(1/23))))⌉`. -/
theorem fila_N0 {δ : ℝ} (hδ : 0 < δ) (C : ℕ) :
    ∀ N : ℕ, ⌈exp (exp (max 120 ((400 * C / δ) ^ ((23:ℝ)⁻¹))))⌉₊ ≤ N →
      ∀ v d n s : ℕ,
        (v:ℝ) ≤ exp (δ * log N / 1000) → (d:ℝ) ≤ log N ^ C → n ≤ senders (log N) → s ≤ 3 →
        ((v * (d ^ n * v ^ s) : ℕ) : ℝ) ≤ exp (δ * log N/100) := by
  intro N hN
  have hN' : ((⌈exp (exp (max 120 ((400 * C / δ) ^ ((23:ℝ)⁻¹))))⌉₊ : ℕ) : ℝ) ≤ (N:ℝ) :=
    Nat.cast_le.mpr hN
  have h : exp (exp (max 120 ((400 * C / δ) ^ ((23:ℝ)⁻¹)))) ≤ (N:ℝ) :=
    (Nat.le_ceil _).trans hN'
  have hpos : (0:ℝ) < (N:ℝ) := (exp_pos _).trans_le h
  have h2 : L0 δ C ≤ log (N:ℝ) := by
    unfold L0
    exact (Real.le_log_iff_exp_le hpos).mpr h
  exact pattern_uniform_explicit hδ C _ h2

/-- Recíproca: si la conclusión vale en `L ≥ 4` con `C ≥ 1`, entonces `50·C/δ ≤ (log L)^23`. -/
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

/-- Con otra cota de emisores, `S = L / exp (√(log L))`, el umbral baja un nivel:
basta `400·C/δ·log L ≤ exp (√(log L))`. No toca a `senders`: es la variante de definición. -/
theorem variante_sqrt {δ : ℝ} (hδ : 0 < δ) (C : ℕ) {L : ℝ} (hL : 1 < L)
    (h : 200 * C / δ * log L ≤ exp (Real.sqrt (log L))) :
    ∀ v d n s : ℕ,
      (v:ℝ) ≤ exp (δ * L / 1000) → (d:ℝ) ≤ L ^ C → (n:ℝ) ≤ L / exp (Real.sqrt (log L)) → s ≤ 3 →
      ((v * (d ^ n * v ^ s) : ℕ) : ℝ) ≤ exp (δ*L/100) := by
  have hL0 : 0 < L := zero_lt_one.trans hL
  refine concl_of_bound hδ C hL ?_
  have h1 : (C:ℝ) * log L ≤ δ / 200 * exp (Real.sqrt (log L)) := by
    have := (div_mul_eq_mul_div (200 * (C:ℝ)) δ (log L)).symm ▸ h
    rw [div_le_iff₀ hδ] at this
    linarith
  calc L / exp (Real.sqrt (log L)) * (C * log L)
      ≤ L / exp (Real.sqrt (log L)) * (δ / 200 * exp (Real.sqrt (log L))) :=
        mul_le_mul_of_nonneg_left h1 (by positivity)
    _ = δ / 200 * L := by field_simp

end Gate109
#print axioms Gate109.original
#print axioms Gate109.fila_N0
#print axioms Gate109.pattern_uniform_explicit
#print axioms Gate109.necessary
#print axioms Gate109.variante_sqrt
