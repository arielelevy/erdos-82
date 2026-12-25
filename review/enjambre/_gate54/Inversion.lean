import Mathlib

/-!
Encargo 54 del enjambre (24/12/2026): inversión abstracta «umbral `N(C)` ⟹ tasa».

Si `f n ≥ C · log n` para todo `C ≥ C₀` y todo `n ≥ exp₄(K · C⁵ · (log C)⁶)`, entonces
`f n ≥ c · log n · (log₄ n)^{1/5} / (log₅ n)^{6/5}` para todo `n ≥ n₀`, con `c = 1 / max K 1`.
Sin hipótesis sobre el signo de `K` ni de `C₀`.
-/

open Filter

namespace Gate54

/-- `a · y^{1/5} / (log y)^{6/5} → ∞`. -/
theorem tendsto_C (a : ℝ) (ha : 0 < a) :
    Tendsto (fun y : ℝ => a * y ^ (1 / 5 : ℝ) / (Real.log y) ^ (6 / 5 : ℝ)) atTop atTop := by
  have h1 : Tendsto (fun t : ℝ => Real.exp ((1 / 5 : ℝ) * t) / t ^ (6 / 5 : ℝ)) atTop atTop :=
    tendsto_exp_mul_div_rpow_atTop (6 / 5) (1 / 5) (by norm_num)
  have h2 := (h1.comp Real.tendsto_log_atTop).const_mul_atTop ha
  refine h2.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with y hy
  simp only [Function.comp_apply]
  rw [Real.rpow_def_of_pos hy, mul_comm (Real.log y) (1 / 5), mul_div_assoc]

