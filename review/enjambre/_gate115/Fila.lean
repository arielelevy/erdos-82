import Conjectures.Erdos.P82.Part036

/-!
Encargo 115. Fila `exp₄` número 10: `Bounty.Regular82.Post.envelope` (Part013:22).
Versión con umbral explícito de `∀ᶠ L in atTop, Envelope A L ξ ρ`.
El campo `num` (`numeric A L`, de `Scale.finish_budget`, Part003:1248) queda como hipótesis:
no depende de `ρ` ni de `ξ`.
-/

namespace Gate115
open Real Filter Bounty.Regular82 Bounty.Regular82.Scale Bounty.Regular82.CBS Bounty.Regular82.Post

/-- `x^p ≤ e^x` desde `x ≥ 2p²`. -/
theorem pow_le_exp_explicit (p : ℕ) (hp : 0 < p) {x : ℝ} (hx : 2 * (p:ℝ)^2 ≤ x) :
    x ^ p ≤ exp x := by
  have hp' : (0:ℝ) < p := by exact_mod_cast hp
  have hx0 : 0 ≤ x := le_trans (by positivity) hx
  have hy0 : 0 ≤ x / p := by positivity
  have hxy : x = p * (x / p) := by field_simp
  have h2 : 2 * (p:ℝ) ≤ x / p := by rw [le_div_iff₀ hp']; nlinarith
  have h1 : x ≤ exp (x / p) := by
    have := Real.quadratic_le_exp_of_nonneg hy0
    have h3 : x = p * (x / p) := hxy
    nlinarith
  calc x ^ p ≤ (exp (x / p)) ^ p := pow_le_pow_left₀ hx0 h1 p
    _ = exp x := by rw [← exp_nat_mul, ← hxy]

/-- `raw L p ≥ 1` desde `L ≥ exp (2p²)`. -/
theorem raw_ge_one (p : ℕ) (hp : 0 < p) {L : ℝ} (hL : exp (2 * (p:ℝ)^2) ≤ L) :
    1 ≤ raw L p := by
  have hL0 : 0 < L := (exp_pos _).trans_le hL
  have hl : 2 * (p:ℝ)^2 ≤ log L := (le_log_iff_exp_le hL0).mpr hL
  have hp' : (0:ℝ) < p := by exact_mod_cast hp
  have hl0 : 0 < log L := lt_of_lt_of_le (by positivity) hl
  unfold raw
  rw [one_le_div (by positivity)]
  calc log L ^ p ≤ exp (log L) := pow_le_exp_explicit p hp hl
    _ = L := exp_log hL0

/-- `tilt_window` (Part008:1033) con umbral explícito `L ≥ exp (max (6A/η) 1)`. -/
theorem tilt_explicit {A η L : ℝ} (hA : 1 ≤ A) (hη : 0 < η)
    (hL : exp (max (6*A/η) 1) ≤ L) :
    ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ η := by
  have hL0 : 0 < L := (exp_pos _).trans_le hL
  have hl : max (6*A/η) 1 ≤ log L := (le_log_iff_exp_le hL0).mpr hL
  have he : 0 < log L := lt_of_lt_of_le zero_lt_one ((le_max_right _ _).trans hl)
  have hη' : 6*A/η ≤ log L ^ 56 :=
    (le_max_left _ _).trans (hl.trans (le_self_pow₀ ((le_max_right _ _).trans hl) (by decide)))
  intro h hh
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by unfold raw; positivity) (senders_low L)
  refine (tilt_angle ht hh).trans ((div_le_iff₀ ht).mpr ?_)
  calc
    _ ≤ (6*A) * raw L 80 := by linarith only [tol_le hA hL0 he]
    _ ≤ (log L ^ 56 * η) * raw L 80 :=
      mul_le_mul_of_nonneg_right ((div_le_iff₀ hη).mp hη') (by unfold raw; positivity)
    _ = η * raw L 24 := by unfold raw; field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (senders_low L) hη.le

/-- La constante absoluta: `2·2198²`. -/
def K0 : ℝ := 9662408

/-- `Post.envelope` (Part013:22) con umbral explícito: para todo `L ≥ exp (max (6A/ρ) K0)`
con `numeric A L`, vale `Envelope A L ξ ρ`. -/
theorem envelope_explicit {A ρ L : ℝ} (hA : 1 ≤ A) (hρ : 0 < ρ) (ξ : ℝ)
    (hL : exp (max (6*A/ρ) K0) ≤ L) (hnum : numeric A L) :
    Envelope A L ξ ρ := by
  have hA0 := zero_lt_one.trans_le hA
  have hL0 : 0 < L := (exp_pos _).trans_le hL
  have hl : max (6*A/ρ) K0 ≤ log L := (le_log_iff_exp_le hL0).mpr hL
  have hK : K0 ≤ log L := (le_max_right _ _).trans hl
  have hl1 : (1:ℝ) ≤ log L := le_trans (by unfold K0; norm_num) hK
  have he : 0 < log L := lt_of_lt_of_le zero_lt_one hl1
  have h4 : (4:ℝ) ≤ log L ^ 80 :=
    le_trans (le_trans (by unfold K0; norm_num) hK) (le_self_pow₀ hl1 (by decide))
  have hLt : exp (max (6*A/ρ) 1) ≤ L :=
    le_trans (exp_le_exp.mpr (max_le_max le_rfl (by unfold K0; norm_num))) hL
  have hLm : exp (2 * ((2198:ℕ):ℝ)^2) ≤ L :=
    le_trans (exp_le_exp.mpr (le_trans (by unfold K0; norm_num) (le_max_right _ _))) hL
  have hLw : exp (2 * ((80:ℕ):ℝ)^2) ≤ A * L :=
    le_trans (le_trans (exp_le_exp.mpr (le_trans (by unfold K0; norm_num) (le_max_right _ _))) hL)
      (le_mul_of_one_le_left hL0.le hA)
  have hm : 1 ≤ raw L 2198 := raw_ge_one 2198 (by decide) hLm
  have hw : 1 ≤ tol A L := raw_ge_one 80 (by decide) hLw
  refine ⟨hL0, hnum, fun k hk => (Scale.window hA hL0 he h4 hk).2, ?_,
    tilt_explicit hA hρ hLt, ?_, ?_⟩
  · linarith
  · rw [Condition.prior, exp_le_exp, neg_le_neg_iff]
    apply le_of_sq_le_sq _ (sqrt_nonneg _)
    rw [sq_sqrt hL0.le, ← pow_mul]
    exact (one_le_div (by positivity : 0 < log L ^ 2198)).mp hm
  · unfold Condition.wordCost
    rw [pow_two, ← exp_add, exp_le_exp]
    exact le_of_eq (by ring)

/-- Forma con filtro: recupera el enunciado de Howe a partir de la versión explícita. -/
theorem envelope_eventually {A ρ : ℝ} (hA : 1 ≤ A) (hρ : 0 < ρ) (ξ : ℝ) :
    ∀ᶠ L : ℝ in atTop, Envelope A L ξ ρ := by
  filter_upwards [eventually_ge_atTop (exp (max (6*A/ρ) K0)), eventually_numeric hA]
    with L hL hn
  exact envelope_explicit hA hρ ξ hL hn

/-- Recíproca: la conclusión de `tilt_window` en un `L` obliga a `6·tol A L ≤ η·senders L`.
Con `senders L ≤ 2·raw L 24` eso es `η ≳ 3A·(log L)^24/(log (A L))^80`: el umbral en `log L` es
una potencia de `1/η` y no se puede bajar a un logaritmo de `1/η`. -/
theorem tilt_necessary {A η L : ℝ} (hs : 0 < (senders L : ℝ)) (ht : 0 ≤ tol A L)
    (h : ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ η) :
    6 * tol A L ≤ η * senders L := by
  have h1 := h ((senders L : ℝ)/2 + 3 * tol A L)
    (by rw [add_sub_cancel_left, abs_of_nonneg (by positivity)])
  have h2 : 2 * (((senders L : ℝ)/2 + 3 * tol A L) / (senders L : ℝ)) - 1
      = 6 * tol A L / (senders L : ℝ) := by field_simp; ring
  rw [h2] at h1
  exact (div_le_iff₀ hs).mp ((le_abs_self _).trans h1)

end Gate115

#print axioms Gate115.tilt_explicit
#print axioms Gate115.envelope_explicit
#print axioms Gate115.envelope_eventually
#print axioms Gate115.tilt_necessary
