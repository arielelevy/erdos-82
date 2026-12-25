import Conjectures.Erdos.P82.Part036

/-! Encargo 108. Fila 3 de la lista `exp₄`: `CBS.tilt_window` (Part008:1032).
Anexo: `Scale.log_power_large` (Part003:994), fila 3 si se cuentan las definiciones heredadas. -/
set_option maxRecDepth 8000
namespace Fila108
open Filter Real Bounty.Regular82 Bounty.Regular82.Scale Bounty.Regular82.CBS
noncomputable section

/-- Paso común: una ventana `W` con `6 W ≤ η · raw L 24` da la conclusión de `tilt_window`. -/
theorem window_suffices {W η L : ℝ} (hη : 0 < η) (hr : 0 < raw L 24)
    (hW : 6 * W ≤ η * raw L 24) :
    ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * W → |2 * (h / (senders L : ℝ)) - 1| ≤ η := by
  intro h hh
  have ht : 0 < (senders L : ℝ) := hr.trans_le (senders_low L)
  refine (tilt_angle ht hh).trans ((div_le_iff₀ ht).mpr ?_)
  linarith [mul_le_mul_of_nonneg_left (senders_low L) hη.le]

/-- `log_power_large` con umbral explícito en `n`. -/
theorem log_power_large_explicit (p : ℕ) (hp : p ≠ 0) (x : ℝ) (n : ℕ)
    (hn : ⌈exp (exp ((max x 0) ^ ((1:ℝ)/p)))⌉₊ ≤ n) : x ≤ log (log n) ^ p := by
  have h1 : exp (exp ((max x 0) ^ ((1:ℝ)/p))) ≤ (n:ℝ) := Nat.ceil_le.mp hn
  have h2 := (Real.le_log_iff_exp_le ((exp_pos _).trans_le h1)).mpr h1
  have h3 := (Real.le_log_iff_exp_le ((exp_pos _).trans_le h2)).mpr h2
  have h0 : (0:ℝ) ≤ max x 0 := le_max_right _ _
  calc x ≤ max x 0 := le_max_left _ _
    _ = ((max x 0) ^ ((1:ℝ)/p)) ^ p := by rw [one_div, Real.rpow_inv_natCast_pow h0 hp]
    _ ≤ _ := pow_le_pow_left₀ (rpow_nonneg h0 _) h3 p

/-- Umbral explícito de la fila. -/
def N₀ (A η : ℝ) : ℕ := ⌈exp (exp ((6*A/η) ^ ((1:ℝ)/56)))⌉₊

/-- `tilt_window` con `N₀` explícito, `L = log n`. -/
theorem tilt_window_N₀ {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) :
    ∀ n : ℕ, N₀ A η ≤ n →
      ∀ h : ℝ, |h - (senders (log n) : ℝ)/2| ≤ 3 * tol A (log n) →
        |2 * (h / (senders (log n) : ℝ)) - 1| ≤ η := by
  intro n hn
  have hA' := zero_lt_one.trans_le hA
  have hq : 0 < 6*A/η := by positivity
  have h1 : exp (exp ((6*A/η) ^ ((1:ℝ)/56))) ≤ (n:ℝ) := Nat.ceil_le.mp hn
  have h2 := (Real.le_log_iff_exp_le ((exp_pos _).trans_le h1)).mpr h1
  have hL : 0 < log (n:ℝ) := (exp_pos _).trans_le h2
  have he : 0 < log (log (n:ℝ)) :=
    (rpow_pos_of_pos hq _).trans_le ((Real.le_log_iff_exp_le hL).mpr h2)
  have hp := log_power_large_explicit 56 (by decide) (6*A/η) n
    (by rw [max_eq_left hq.le]; exact_mod_cast hn)
  refine window_suffices hη (by unfold raw; positivity) ?_
  calc 6 * tol A (log n) ≤ 6 * (A * raw (log n) 80) := by gcongr; exact tol_le hA hL he
    _ = 6*A * raw (log n) 80 := by ring
    _ ≤ (log (log n) ^ 56 * η) * raw (log n) 80 :=
      mul_le_mul_of_nonneg_right ((div_le_iff₀ hη).mp hp) (by unfold raw; positivity)
    _ = η * raw (log n) 24 := by unfold raw; field_simp