/-- La desigualdad clave, sin filtros: con `C = a·y^{1/5}/(log y)^{6/5}`, `a = 1/max K 1`,
`y ≥ 1`, `log y ≥ 1` y `C ≥ 1`, vale `K·C⁵·(log C)⁶ ≤ y`. -/
theorem clave (K y : ℝ) (hy1 : 1 ≤ y) (hl1 : 1 ≤ Real.log y)
    (hC1 : 1 ≤ 1 / max K 1 * y ^ (1 / 5 : ℝ) / (Real.log y) ^ (6 / 5 : ℝ)) :
    K * (1 / max K 1 * y ^ (1 / 5 : ℝ) / (Real.log y) ^ (6 / 5 : ℝ)) ^ 5 *
      (Real.log (1 / max K 1 * y ^ (1 / 5 : ℝ) / (Real.log y) ^ (6 / 5 : ℝ))) ^ 6 ≤ y := by
  have hKm1 : 1 ≤ max K 1 := le_max_right _ _
  have hKK : K ≤ max K 1 := le_max_left _ _
  have hy0 : 0 ≤ y := by linarith
  have hl0 : 0 ≤ Real.log y := by linarith
  have hu5 : (y ^ (1 / 5 : ℝ)) ^ (5 : ℕ) = y := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hy0]; norm_num
  have hv5 : ((Real.log y) ^ (6 / 5 : ℝ)) ^ (5 : ℕ) = (Real.log y) ^ (6 : ℕ) := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hl0, ← Real.rpow_natCast]; norm_num
  have hu1 : 1 ≤ y ^ (1 / 5 : ℝ) := Real.one_le_rpow hy1 (by norm_num)
  have hv1 : 1 ≤ (Real.log y) ^ (6 / 5 : ℝ) := Real.one_le_rpow hl1 (by norm_num)
  generalize max K 1 = Km at *
  generalize y ^ (1 / 5 : ℝ) = u at *
  generalize (Real.log y) ^ (6 / 5 : ℝ) = v at *
  generalize hl : Real.log y = l at *
  have hKm0 : 0 < Km := by linarith
  have ha0 : 0 < 1 / Km := by positivity
  have ha1 : 1 / Km ≤ 1 := by rw [div_le_one hKm0]; exact hKm1
  have huy : u ≤ y := by
    calc u = u ^ 1 := (pow_one u).symm
      _ ≤ u ^ 5 := pow_le_pow_right₀ hu1 (by norm_num)
      _ = y := hu5
  generalize hC : 1 / Km * u / v = C at *
  have hCy : C ≤ y := by
    have h1 : C ≤ 1 / Km * u := by
      rw [← hC]; exact div_le_self (by positivity) hv1
    have h2 : 1 / Km * u ≤ 1 * u := by
      apply mul_le_mul_of_nonneg_right ha1 (by linarith)
    linarith
  have hC0 : 0 < C := by linarith
  have hlogC0 : 0 ≤ Real.log C := Real.log_nonneg hC1
  have hlogC : Real.log C ≤ l := by rw [← hl]; exact Real.log_le_log hC0 hCy
  have hpow : (Real.log C) ^ 6 ≤ l ^ 6 := pow_le_pow_left₀ hlogC0 hlogC 6
  have hl6 : 0 < l ^ 6 := by positivity
  have hC5 : C ^ 5 = (1 / Km) ^ 5 * y / l ^ 6 := by
    rw [← hC, div_pow, mul_pow, hu5, hv5]
  have hC5nn : 0 ≤ C ^ 5 := by positivity
  have hL6nn : 0 ≤ (Real.log C) ^ 6 := by positivity
  have ha5 : (1 / Km) ^ 5 ≤ 1 / Km := pow_le_of_le_one ha0.le ha1 (by norm_num)
  have hKa : Km * (1 / Km) = 1 := mul_one_div_cancel hKm0.ne'
  calc K * C ^ 5 * (Real.log C) ^ 6
      ≤ Km * C ^ 5 * (Real.log C) ^ 6 := by
        apply mul_le_mul_of_nonneg_right _ hL6nn
        exact mul_le_mul_of_nonneg_right hKK hC5nn
    _ ≤ Km * C ^ 5 * l ^ 6 := by
        apply mul_le_mul_of_nonneg_left hpow
        positivity
    _ = Km * (1 / Km) ^ 5 * y := by
        rw [hC5, mul_assoc, div_mul_cancel₀ _ hl6.ne']; ring
    _ ≤ Km * (1 / Km) * y := by
        apply mul_le_mul_of_nonneg_right _ hy0
        exact mul_le_mul_of_nonneg_left ha5 hKm0.le
    _ = y := by rw [hKa, one_mul]

/-- **Inversión umbral ⟹ tasa.** -/
theorem inversion (f : ℕ → ℝ) (C₀ K : ℝ)
    (h : ∀ C : ℝ, C₀ ≤ C → ∀ n : ℕ,
      Real.exp (Real.exp (Real.exp (Real.exp (K * C ^ 5 * (Real.log C) ^ 6)))) ≤ (n : ℝ) →
      C * Real.log n ≤ f n) :
    ∃ c : ℝ, 0 < c ∧ ∃ n₀ : ℕ, ∀ n : ℕ, n₀ ≤ n →
      c * Real.log n * (Real.log (Real.log (Real.log (Real.log n)))) ^ (1 / 5 : ℝ) /
        (Real.log (Real.log (Real.log (Real.log (Real.log n))))) ^ (6 / 5 : ℝ) ≤ f n := by
  have hKm0 : 0 < max K 1 := lt_of_lt_of_le one_pos (le_max_right _ _)
  have ha0 : 0 < 1 / max K 1 := by positivity
  refine ⟨1 / max K 1, ha0, ?_⟩
  suffices hE : ∀ᶠ n : ℕ in atTop,
      1 / max K 1 * Real.log n * (Real.log (Real.log (Real.log (Real.log n)))) ^ (1 / 5 : ℝ) /
        (Real.log (Real.log (Real.log (Real.log (Real.log n))))) ^ (6 / 5 : ℝ) ≤ f n by
    obtain ⟨n₀, hn₀⟩ := eventually_atTop.mp hE
    exact ⟨n₀, fun n hn => hn₀ n hn⟩
  have l1 : Tendsto (fun n : ℕ => Real.log (n : ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  have l2 : Tendsto (fun n : ℕ => Real.log (Real.log (n : ℝ))) atTop atTop :=
    Real.tendsto_log_atTop.comp l1
  have l3 : Tendsto (fun n : ℕ => Real.log (Real.log (Real.log (n : ℝ)))) atTop atTop :=
    Real.tendsto_log_atTop.comp l2
  have l4 : Tendsto (fun n : ℕ => Real.log (Real.log (Real.log (Real.log (n : ℝ))))) atTop atTop :=
    Real.tendsto_log_atTop.comp l3
  have l5 : Tendsto (fun n : ℕ => Real.log (Real.log (Real.log (Real.log (Real.log (n : ℝ))))))
      atTop atTop := Real.tendsto_log_atTop.comp l4
  have hC : Tendsto (fun n : ℕ =>
      1 / max K 1 * (Real.log (Real.log (Real.log (Real.log (n : ℝ))))) ^ (1 / 5 : ℝ) /
        (Real.log (Real.log (Real.log (Real.log (Real.log (n : ℝ)))))) ^ (6 / 5 : ℝ))
      atTop atTop := (tendsto_C _ ha0).comp l4
  filter_upwards [l1.eventually_gt_atTop 0, l2.eventually_gt_atTop 0, l3.eventually_gt_atTop 0,
    l4.eventually_ge_atTop 1, l5.eventually_ge_atTop 1, hC.eventually_ge_atTop (max C₀ 1),
    eventually_gt_atTop 0] with n h1 h2 h3 h4 h5 h6 hn
  have hn' : (0 : ℝ) < (n : ℝ) := by exact_mod_cast hn
  have hexp : Real.exp (Real.exp (Real.exp (Real.exp
      (Real.log (Real.log (Real.log (Real.log (n : ℝ)))))))) = n := by
    rw [Real.exp_log h3, Real.exp_log h2, Real.exp_log h1, Real.exp_log hn']
  have hC1 := le_trans (le_max_right C₀ 1) h6
  have hCC₀ := le_trans (le_max_left C₀ 1) h6
  have hkey := clave K _ h4 h5 hC1
  have hle := Real.exp_le_exp.mpr (Real.exp_le_exp.mpr (Real.exp_le_exp.mpr
      (Real.exp_le_exp.mpr hkey)))
  have hfin := h _ hCC₀ n (hle.trans hexp.le)
  refine le_trans (le_of_eq ?_) hfin
  ring

end Gate54

#print axioms Gate54.inversion
