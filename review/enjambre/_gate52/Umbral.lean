import Conjectures.Erdos.P82.Part036

open Real Filter

namespace Gate52

/-- `Ent.choose_depth` (Part008:417) con el testigo acotado. -/
theorem choose_depth_explicit {C l D ε : ℝ} (hD : 0 < D) (hε : 0 < ε) (hC : 1 ≤ C) (hl : 0 < l) :
    ∃ j : ℕ, (j : ℝ) ≤ max 0 (100 * C / l * log (4 * D / ε)) + 1 ∧
      2*D*exp (-(1/(100*C))*l*j) ≤ ε/2 := by
  have hC' : 0 < C := by linarith
  set x := max 0 (100 * C / l * log (4 * D / ε)) with hx
  have hx0 : 0 ≤ x := le_max_left _ _
  refine ⟨⌈x⌉₊, (Nat.ceil_lt_add_one hx0).le, ?_⟩
  have hj : x ≤ (⌈x⌉₊ : ℝ) := Nat.le_ceil x
  have h1 : 100 * C / l * log (4 * D / ε) ≤ (⌈x⌉₊ : ℝ) := (le_max_right _ _).trans hj
  have hpos : 0 < 100 * C / l := by positivity
  have h2 : log (4 * D / ε) ≤ (1/(100*C))*l*(⌈x⌉₊ : ℝ) := by
    have h3 := mul_le_mul_of_nonneg_left h1 (show 0 ≤ (1/(100*C))*l by positivity)
    have h4 : (1/(100*C))*l * (100 * C / l * log (4 * D / ε)) = log (4 * D / ε) := by
      field_simp
    linarith
  have h5 : exp (-(1/(100*C))*l*(⌈x⌉₊ : ℝ)) ≤ ε / (4 * D) := by
    have h6 : exp (-(1/(100*C))*l*(⌈x⌉₊ : ℝ)) ≤ exp (-log (4 * D / ε)) :=
      exp_le_exp.mpr (by linarith)
    have h7 : exp (-log (4 * D / ε)) = ε / (4 * D) := by
      rw [exp_neg, exp_log (by positivity), inv_div]
    linarith
  have h8 := mul_le_mul_of_nonneg_left h5 (show 0 ≤ 2 * D by positivity)
  have h9 : 2 * D * (ε / (4 * D)) = ε / 2 := by field_simp; ring
  linarith

open Bounty.Regular82.Support82 in
/-- `Support82.choose_budget` (Part009:1189) con `α`, `u` y el umbral en `L` explícitos. -/
theorem choose_budget_explicit {A ξ δ : ℝ} {g : ℕ} (hA : 0 < A) (hξ : 0 < ξ) (hδ : 0 < δ)
    (hd : δ ≤ ξ / 100) (hg : g * δ ≤ ξ / 100) :
    0 < δ / (20000 * (4000 * A / δ)) ∧
    ∀ L : ℝ,
      max (max 1 (2 / (δ / (20000 * (4000 * A / δ)))))
        (max (20000 * (2 * A + 1) / ξ ^ 2)
          (exp 1 * (2 * A + 1) ^ ⌈(12 * A + 2 * ξ) / ξ⌉₊ + 1)) ≤ L →
      Budget A ξ δ L g ⌈(12 * A + 2 * ξ) / ξ⌉₊ ⌊δ / (20000 * (4000 * A / δ)) * L⌋₊ := by
  set d := 4000 * A / δ with hdd
  have hd0 : 0 < d := by positivity
  set α := δ / (20000 * d) with hαd
  have hα : 0 < α := by positivity
  set u := ⌈(12 * A + 2 * ξ) / ξ⌉₊ with hu
  refine ⟨hα, fun L hN => ?_⟩
  have hL : 1 ≤ L := (le_max_left _ _).trans ((le_max_left _ _).trans hN)
  have hαL : 2 / α ≤ L := (le_max_right _ _).trans ((le_max_left _ _).trans hN)
  have hlin : 20000 * (2 * A + 1) / ξ ^ 2 ≤ L := (le_max_left _ _).trans ((le_max_right _ _).trans hN)
  have hb : exp 1 * (2 * A + 1) ^ u + 1 ≤ L := (le_max_right _ _).trans ((le_max_right _ _).trans hN)
  have hL0 : 0 < L := lt_of_lt_of_le zero_lt_one hL
  refine ⟨hA, hξ, hδ, hd, hg, (div_le_iff₀ hξ).mp (Nat.le_ceil _), hL, Nat.le_floor ?_,
    ⟨d, hd0.le, ?_⟩, ?_, ?_⟩
  · push_cast
    rw [mul_comm]
    exact (div_le_iff₀ hα).mp hαL
  · have hdec : exp (-d) ≤ 1 / d := by
      rw [exp_neg, ← one_div]
      exact one_div_le_one_div_of_le hd0
        ((le_add_of_nonneg_right zero_le_one).trans (add_one_le_exp d))
    calc
      _ ≤ 2 * A * L * (1 / d) + 10 * (α * L) * d := by
        gcongr
        exact Nat.floor_le (by positivity)
      _ = _ := by
        have he : α * d = δ / 20000 := by rw [hαd]; field_simp
        have he' : A / d = δ / 4000 := by rw [hdd]; field_simp
        linear_combination 10 * L * he + 2 * L * he'
  · have hq := Real.quadratic_le_exp_of_nonneg (show 0 ≤ ξ * L / 100 by positivity)
    have h1 : 20000 * (2 * A + 1) ≤ L * ξ ^ 2 := (div_le_iff₀ (by positivity)).mp hlin
    have h2 := mul_le_mul_of_nonneg_right h1 hL0.le
    have h3 : 0 ≤ ξ * L / 100 := by positivity
    nlinarith [h2, hq, h3]
  · calc
      _ ≤ exp 1 * ((2 * A + 1) * L)^u + L^u := by
        exact add_le_add (mul_le_mul_of_nonneg_left (pow_le_pow_left₀
          (by positivity) (by linarith only [hL]) u) (exp_pos _).le) (one_le_pow₀ hL)
      _ = (exp 1 * (2 * A + 1)^u + 1) * L^u := by rw [mul_pow]; ring
      _ ≤ L * L^u := mul_le_mul_of_nonneg_right hb (pow_nonneg (zero_le_one.trans hL) _)
      _ = _ := (pow_succ' L u).symm

/-- La forma `∃ N₀` pedida, y de ella el `∀ᶠ` original. -/
theorem choose_budget_of_explicit {A ξ δ : ℝ} {g : ℕ} (hA : 0 < A) (hξ : 0 < ξ) (hδ : 0 < δ)
    (hd : δ ≤ ξ / 100) (hg : g * δ ≤ ξ / 100) :
    ∃ (α : ℝ) (u : ℕ), 0 < α ∧
      ∀ᶠ L : ℝ in atTop, Bounty.Regular82.Support82.Budget A ξ δ L g u ⌊α * L⌋₊ := by
  obtain ⟨hα, h⟩ := choose_budget_explicit hA hξ hδ hd hg
  exact ⟨_, _, hα, (eventually_ge_atTop _).mono h⟩

end Gate52

#print axioms Gate52.choose_depth_explicit
#print axioms Gate52.choose_budget_explicit
#print axioms Gate52.choose_budget_of_explicit
