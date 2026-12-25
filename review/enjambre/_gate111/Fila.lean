import Conjectures.Erdos.P82.Part036
/-! Frente 111 (24/12/2026). Fila `exp₄` número 6: `ScaleCB.total_uniform` (Part009:653).
Umbral explícito en la parte que las tablas leen como `exp₄` (`pattern_uniform`, vía
`restoration_uniform`), en `prior_window` y en las cotas `L ≥ 4`, `δL ≥ 200`. Los demás filtros
(`integrated_uniform`, `norm_power`, `exp_senders`, `exp_linear`, `tail_uniform`, `row_uniform`)
quedan como hipótesis puntual `Resto`, que vale `∀ᶠ` (`resto_eventually`). -/
namespace Gate111
open Real Filter Bounty.Regular82 Bounty.Regular82.Scale Bounty.Regular82.CBS
  Bounty.Regular82.ScaleCB Bounty.Regular82.Fourier

/-- Umbral en `L` de la parte `pattern_uniform` (el de `_gate51`). -/
noncomputable def L0 (δ : ℝ) (C : ℕ) : ℝ := exp (max 120 ((400 * C / δ) ^ ((23:ℝ)⁻¹)))

/-- Umbral explícito de la fila, salvo `Resto`. -/
noncomputable def L1 (δ : ℝ) (C : ℕ) : ℝ := max (max (200/δ) ((100/δ)^2)) (L0 δ C)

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

/-- `pattern_uniform` en un `L ≥ L0 δ C`. -/
theorem pattern_at {δ : ℝ} (hδ : 0 < δ) (C : ℕ) {L : ℝ} (h : L0 δ C ≤ L) :
    ∀ v d n s : ℕ,
      (v:ℝ) ≤ exp (δ * L / 1000) → (d:ℝ) ≤ L ^ C → n ≤ senders L → s ≤ 3 →
      ((v * (d ^ n * v ^ s) : ℕ) : ℝ) ≤ exp (δ*L/100) := by
  have hL : 0 < L := (exp_pos _).trans_le h
  have h1 := (Real.le_log_iff_exp_le hL).mpr h
  have h2 : 120 ≤ log L := (le_max_left _ _).trans h1
  have h3 := (le_max_right _ _).trans h1
  have h0 : 0 ≤ 400 * (C:ℝ) / δ := by positivity
  have h4 := pow_le_pow_left₀ (rpow_nonneg h0 _) h3 23
  have h5 : ((400 * (C:ℝ) / δ) ^ ((23:ℝ)⁻¹)) ^ 23 = 400 * (C:ℝ) / δ := by
    exact_mod_cast Real.rpow_inv_natCast_pow h0 (show (23:ℕ) ≠ 0 by norm_num)
  rw [h5] at h4
  intro v d n s hv hd hn hs
  have he : 0 < log L := by linarith
  have hk := sender_log_small_at (Nat.cast_nonneg C) (show 0 < δ/200 by positivity) hL h2
    (le_trans (le_of_eq (by field_simp; ring)) h4)
  apply CBS.count_bound (Y:=(C:ℝ)*log L) hv _ hs (by positivity)
  · apply (mul_le_mul_of_nonneg_right (show (n:ℝ) ≤ senders L by exact_mod_cast hn)
      (by positivity)).trans
    linarith only [hk]
  · rw [exp_nat_mul,exp_log hL]
    exact hd

