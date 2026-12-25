import Conjectures.Erdos.P82.Part036

/-!
Encargo 50: `prior_density` (Part013:235) con umbral explícito.
Original: `∀ᶠ L in atTop, ∀ K, 0 < K → K ≤ exp (a*L/(log L)^4) → 2^(d+1)*log K ≤ δ*L/8`.
-/
namespace Umbral50
open Real Filter

/-- Núcleo: basta `0 < L`, `0 < log L` y `8*2^(d+1)*a/δ ≤ (log L)^4`. -/
theorem prior_density_core {δ : ℝ} (hδ : 0 < δ) (d : ℕ) (a L : ℝ)
    (hL : 0 < L) (he : 0 < log L) (h : 8*(2:ℝ)^(d+1)*a/δ ≤ (log L)^4) :
    ∀ K : ℝ, 0 < K → K ≤ exp (a*L/(log L)^4) →
      (2:ℝ)^(d+1)*log K ≤ δ*L/8 := by
  intro K hK hK'
  have hx := mul_le_mul_of_nonneg_right ((div_le_iff₀ hδ).mp h) hL.le
  have hk := (log_le_iff_le_exp hK).mpr hK'
  apply (mul_le_mul_of_nonneg_left hk (by positivity : 0 ≤ (2:ℝ)^(d+1))).trans
  rw [← mul_div_assoc,div_le_iff₀ (by positivity)]
  linarith only [hx]

/-- Umbral simple: `N₀ = exp (max 1 (8·2^(d+1)·a/δ))`. -/
theorem prior_density_explicit {δ : ℝ} (hδ : 0 < δ) (d : ℕ) (a : ℝ) :
    ∃ N₀ : ℝ, N₀ ≤ exp (max 1 (8*(2:ℝ)^(d+1)*a/δ)) ∧
      ∀ L : ℝ, N₀ ≤ L → ∀ K : ℝ, 0 < K → K ≤ exp (a*L/(log L)^4) →
        (2:ℝ)^(d+1)*log K ≤ δ*L/8 := by
  refine ⟨exp (max 1 (8*(2:ℝ)^(d+1)*a/δ)), le_rfl, ?_⟩
  intro L hLN
  have hL : 0 < L := (exp_pos _).trans_le hLN
  have hlog : max 1 (8*(2:ℝ)^(d+1)*a/δ) ≤ log L := (le_log_iff_exp_le hL).mpr hLN
  have h1 : (1:ℝ) ≤ log L := (le_max_left _ _).trans hlog
  have hB : 8*(2:ℝ)^(d+1)*a/δ ≤ log L := (le_max_right _ _).trans hlog
  have h4 : log L ≤ (log L)^4 := le_self_pow₀ h1 (by norm_num)
  exact prior_density_core hδ d a L hL (by linarith) (hB.trans h4)

/-- Umbral fino (raíz cuarta): `N₀ = exp (max 1 ((max 0 B)^(1/4)))`, `B = 8·2^(d+1)·a/δ`. -/
theorem prior_density_explicit_root {δ : ℝ} (hδ : 0 < δ) (d : ℕ) (a : ℝ) :
    ∃ N₀ : ℝ, N₀ ≤ exp (max 1 ((max 0 (8*(2:ℝ)^(d+1)*a/δ)) ^ ((1:ℝ)/4))) ∧
      ∀ L : ℝ, N₀ ≤ L → ∀ K : ℝ, 0 < K → K ≤ exp (a*L/(log L)^4) →
        (2:ℝ)^(d+1)*log K ≤ δ*L/8 := by
  refine ⟨exp (max 1 ((max 0 (8*(2:ℝ)^(d+1)*a/δ)) ^ ((1:ℝ)/4))), le_rfl, ?_⟩
  intro L hLN
  set B : ℝ := 8*(2:ℝ)^(d+1)*a/δ with hBdef
  have hL : 0 < L := (exp_pos _).trans_le hLN
  have hlog : max 1 ((max 0 B) ^ ((1:ℝ)/4)) ≤ log L := (le_log_iff_exp_le hL).mpr hLN
  have h1 : (1:ℝ) ≤ log L := (le_max_left _ _).trans hlog
  have hr : (max 0 B) ^ ((1:ℝ)/4) ≤ log L := (le_max_right _ _).trans hlog
  have h0 : (0:ℝ) ≤ max 0 B := le_max_left _ _
  have hr0 : (0:ℝ) ≤ (max 0 B) ^ ((1:ℝ)/4) := rpow_nonneg h0 _
  have h4 : ((max 0 B) ^ ((1:ℝ)/4))^4 ≤ (log L)^4 := pow_le_pow_left₀ hr0 hr 4
  have heq : ((max 0 B) ^ ((1:ℝ)/4))^4 = max 0 B := by
    rw [← rpow_natCast, ← rpow_mul h0]; norm_num
  rw [heq] at h4
  exact prior_density_core hδ d a L hL (by linarith) ((le_max_right _ _).trans h4)

/-- La versión explícita devuelve el `∀ᶠ` original. -/
theorem prior_density_of_explicit {δ : ℝ} (hδ : 0 < δ) (d : ℕ) (a : ℝ) :
    ∀ᶠ L : ℝ in atTop, ∀ K : ℝ, 0 < K → K ≤ exp (a*L/(log L)^4) →
      (2:ℝ)^(d+1)*log K ≤ δ*L/8 := by
  obtain ⟨N₀, -, h⟩ := prior_density_explicit_root hδ d a
  exact eventually_atTop.mpr ⟨N₀, h⟩

/-- Mismo tipo que el original de Howe. -/
example {δ : ℝ} (hδ : 0 < δ) (d : ℕ) (a : ℝ) :=
  (Bounty.Regular82.CBS.prior_density hδ d a).and (prior_density_of_explicit hδ d a)

/-- `Ent.choose_depth` (Part008:417) con testigo acotado: `j ≤ max 0 X + 1`,
`X = -log (ε/2/(2D)) / (l/(100C))`. -/
theorem choose_depth_explicit {C l D ε : ℝ} (hD : 0 < D) (hε : 0 < ε) (hC : 1 ≤ C) (hl : 0 < l) :
    ∃ j : ℕ, (j:ℝ) ≤ max 0 ((-log (ε / 2 / (2*D))) / ((1/(100*C))*l)) + 1 ∧
      2*D*exp (-(1/(100*C))*l*j) ≤ ε/2 := by
  have hC' : 0 < C := by linarith
  have hc : 0 < (1/(100*C))*l := by positivity
  set X : ℝ := (-log (ε / 2 / (2*D))) / ((1/(100*C))*l) with hX
  have h0 : (0:ℝ) ≤ max 0 X := le_max_left _ _
  refine ⟨⌊max 0 X⌋₊ + 1, ?_, ?_⟩
  · push_cast
    linarith [Nat.floor_le h0]
  · have hj : X < ((⌊max 0 X⌋₊ + 1 : ℕ) : ℝ) := by
      push_cast
      exact (le_max_right 0 X).trans_lt (Nat.lt_floor_add_one _)
    rw [mul_comm, ← le_div_iff₀ (by positivity : 0 < 2*D)]
    rw [← log_le_log_iff (exp_pos _) (by positivity),log_exp]
    have h := (div_lt_iff₀ hc).mp hj
    linarith

end Umbral50

#print axioms Umbral50.prior_density_core
#print axioms Umbral50.prior_density_explicit
#print axioms Umbral50.prior_density_explicit_root
#print axioms Umbral50.prior_density_of_explicit
#print axioms Umbral50.choose_depth_explicit