/-- Altura: `6A/η ≤ exp₂ X` da `N₀ ≤ ⌈exp₄ X⌉`. -/
theorem N₀_le_exp4 {A η X : ℝ} (hA : 1 ≤ A) (hη : 0 < η) (hX : 6*A/η ≤ exp (exp X)) :
    N₀ A η ≤ ⌈exp (exp (exp (exp X)))⌉₊ := by
  have hA' := zero_lt_one.trans_le hA
  have h1 : (1:ℝ) ≤ exp (exp X) := Real.one_le_exp (exp_pos X).le
  refine Nat.ceil_mono (exp_le_exp.mpr (exp_le_exp.mpr ?_))
  calc _ ≤ (exp (exp X)) ^ ((1:ℝ)/56) := rpow_le_rpow (by positivity) hX (by norm_num)
    _ ≤ (exp (exp X)) ^ (1:ℝ) := rpow_le_rpow_of_exponent_le h1 (by norm_num)
    _ = _ := rpow_one _

/-- Vía «constante»: si `6A/η ≤ exp X` (una exponencial menos), `N₀ ≤ ⌈exp₃ X⌉`. -/
theorem N₀_le_exp3 {A η X : ℝ} (hA : 1 ≤ A) (hη : 0 < η) (hX0 : 0 ≤ X)
    (hX : 6*A/η ≤ exp X) : N₀ A η ≤ ⌈exp (exp (exp X))⌉₊ := by
  have hA' := zero_lt_one.trans_le hA
  refine Nat.ceil_mono (exp_le_exp.mpr (exp_le_exp.mpr ?_))
  calc _ ≤ (exp X) ^ ((1:ℝ)/56) := rpow_le_rpow (by positivity) hX (by norm_num)
    _ ≤ (exp X) ^ (1:ℝ) := rpow_le_rpow_of_exponent_le (Real.one_le_exp hX0) (by norm_num)
    _ = _ := rpow_one _

/-- Vía «definición»: otra tolerancia, `e^{-√log(AL)}` en lugar de `(log(AL))^{-80}`. -/
def tolS (A L : ℝ) : ℝ := A * L * exp (-√(log (A * L)))

/-- Constante absoluta `2^48 · 48!`. -/
def K : ℝ := 2^48 * (Nat.factorial 48 : ℝ)

def N₁ (A η : ℝ) : ℕ := ⌈exp (exp ((2 * log (6*A*K/η)) ^ 2 + 1))⌉₊

/-- `y^48 ≤ K e^{y/2}`. -/
theorem pow48 {y : ℝ} (hy : 0 ≤ y) : y^48 ≤ K * exp (y/2) := by
  have h := Real.pow_div_factorial_le_exp (y/2) (by positivity) 48
  rw [div_le_iff₀ (by positivity), div_pow, div_le_iff₀ (by positivity)] at h
  unfold K; linarith

