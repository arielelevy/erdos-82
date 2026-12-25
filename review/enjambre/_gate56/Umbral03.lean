import Conjectures.Erdos.P82.Part036

/-! Encargo 56. Primer eslabón de la cadena de `∀ᶠ` de `four_at_once` (Flat03.lean:404-408), con `N₀` explícito:
los cuatro filtros elementales (`1 < n`, los dos `power_cost` y los dos `err_vanishes`). -/
namespace Bounty.Regular82.Pool
noncomputable section
open Real Filter
open scoped Classical

/-- Copia literal de las definiciones de Flat03.lean:305-309. -/
def capL (σ D : ℝ) : ℝ := min 1 (σ/4096 / (4 * D * log 2))
def depth (H σ D : ℝ) : ℕ := ⌈100 * H * log 8 / capL σ D⌉₊
def xi (H σ D : ℝ) : ℝ := 1 / (128 * (2:ℝ) ^ (2 * depth H σ D))
theorem xi_pos (H σ D : ℝ) : 0 < xi H σ D := by unfold xi; positivity

/-- `power_cost` (Part014:1265) con umbral explícito `n ≥ exp (2 log K / α)`. -/
theorem power_cost_explicit {α K : ℝ} (hα : 0 < α) (hK : 0 < K) {n : ℕ}
    (hn : exp (2 * log K / α) ≤ n) : K * power n α ≤ power n (α/2) := by
  have hl : 2 * log K / α ≤ log n := by
    rw [← Real.log_exp (2 * log K / α)]
    exact Real.log_le_log (exp_pos _) hn
  have h := (div_le_iff₀ hα).mp hl
  unfold power
  nth_rw 1 [← Real.exp_log hK]
  rw [← exp_add, Real.exp_le_exp]
  linarith

/-- `err_vanishes` (Part015:1551) con umbral explícito: doble exponencial en `(log (1/ε))^(1/M)`. -/
theorem err_lt_explicit {M ε : ℝ} (hM : 0 < M) (hε : 0 < ε) (hε1 : ε < 1) {n : ℕ}
    (hn : exp (exp ((log (1/ε)) ^ (1/M) + 1)) ≤ n) : err n M < ε := by
  have hL : 0 ≤ log (1/ε) := Real.log_nonneg (by rw [le_div_iff₀ hε]; linarith)
  set t := (log (1/ε)) ^ (1/M) with ht
  have ht0 : 0 ≤ t := Real.rpow_nonneg hL _
  have h1 : exp (t + 1) ≤ log n := by
    rw [← Real.log_exp (exp (t + 1))]
    exact Real.log_le_log (exp_pos _) hn
  have h2 : t + 1 ≤ log (log n) := by
    rw [← Real.log_exp (t + 1)]
    exact Real.log_le_log (exp_pos _) h1
  have h3 : t ^ M < (log (log n)) ^ M := Real.rpow_lt_rpow ht0 (by linarith) hM
  have h4 : t ^ M = log (1/ε) := by
    rw [ht, ← Real.rpow_mul hL, one_div_mul_cancel hM.ne', Real.rpow_one]
  unfold err
  calc exp (-(log (log (n:ℝ))) ^ M) < exp (-(log (1/ε))) := by
        rw [Real.exp_lt_exp]; linarith
    _ = ε := by
        rw [one_div, Real.log_inv, neg_neg, Real.exp_log hε]

/-- Los cinco filtros elementales de `four_at_once` (Flat03.lean:404-408) valen desde un `N₀` explícito. -/
def N0 (ρ σ M H D : ℝ) : ℝ :=
  max (max 2 (exp (2 * log 4 / (σ/1024))))
    (max (exp (2 * log 6 / (2 * xi H σ D)))
      (max (exp (exp ((log (1/ρ)) ^ (1/M) + 1))) (exp (exp ((log 1000) ^ (1/M) + 1)))))

theorem four_elementary_explicit {ρ σ M H D : ℝ} (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ)
    (hM : 0 < M) {n : ℕ} (hn : N0 ρ σ M H D ≤ n) :
    1 < n ∧ 4 * power n (σ/1024) ≤ power n (σ/1024/2) ∧
    6 * power n (2 * xi H σ D) ≤ power n (2 * xi H σ D / 2) ∧
    err n M < ρ ∧ err n M < 1/1000 := by
  unfold N0 at hn
  have a1 := (le_max_left _ _).trans hn
  have a2 := (le_max_right _ _).trans hn
  have b1 := (le_max_left _ _).trans a1
  have b2 := (le_max_right _ _).trans a1
  have c1 := (le_max_left _ _).trans a2
  have c2 := (le_max_right _ _).trans a2
  have d1 := (le_max_left _ _).trans c2
  have d2 := (le_max_right _ _).trans c2
  have hx := xi_pos H σ D
  refine ⟨?_, power_cost_explicit (by positivity) (by norm_num) b2,
    power_cost_explicit (by positivity) (by norm_num) c1,
    err_lt_explicit hM hρ (by linarith) d1, ?_⟩
  · have : (2:ℝ) ≤ n := b1
    have : (2:ℕ) ≤ n := by exact_mod_cast this
    omega
  · refine err_lt_explicit hM (by norm_num) (by norm_num) ?_
    rw [show (1:ℝ)/(1/1000) = 1000 by norm_num]
    exact d2
end
end Bounty.Regular82.Pool
#print axioms Bounty.Regular82.Pool.power_cost_explicit
#print axioms Bounty.Regular82.Pool.err_lt_explicit
#print axioms Bounty.Regular82.Pool.four_elementary_explicit
