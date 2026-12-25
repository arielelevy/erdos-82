import Conjectures.Erdos.P82.Part036

/-! Encargo 106: umbral explícito de `Scale.log_power_large` (Part003:994). -/
set_option maxRecDepth 8000
namespace Fila106
open Real Filter
noncomputable section

/-- Umbral en `L`: `exp (x₊^(1/p))`. -/
def L0 (p : ℕ) (x : ℝ) : ℝ := exp ((max x 0) ^ ((1:ℝ)/p))
/-- Umbral en `n`, con `L = log n`. -/
def N0 (p : ℕ) (x : ℝ) : ℕ := ⌈exp (L0 p x)⌉₊

theorem root_pow {p : ℕ} (hp : p ≠ 0) {y : ℝ} (hy : 0 ≤ y) :
    (y ^ ((1:ℝ)/p)) ^ p = y := by
  rw [one_div]; exact Real.rpow_inv_natCast_pow hy hp

/-- Forma puntual en `L` real. -/
theorem log_power_large_real {p : ℕ} (hp : p ≠ 0) {x L : ℝ} (h : L0 p x ≤ L) :
    x ≤ log L ^ p := by
  have hL : 0 < L := (exp_pos _).trans_le h
  have hr : (max x 0) ^ ((1:ℝ)/p) ≤ log L := (Real.le_log_iff_exp_le hL).mpr h
  calc x ≤ max x 0 := le_max_left _ _
    _ = ((max x 0) ^ ((1:ℝ)/p)) ^ p := (root_pow hp (le_max_right _ _)).symm
    _ ≤ _ := pow_le_pow_left₀ (rpow_nonneg (le_max_right _ _) _) hr p

/-- Versión con `N₀` natural explícito, `L = log n`. -/
theorem log_power_large_explicit (p : ℕ) (hp : p ≠ 0) (x : ℝ) :
    ∃ N₀ : ℕ, N₀ = ⌈exp (exp ((max x 0) ^ ((1:ℝ)/p)))⌉₊ ∧
      ∀ n : ℕ, N₀ ≤ n → x ≤ log (log n) ^ p := by
  refine ⟨N0 p x, rfl, fun n hn => log_power_large_real hp ?_⟩
  have h1 : exp (L0 p x) ≤ (n:ℝ) := (Nat.le_ceil _).trans (by exact_mod_cast hn)
  exact (Real.le_log_iff_exp_le ((exp_pos _).trans_le h1)).mpr h1

/-- Mismo tipo que el original, desde el umbral explícito. -/
theorem log_power_large_again : type_of% @Bounty.Regular82.Scale.log_power_large :=
  fun p hp x => (eventually_ge_atTop (L0 p x)).mono fun _ h => log_power_large_real hp h

/-- El umbral es exacto en `L ≥ 1`. -/
theorem threshold_iff {p : ℕ} (hp : p ≠ 0) {x L : ℝ} (hx : 0 ≤ x) (hL : 1 ≤ L) :
    x ≤ log L ^ p ↔ L0 p x ≤ L := by
  refine ⟨fun h => ?_, log_power_large_real hp⟩
  have he : 0 ≤ log L := Real.log_nonneg hL
  apply (Real.le_log_iff_exp_le (by linarith)).mp
  rw [max_eq_left hx]
  exact (pow_le_pow_iff_left₀ (rpow_nonneg hx _) he hp).mp ((root_pow hp hx).le.trans h)

/-- El umbral es exacto en `n ≥ 3`. -/
theorem threshold_iff_nat {p : ℕ} (hp : p ≠ 0) {x : ℝ} (hx : 0 ≤ x) {n : ℕ} (hn : 3 ≤ n) :
    x ≤ log (log n) ^ p ↔ N0 p x ≤ n := by
  have hn' : (3:ℝ) ≤ n := by exact_mod_cast hn
  have h0 : (0:ℝ) < n := by linarith
  have h1 : 1 ≤ log (n:ℝ) :=
    (Real.le_log_iff_exp_le h0).mpr (by linarith [Real.exp_one_lt_d9])
  rw [threshold_iff hp hx h1, Real.le_log_iff_exp_le h0, N0, Nat.ceil_le]