/-- La misma conclusión con `tolS`: el umbral en `log L` pasa a ser polinomial en `log (A/η)`. -/
theorem tiltS_window_N₁ {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) :
    ∀ n : ℕ, N₁ A η ≤ n →
      ∀ h : ℝ, |h - (senders (log n) : ℝ)/2| ≤ 3 * tolS A (log n) →
        |2 * (h / (senders (log n) : ℝ)) - 1| ≤ η := by
  intro n hn
  have hA' := zero_lt_one.trans_le hA
  have hK : 0 < K := by unfold K; positivity
  have h1 : exp (exp ((2 * log (6*A*K/η)) ^ 2 + 1)) ≤ (n:ℝ) := Nat.ceil_le.mp hn
  have h2 := (Real.le_log_iff_exp_le ((exp_pos _).trans_le h1)).mpr h1
  generalize log (n:ℝ) = L at h2 ⊢
  have hL : 0 < L := (exp_pos _).trans_le h2
  have h3 := (Real.le_log_iff_exp_le hL).mpr h2
  have he : 0 < log L := by nlinarith [sq_nonneg (2 * log (6*A*K/η))]
  set y := √(log L) with hy
  have hy0 : 0 ≤ y := Real.sqrt_nonneg _
  have hyy : y^2 = log L := Real.sq_sqrt he.le
  have h4 : 2 * log (6*A*K/η) ≤ y := Real.le_sqrt_of_sq_le (by linarith)
  have h5 : 6*A*K/η ≤ exp (y/2) :=
    (Real.log_le_iff_le_exp (by positivity)).mp (by linarith)
  have h6 : 6*A*K ≤ exp (y/2) * η := (div_le_iff₀ hη).mp h5
  have h7 : 6*A*(log L)^24 ≤ η * exp y := by
    calc 6*A*(log L)^24 = 6*A*y^48 := by rw [← hyy]; ring
      _ ≤ 6*A*(K * exp (y/2)) := by gcongr; exact pow48 hy0
      _ = (6*A*K) * exp (y/2) := by ring
      _ ≤ (exp (y/2) * η) * exp (y/2) := by gcongr
      _ = η * (exp (y/2) * exp (y/2)) := by ring
      _ = _ := by rw [← exp_add]; ring_nf
  have h8 : tolS A L ≤ A * L * exp (-y) := by
    unfold tolS
    have : y ≤ √(log (A*L)) :=
      Real.sqrt_le_sqrt (Real.log_le_log hL (le_mul_of_one_le_left hL.le hA))
    gcongr
  refine window_suffices hη (by unfold raw; positivity) ?_
  calc 6 * tolS A L ≤ 6 * (A * L * exp (-y)) := by gcongr
    _ = (6*A*(log L)^24) * (L * exp (-y) / (log L)^24) := by field_simp
    _ ≤ (η * exp y) * (L * exp (-y) / (log L)^24) := by gcongr
    _ = η * (L / (log L)^24) * (exp y * exp (-y)) := by ring
    _ = η * raw L 24 := by rw [← exp_add, add_neg_cancel, exp_zero, mul_one]; rfl

/-- Altura con `tolS`: `6AK/η ≤ exp₂ X`, `X ≥ 0`, da `N₁ ≤ ⌈exp₃ (2X+2)⌉`. -/
theorem N₁_le_exp3 {A η X : ℝ} (hA : 1 ≤ A) (hη : 0 < η) (hη1 : η ≤ 1) (hX0 : 0 ≤ X)
    (hX : 6*A*K/η ≤ exp (exp X)) : N₁ A η ≤ ⌈exp (exp (exp (2*X+2)))⌉₊ := by
  have hA' := zero_lt_one.trans_le hA
  have hK : 1 ≤ K := by unfold K; norm_num [Nat.factorial]
  have hq : 1 ≤ 6*A*K/η := by
    rw [le_div_iff₀ hη]; nlinarith [mul_le_mul hA hK (by norm_num) hA'.le]
  have hl0 : 0 ≤ log (6*A*K/η) := Real.log_nonneg hq
  have hl : log (6*A*K/η) ≤ exp X := (Real.log_le_iff_le_exp (by linarith)).mpr hX
  refine Nat.ceil_mono (exp_le_exp.mpr (exp_le_exp.mpr ?_))
  have h1 : (2 * log (6*A*K/η))^2 ≤ 4 * exp (2*X) := by
    calc _ ≤ (2 * exp X)^2 := by gcongr
      _ = 4 * exp (2*X) := by rw [mul_pow, ← Real.exp_nat_mul]; norm_num
  have h2 : (1:ℝ) ≤ exp (2*X) := Real.one_le_exp (by linarith)
  have h3 : (5:ℝ) ≤ exp 2 := by
    have := Real.exp_one_gt_d9
    have h : exp (2:ℝ) = exp 1 * exp 1 := by rw [← exp_add]; norm_num
    nlinarith
  rw [exp_add]
  nlinarith

/-- Control: `N₀` recupera el enunciado de Howe en `n`. -/
theorem tilt_window_nat {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) :
    ∀ᶠ n : ℕ in atTop, ∀ h : ℝ, |h - (senders (log n) : ℝ)/2| ≤ 3 * tol A (log n) →
      |2 * (h / (senders (log n) : ℝ)) - 1| ≤ η :=
  (eventually_ge_atTop (N₀ A η)).mono (tilt_window_N₀ hA hη)

end
end Fila108

#print axioms Fila108.log_power_large_explicit
#print axioms Fila108.tilt_window_N₀
#print axioms Fila108.N₀_le_exp4
#print axioms Fila108.N₀_le_exp3
#print axioms Fila108.tiltS_window_N₁
#print axioms Fila108.N₁_le_exp3
#print axioms Fila108.tilt_window_nat