/-- Los filtros de `total_uniform` que NO se hicieron explícitos, en un `L` dado. Cada campo es
la conclusión literal del lema de Howe que se nombra. -/
structure Resto (A δ B : ℝ) (g v N : ℕ) (L : ℝ) : Prop where
  /-- `integrated_uniform hA hδ hB g (N+1)` -/
  integ : ∀ (k n z d : ℕ) (R P : ℝ),
      (k:ℝ) ≤ 2*A*L → n ≤ senders L → senders L ≤ n+3 → (z:ℝ) ≤ exp (B*L) →
      d ≤ g+4 → 64*(log L)^27 ≤ R → 0 < P → P⁻¹ ≤ exp (δ*L/100) →
      (radiusX n (exp (δ*L/50)) (exp (-(δ*L)/2)) (exp (δ*L/50)) (exp (-R)) R *
        exp ((k:ℝ) * Arc.loss (senders L) d) +
      radiusY n z (exp (δ*L/50)) (exp (-R)) (exp (-(log L)^27)) R *
        (5 * √(senders L:ℝ))^k) / P ≤ 1 / L ^ (N+1)
  /-- `norm_power hA (N+1)` -/
  normp : ∀ (k : ℕ) (x : ℝ), (k : ℝ) ≤ 2 * A * L → 0 ≤ x →
      x ≤ 36 * √(senders L : ℝ) * (4/5:ℝ) ^ (senders L-3) →
      (1 + x) ^ k ≤ 2 ∧ (k:ℝ) * x * ((1+x)^k * 8^2) ≤ 1 / L ^ (N+1)
  /-- `exp_senders (δ/100)` -/
  expS : (senders L:ℝ) + 1 ≤ exp (δ/100*L)
  /-- `exp_linear (δ/2) (N+1)` -/
  expL : exp (-(δ/2)*L) ≤ 1 / L ^ (N+1)
  /-- `tail_uniform hA (N+1) v` -/
  tail : ∀ k n s u d e : ℕ,
      (k:ℝ) ≤ 2*A*L → n+s = senders L → s ≤ 3 → u ≤ 2 → (d:ℝ) ≤ L ^ v → (e:ℝ) ≤ L ^ v →
      (1 + Angle.loss (senders L)) ^ k * (((2 : ℝ) ^ s) ^ u *
        ((1 + (97/100:ℝ) ^ n) ^ k *
        ((1 + d * (97/100:ℝ) ^ cutoff A L) ^ n *
          (1 + e * ((2 : ℝ) ^ s * (1/16)) ^ cutoff A L)) - 1)) ≤ 1 / L ^ (N+1)
  /-- `row_uniform hA (N+1)` -/
  row : ∀ k u : ℕ, (k:ℝ) ≤ 2*A*L → u ≤ 2 → rowError (senders L) k u ≤ 1 / L^(N+1)

/-- Control: `Resto` es exactamente lo que dan los seis lemas de Howe. -/
theorem resto_eventually {A δ B : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) (hB : 0 ≤ B) (g v N : ℕ) :
    ∀ᶠ L : ℝ in atTop, Resto A δ B g v N L := by
  filter_upwards [integrated_uniform hA hδ hB g (N+1), norm_power hA (N+1),
    exp_senders (show 0 < δ/100 by positivity), exp_linear (show 0 < δ/2 by positivity) (N+1),
    tail_uniform hA (N+1) v, row_uniform hA (N+1)] with L a b c d e f
  exact ⟨a, b, c, d, e, f⟩

/-- `prior_window` en un `L ≥ (100/δ)²`. -/
theorem prior_at {δ L : ℝ} (hδ : 0 < δ) (hL : (100/δ)^2 ≤ L) :
    ∀ P : ℝ, exp (-√L) ≤ P → 0 < P ∧ P⁻¹ ≤ exp (δ * L / 100) := by
  intro P hp
  have hpos := (exp_pos _).trans_le hp
  have hz := lt_of_lt_of_le (show 0 < (100/δ)^2 by positivity) hL
  have h1 : 100/δ ≤ √L := by
    apply le_of_sq_le_sq _ (sqrt_nonneg _)
    rw [Real.sq_sqrt hz.le]
    exact hL
  have h2 := mul_le_mul_of_nonneg_left ((div_le_iff₀ hδ).mp h1) (sqrt_nonneg L)
  rw [← mul_assoc, Real.mul_self_sqrt hz.le] at h2
  refine ⟨hpos, (inv_anti₀ (exp_pos _) hp).trans ?_⟩
  rw [← Real.exp_neg, neg_neg, Real.exp_le_exp]
  linarith only [h2]

/-- `restoration_uniform hA hδ (N+1) v` en un `L` dado. -/
theorem restoration_at {A δ B : ℝ} (hδ : 0 < δ) (g v N : ℕ) {L : ℝ}
    (hx : 200 ≤ δ * L) (h0 : L0 δ v ≤ L) (hr : Resto A δ B g v N L) :
    ∀ (w d n s k : ℕ) (M D : ℝ),
      (w:ℝ) ≤ exp (δ * L / 1000) → (d:ℝ) ≤ L ^ v → n ≤ senders L → s ≤ 3 →
      (k:ℝ) ≤ 2*A*L → 0 ≤ M → M ≤ exp (δ*L/100) → 0 < D → D⁻¹ ≤ exp (δ*L/100) →
      ((n:ℝ)+1) * (exp (-(δ*L))*M) / D *
        (((w * (d ^ n * w ^ s) : ℕ) : ℝ) * (1 + Angle.loss (senders L)) ^ k) ≤
          1 / L ^ (N+1) := by
  intro w d n s k M D hv hd hn hs hk hM hM' hD hD'
  have hit : (n:ℝ)+1 ≤ exp (δ * L / 100) := by
    rw [show δ*L/100 = δ/100*L by ring]
    have : (n:ℝ) ≤ senders L := by exact_mod_cast hn
    linarith only [this, hr.expS]
  have hC := (hr.normp k (Angle.loss (senders L)) hk (Angle.loss_nonneg _) le_rfl).1
  have hP := pattern_at hδ v h0 w d n s hv hd hn hs
  have h := restore_bound hx (by positivity) hit hM hM' hD hD' (by positivity)
    hP (H:=0) le_rfl (by norm_num) (by have := Angle.loss_nonneg (senders L); positivity) hC
  rw [add_zero] at h
  exact h.trans (by convert hr.expL using 2; ring)