/-- Si `x = exp₂ X`, el umbral es exactamente `⌈exp₄ (X - log p)⌉`. -/
theorem N0_exp2 {p : ℕ} (hp : p ≠ 0) (X : ℝ) :
    N0 p (exp (exp X)) = ⌈exp (exp (exp (exp (X - log p))))⌉₊ := by
  have hp' : (0:ℝ) < p := by exact_mod_cast Nat.pos_of_ne_zero hp
  unfold N0 L0
  rw [max_eq_left (exp_pos _).le, ← Real.exp_mul, Real.exp_sub, Real.exp_log hp', mul_one_div]

/-- Si `x = exp X`, el umbral es exactamente `⌈exp₃ (X / p)⌉`. -/
theorem N0_exp1 (p : ℕ) (X : ℝ) :
    N0 p (exp X) = ⌈exp (exp (exp (X / p)))⌉₊ := by
  unfold N0 L0
  rw [max_eq_left (exp_pos _).le, ← Real.exp_mul, mul_one_div]

theorem N0_mono (p : ℕ) {x y : ℝ} (h : x ≤ y) : N0 p x ≤ N0 p y := by
  unfold N0 L0
  exact Nat.ceil_mono (exp_le_exp.mpr (exp_le_exp.mpr
    (rpow_le_rpow (le_max_right _ _) (max_le_max_right 0 h) (by positivity))))

/-- Cota superior de altura cuatro. -/
theorem N0_le_exp4 {p : ℕ} (hp : p ≠ 0) {x X : ℝ} (h : x ≤ exp (exp X)) :
    N0 p x ≤ ⌈exp (exp (exp (exp (X - log p))))⌉₊ := (N0_mono p h).trans (N0_exp2 hp X).le

/-- Cota inferior de altura cuatro: ningún umbral válido es menor. -/
theorem exp4_le_of_valid {p : ℕ} (hp : p ≠ 0) {x X : ℝ} (h : exp (exp X) ≤ x) {N : ℕ}
    (hN : 3 ≤ N) (hv : ∀ n : ℕ, N ≤ n → x ≤ log (log n) ^ p) :
    ⌈exp (exp (exp (exp (X - log p))))⌉₊ ≤ N :=
  (N0_exp2 hp X).ge.trans ((N0_mono p h).trans
    ((threshold_iff_nat hp ((exp_pos _).le.trans h) hN).mp (hv N le_rfl)))

/-- Con `x ≤ exp X`, alcanza altura tres. -/
theorem N0_le_exp3 (p : ℕ) {x X : ℝ} (h : x ≤ exp X) :
    N0 p x ≤ ⌈exp (exp (exp (X / p)))⌉₊ := (N0_mono p h).trans (N0_exp1 p X).le

/-- Con `p ≥ exp X` y `x ≤ exp₂ X`, el umbral es a lo sumo `⌈exp₃ 1⌉`. -/
theorem N0_large_power {p : ℕ} (hp : p ≠ 0) {x X : ℝ} (h : x ≤ exp (exp X))
    (hpX : exp X ≤ p) : N0 p x ≤ ⌈exp (exp (exp 1))⌉₊ := by
  have hp' : (0:ℝ) < p := by exact_mod_cast Nat.pos_of_ne_zero hp
  refine (N0_le_exp3 p h).trans (Nat.ceil_mono ?_)
  exact exp_le_exp.mpr (exp_le_exp.mpr (exp_le_exp.mpr ((div_le_one hp').mpr hpX)))

end
end Fila106

#print axioms Fila106.log_power_large_real
#print axioms Fila106.log_power_large_explicit
#print axioms Fila106.log_power_large_again
#print axioms Fila106.threshold_iff
#print axioms Fila106.threshold_iff_nat
#print axioms Fila106.N0_exp2
#print axioms Fila106.N0_exp1
#print axioms Fila106.N0_le_exp4
#print axioms Fila106.exp4_le_of_valid
#print axioms Fila106.N0_le_exp3
#print axioms Fila106.N0_large_power