/-- **La fila, con umbral explícito salvo `Resto`.** -/
theorem total_explicit {A δ B : ℝ} (hδ : 0 < δ) (g v N : ℕ) :
    ∀ L : ℝ, L1 δ v ≤ L → Resto A δ B g v N L →
      ∀ R : ℝ, 64*(log L)^27 ≤ R → Total A δ B L R g v N := by
  intro L h1 hr
  have ha : 200/δ ≤ L := (le_max_left _ _).trans ((le_max_left _ _).trans h1)
  have hb : (100/δ)^2 ≤ L := (le_max_right _ _).trans ((le_max_left _ _).trans h1)
  have h0 : L0 δ v ≤ L := (le_max_right _ _).trans h1
  have hx : 200 ≤ δ * L := by
    have := (div_le_iff₀ hδ).mp ha
    linarith only [this]
  have hL : 4 ≤ L := by
    refine le_trans ?_ h0
    unfold L0
    have h2 : (120:ℝ) ≤ max 120 ((400 * (v:ℝ) / δ) ^ ((23:ℝ)⁻¹)) := le_max_left _ _
    have h3 := Real.add_one_le_exp (max 120 ((400 * (v:ℝ) / δ) ^ ((23:ℝ)⁻¹)))
    linarith only [h2, h3]
  intro R hR k n b j z d e w P hk hn hb' hj hz hd he hv hP
  obtain ⟨hpos, hinv⟩ := prior_at hδ hb _ hP
  have hn' : n ≤ senders L := by omega
  unfold assignmentError
  exact add_errors hL
    (hr.integ k n z (b + 1 + g) R P hk hn' (by omega) hz (by omega) hR hpos hinv)
    (restoration_at hδ g v N hx h0 hr w d n b k (exp (δ*L/100)) P hv hd hn' hb' hk
      (exp_pos _).le le_rfl hpos hinv)
    (hr.tail k n b j d e hk hn hb' hj hd he) (hr.row k j hk hj)

/-- Control: de `total_explicit` y `resto_eventually` sale el enunciado original de Howe. -/
theorem recupera {A δ B : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) (hB : 0 ≤ B) (g v N : ℕ) :
    ∀ᶠ L : ℝ in atTop, ∀ R : ℝ, 64*(log L)^27 ≤ R → Total A δ B L R g v N := by
  filter_upwards [eventually_ge_atTop (L1 δ v), resto_eventually hA hδ hB g v N] with L h hr
  exact total_explicit hδ g v N L h hr

/-- Forma en `n` natural, `L = log n`. -/
theorem total_nat {A δ B : ℝ} (hδ : 0 < δ) (g v N : ℕ) :
    ∃ N₀ : ℕ, (N₀:ℝ) ≤ exp (L1 δ v) + 1 ∧ ∀ n : ℕ, N₀ ≤ n → Resto A δ B g v N (log n) →
      ∀ R : ℝ, 64*(log (log n))^27 ≤ R → Total A δ B (log n) R g v N := by
  refine ⟨⌈exp (L1 δ v)⌉₊, (Nat.ceil_lt_add_one (exp_pos _).le).le, fun n hn => ?_⟩
  have h : exp (L1 δ v) ≤ n := (Nat.le_ceil _).trans (by exact_mod_cast hn)
  exact total_explicit hδ g v N _ ((Real.le_log_iff_exp_le ((exp_pos _).trans_le h)).mpr h)

end Gate111
#print axioms Gate111.total_explicit
#print axioms Gate111.recupera
#print axioms Gate111.total_nat
#print axioms Gate111.resto_eventually
