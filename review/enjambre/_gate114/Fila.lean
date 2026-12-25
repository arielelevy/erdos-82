import Conjectures.Erdos.P82.Part036
/-! Frente 114 (24/12/2026). Umbral explícito para el segundo filtro de `ScaleCB.choose` (Part009:1904).
Cada lema puntual repite la prueba original con sus filtros como hipótesis explícitas. -/
set_option maxRecDepth 8000
set_option maxHeartbeats 4000000
namespace Fila114
open Real Filter Bounty.Regular82 Bounty.Regular82.Scale Bounty.Regular82.CBS Bounty.Regular82.Fourier
open scoped Classical
noncomputable section

/-- Régimen: `log L ≥ 10^4` y `log L ≥ 12 log S`. -/
structure G (S L : ℝ) : Prop where
  S1 : 1 ≤ S
  Lpos : 0 < L
  big : 10000 ≤ log L
  logS : 12 * log S ≤ log L

variable {S L A δ B σ : ℝ}

theorem G.dom (h : G S L) {c : ℝ} (hc : c ≤ 10^20 * S^6) {p : ℕ} (hp : p ≤ 400) :
    c * log L ^ p ≤ L := by
  have hS : 0 < S := zero_lt_one.trans_le h.S1
  have he : 0 < log L := by linarith only [h.big]
  have h1 : 1 ≤ log L := by linarith only [h.big]
  have hq : (10:ℝ)^20 * S^6 * log L ^ 400 ≤ L := by
    rw [← Real.log_le_log_iff (by positivity) h.Lpos, Real.log_mul (by positivity) (by positivity),
      Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow, Real.log_pow]
    have h2 := Real.log_le_sub_one_of_pos (show 0 < log L / 10^4 by positivity)
    rw [Real.log_div he.ne' (by positivity), Real.log_pow] at h2
    have h3 : log (10:ℝ) ≤ 4 * log 2 := by
      rw [show (4:ℝ) * log 2 = log ((2:ℝ)^4) by rw [Real.log_pow]; norm_num]
      exact Real.log_le_log (by norm_num) (by norm_num)
    have h4 := Real.log_two_lt_d9
    push_cast at h2 ⊢
    linarith only [h2, h3, h4, h.big, h.logS]
  calc
    _ ≤ (10:ℝ)^20 * S^6 * log L ^ p := mul_le_mul_of_nonneg_right hc (by positivity)
    _ ≤ _ := mul_le_mul_of_nonneg_left (pow_le_pow_right₀ h1 hp) (by positivity)
    _ ≤ L := hq

theorem G.dom1 (h : G S L) {c : ℝ} (hc : c ≤ 10^20 * S) {p : ℕ} (hp : p ≤ 400) :
    c * log L ^ p ≤ L :=
  h.dom (hc.trans (mul_le_mul_of_nonneg_left (le_self_pow₀ h.S1 (by norm_num)) (by norm_num))) hp

theorem G.dom3 (h : G S L) {c : ℝ} (hc : c ≤ 10^20 * S^3) {p : ℕ} (hp : p ≤ 400) :
    c * log L ^ p ≤ L :=
  h.dom (hc.trans (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ h.S1 (by norm_num)) (by norm_num))) hp

theorem G.le1 (h : G S L) {c : ℝ} (hc : c ≤ 10^20 * S) : c ≤ L := by
  simpa using h.dom1 hc (p := 0) (by norm_num)

theorem G.scale (h : G S L) (hA : 1 ≤ A) : G S (A * L) := by
  have hl := Real.log_le_log h.Lpos (le_mul_of_one_le_left h.Lpos.le hA)
  exact ⟨h.S1, mul_pos (zero_lt_one.trans_le hA) h.Lpos, h.big.trans hl, h.logS.trans hl⟩

theorem G.one (h : G S L) : 1 ≤ log L := by linarith only [h.big]

theorem G.L1 (h : G S L) : 10^20 ≤ L :=
  h.le1 (by linarith only [h.S1])

theorem cutoff_at (h : G S L) (hA : 1 ≤ A) {p : ℕ} (hp : p ≤ 75) {X : ℝ} (hX : X ≤ 10^18 * S) :
    X * (log L) ^ p ≤ cutoff A L := by
  let Y := max X 1
  have hY : 1 ≤ Y := le_max_right _ _
  have hY' : 20 * Y ≤ 10^20 * S := by
    have : Y ≤ 10^18 * S := max_le hX (by linarith only [h.S1])
    linarith only [this, h.S1]
  have hL := h.Lpos
  have he := h.one
  have h := (h.scale hA).dom1 hY' (p := p+325) (by omega)
  have he' := Real.log_le_log hL (le_mul_of_one_le_left hL.le hA)
  have hp : 0 < log (A * L) := zero_lt_one.trans_le (he.trans he')
  have hz : X * log L ^ p ≤ Y * log (A * L) ^ p :=
    mul_le_mul (le_max_left _ _) (pow_le_pow_left₀ (zero_le_one.trans he) he' _)
      (pow_nonneg (zero_le_one.trans he) _) (zero_le_one.trans hY)
  have h1 := one_le_mul_of_one_le_of_one_le hY (one_le_pow₀ (n := p) (he.trans he'))
  have h2 : 2 * (Y * log (A * L) ^ p) ≤ A * L / (10 * log (A * L) ^ 325) := by
    rw [le_div_iff₀ (by positivity)]
    rw [pow_add] at h
    linarith only [h]
  have h3 : A * L / (10 * log (A * L) ^ 325) < (cutoff A L : ℝ) + 1 :=
    Nat.lt_floor_add_one _
  linarith only [hz,h1,h2,h3]

theorem senders_at (h : G S L) {p : ℕ} (hp : p ≤ 300) {X : ℝ} (hX : X ≤ 10^19 * S^3) :
    X * (log L) ^ p + 3 ≤ senders L := by
  have he := h.one
  have h := h.dom3 (c := X + 3) (by linarith only [hX, one_le_pow₀ (n := 3) h.S1]) (p := p+24) (by omega)
  have hp : 0 < log L := zero_lt_one.trans_le he
  refine le_trans ?_ (senders_low L)
  rw [raw,le_div_iff₀ (by positivity)]
  rw [pow_add] at h
  have h1 := mul_le_mul_of_nonneg_right (one_le_pow₀ (n := p) he) (pow_nonneg hp.le 24)
  linarith only [h,h1]

theorem raw_two (h : G S L) : 2 ≤ raw L 24 := by
  have he : 0 < log L := zero_lt_one.trans_le h.one
  rw [raw, le_div_iff₀ (by positivity)]
  exact h.dom1 (by linarith only [h.S1]) (by norm_num)

theorem senders_upper_at (h : G S L) : (senders L : ℝ) ≤ L := by
  have he : 2 ≤ log L := by linarith only [h.big]
  have hL := h.Lpos
  refine (senders_high (raw_two h)).trans ?_
  rw [raw, ← mul_div_assoc]
  have hp : 2 ≤ log L ^ 24 := he.trans (le_self_pow₀ (by linarith only [he]) (by decide))
  rw [div_le_iff₀ (by linarith only [hp])]
  nlinarith only [hp,hL]

theorem senders_big (h : G S L) {X : ℝ} (hX : X ≤ 10^19 * S^3) : X ≤ senders L := by
  have := senders_at h (p := 0) (by norm_num) hX
  rw [pow_zero] at this
  linarith only [this]

theorem senders_big_nat (h : G S L) {m : ℕ} (hm : (m:ℝ) ≤ 10^19) : m ≤ senders L := by
  have := senders_big h (X := m) (hm.trans (by linarith only [one_le_pow₀ (n := 3) h.S1]))
  exact_mod_cast this

theorem log_count_at (h : G S L) (hA : 1 ≤ A) (hAS : A ≤ S) : 2 * A * L ≤ L ^ 2 := by
  have h1 := h.le1 (c := 2 * A) (by linarith only [hAS, hA])
  nlinarith only [h1, h.Lpos]

theorem normalizer_at (h : G S L) {N : ℕ} (hN : (N:ℝ) ≤ S + 100) :
    36 * √(senders L : ℝ) * (4/5:ℝ) ^ (senders L-3) ≤ 1 / L ^ N := by
  have hs := senders_at h (p := 1) (by norm_num) (X := ((2+N:ℕ):ℝ)/(1-4/5)) (by
    have := le_self_pow₀ h.S1 (show 3 ≠ 0 by norm_num)
    rw [div_le_iff₀ (by norm_num)]; push_cast; linarith only [hN, h.S1, this])
  have ht := senders_upper_at h
  have hL : (36:ℝ) ≤ L := le_trans (by norm_num) h.L1
  have h3 : 3 ≤ senders L := senders_big_nat h (by norm_num)
  have hL' : 0 < L := h.Lpos
  have hr : √(senders L : ℝ) ≤ L := by
    apply le_of_sq_le_sq _ hL'.le
    rw [Real.sq_sqrt (by positivity)]
    nlinarith only [ht,hL]
  refine pay_poly (m:=2) hL' ?_ ?_ (by positivity)
  · rw [sq]
    exact mul_le_mul hL hr (by positivity) hL'.le
  · apply geom_poly hL' (by norm_num) (by norm_num)
    rw [Nat.cast_sub h3]
    rw [pow_one] at hs
    push_cast
    push_cast at hs
    linarith only [hs]

theorem norm_power_at (h : G S L) (hA : 1 ≤ A) (hAS : A ≤ S) {N : ℕ} (hN : (N:ℝ) ≤ S + 50) :
    ∀ (k : ℕ) (x : ℝ), (k : ℝ) ≤ 2 * A * L → 0 ≤ x →
      x ≤ 36 * √(senders L : ℝ) * (4/5:ℝ) ^ (senders L-3) →
      (1 + x) ^ k ≤ 2 ∧ (k:ℝ) * x * ((1+x)^k * 8^2) ≤ 1 / L ^ N := by
  have hL' := h.Lpos
  have hL : (128:ℝ) ≤ L := le_trans (by norm_num) h.L1
  have h' := log_count_at h hA hAS
  have h := normalizer_at h (N := 2+(N+1)) (by push_cast; linarith only [hN])
  intro k x hk hx hx'
  have hz := pay_poly (m:=2) (n:=N+1) hL' (hk.trans h') (hx'.trans h) hx
  have hz' : (k:ℝ) * x ≤ 1/2 := hz.trans ((unit_scale (by linarith only [hL]) N).trans
    (one_div_le_one_div_of_le (by norm_num) (by linarith only [hL])))
  have hm : (1 + x)^k ≤ 2 := (pow_exp hx k).trans
    ((exp_small (by positivity) hz').trans (by linarith only [hz']))
  refine ⟨hm, ?_⟩
  rw [mul_comm ((k:ℝ)*x)]
  exact (mul_le_mul (show (1+x)^k * 8^2 ≤ 128 by linarith only [hm]) hz
    (by positivity) (by norm_num)).trans (absorb_const hL' hL N)

/-- `tilt_window` puntual. -/
theorem tilt_at {η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) (hL : 0 < L) (he : 0 < log L)
    (hη' : 6*A/η ≤ log L ^ 56) : ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ η := by
  intro h hh
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by unfold raw; positivity) (senders_low L)
  refine (tilt_angle ht hh).trans ((div_le_iff₀ ht).mpr ?_)
  calc
    _ ≤ (6*A) * raw L 80 := by linarith only [tol_le hA hL he]
    _ ≤ (log L ^ 56 * η) * raw L 80 :=
      mul_le_mul_of_nonneg_right ((div_le_iff₀ hη).mp hη') (by unfold raw; positivity)
    _ = η * raw L 24 := by unfold raw; field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (senders_low L) hη.le

theorem counts_at (h : G S L) (hA : 1 ≤ A) (hw : 46080 * A ≤ log L ^ 56) :
    ∀ h : ℕ, |(h:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L →
      1/4 ≤ h / (senders L:ℝ) ∧ h / (senders L:ℝ) ≤ 3/4 ∧
      h / (senders L:ℝ) * senders L = h ∧
      240 * (|2 * (h / (senders L:ℝ)) - 1| + 32 / √(senders L:ℝ)) ≤ 1/16 := by
  have he := zero_lt_one.trans_le h.one
  have h1 := tilt_at (η := 1/7680) hA (by norm_num) h.Lpos he (by linarith only [hw])
  have h2 := tilt_at (η := 1/2) hA (by norm_num) h.Lpos he (by linarith only [hw, hA])
  have h3 := senders_big h (X := (32*7680)^2) (by linarith only [one_le_pow₀ (n := 3) h.S1])
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by positivity) h3
  have h4 : 32*7680 ≤ √(senders L : ℝ) := by
    apply le_of_sq_le_sq _ (by positivity)
    rw [Real.sq_sqrt ht.le]
    exact h3
  have h5 : 32 / √(senders L : ℝ) ≤ 1/7680 := by
    rw [div_le_iff₀ (by positivity)]
    linarith only [h4]
  intro k hh
  obtain ⟨hl, hu⟩ := abs_le.mp (h2 k hh)
  have h6 := h1 k hh
  exact ⟨by linarith only [hl], by linarith only [hu], div_mul_cancel₀ _ (by positivity),
    by linarith only [h5,h6]⟩

theorem demand_at (h : G S L) (hA : 1 ≤ A) :
    ∀ h : ℕ, |(h:ℝ) - (senders L:ℝ)/2| ≤ 1 + tol A L →
      |(h:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L := by
  have h' := h.scale hA
  have he := zero_lt_one.trans_le h'.one
  have h1 : 1 ≤ tol A L := by
    unfold tol
    rw [le_div_iff₀ (by positivity)]
    exact h'.dom1 (by linarith only [h.S1]) (by norm_num)
  intro k hh
  linarith only [h1, hh]

theorem sender_range_at (h : G S L) {g : ℕ} (hg : (g:ℝ) ≤ S) : 12 ≤ senders L ∧ ∀ n b : ℕ,
      n + b = senders L → b ≤ 3 → g < n ∧ 2 * (b + 1 + g) ≤ senders L := by
  have ht : 12 + 2*g ≤ senders L := by
    have := senders_big h (X := ((12+2*g:ℕ):ℝ)) (by
      have := le_self_pow₀ h.S1 (show 3 ≠ 0 by norm_num)
      push_cast; linarith only [hg, h.S1, this])
    exact_mod_cast this
  exact ⟨by omega, fun n b he hb => by constructor <;> omega⟩

/-- De `c/δ ≤ X` a `c ≤ δ X`, con `δ⁻¹ ≤ S`. -/
theorem G.lin (h : G S L) (hδ : 0 < δ) (hd : δ⁻¹ ≤ S) {c : ℝ} (_hc0 : 0 ≤ c)
    (hc : c ≤ 10^20 * S^5) {p : ℕ} (hp : p ≤ 400) : c * log L ^ p ≤ δ * L := by
  have hS := zero_lt_one.trans_le h.S1
  have h1 := h.dom (c := c * δ⁻¹) (by
    calc _ ≤ 10^20 * S^5 * S := mul_le_mul hc hd (by positivity) (by positivity)
      _ = _ := by ring) hp
  have h2 := mul_le_mul_of_nonneg_left h1 hδ.le
  calc _ = δ * (c * δ⁻¹ * log L ^ p) := by field_simp
    _ ≤ _ := h2

theorem G.S5 (h : G S L) : S ≤ S^5 := le_self_pow₀ h.S1 (by norm_num)

theorem gap_at (h : G S L) (hA : 1 ≤ A) (hδ : 0 < δ) (hd : δ⁻¹ ≤ S) (hσ : 0 < σ) (hs : σ⁻¹ ≤ S)
    {u : ℕ} (hu : (u:ℝ) ≤ S) :
      20 ≤ δ*L ∧ 2 * (Arc.innerRadius L + 1) ≤ δ*L ∧ Arc.innerRadius L ≤ σ*L ∧
      20 * (Arc.innerRadius L + 1) ≤ ((cutoff A L / 2 : ℕ):ℝ) ∧
      L^u ≤ exp (((cutoff A L / 2 : ℕ):ℝ) / 10) := by
  have he := h.one
  have hL := h.Lpos
  have hS := h.S5
  have hS1 := h.S1
  have half : ∀ (C : ℝ) (p : ℕ), p ≤ 75 → C ≤ 10^17 * S → C * (log L)^p ≤ ((cutoff A L / 2 : ℕ):ℝ) := by
    intro C p hp hC
    have h := cutoff_at h hA hp (X := 2*C+2) (by linarith only [hC, hS1])
    have h' : (cutoff A L:ℝ) ≤ 2*((cutoff A L / 2 : ℕ):ℝ) + 1 := by
      exact_mod_cast (show cutoff A L ≤ 2 * (cutoff A L / 2) + 1 by omega)
    linarith only [h,h',one_le_pow₀ (n := p) he]
  have h1 := h.lin hδ hd (c := 130) (by norm_num) (by linarith only [hS, hS1]) (p := 27) (by norm_num)
  have h2 := h.lin hσ hs (c := 64) (by norm_num) (by linarith only [hS, hS1]) (p := 27) (by norm_num)
  have h3 := half 1300 27 (by norm_num) (by linarith only [hS1])
  have h4 := half (10*u) 1 (by norm_num) (by linarith only [hS1, hu])
  have hv := one_le_pow₀ (n := 27) he
  unfold Arc.innerRadius
  refine ⟨by linarith only [hv,h1], by linarith only [hv,h1], h2, by linarith only [hv,h3], ?_⟩
  rw [pow_one] at h4
  apply le_trans (show L^u = exp ((u:ℝ)*log L) by rw [exp_nat_mul, exp_log hL]).le
  rw [Real.exp_le_exp]
  linarith only [h4]

theorem prior_at (h : G S L) (hδ : 0 < δ) (hd : δ⁻¹ ≤ S) :
    ∀ P : ℝ, exp (-√L) ≤ P → 0 < P ∧ P⁻¹ ≤ exp (δ * L / 100) := by
  have hL' := h.Lpos
  have h1 : 100/δ ≤ √L := by
    apply le_of_sq_le_sq _ (sqrt_nonneg _)
    rw [Real.sq_sqrt hL'.le]
    have := h.dom (c := (100/δ)^2) (p := 0) (by
      rw [div_eq_mul_inv, mul_pow]
      have h2 := pow_le_pow_left₀ (inv_pos.mpr hδ).le hd 2
      have h3 := pow_le_pow_right₀ h.S1 (show 2 ≤ 6 by norm_num)
      have h4 := pow_pos (zero_lt_one.trans_le h.S1) 6
      linarith only [h2, h3, h4]) (by norm_num)
    simpa using this
  intro P hp
  have hpos := (exp_pos _).trans_le hp
  have h2 := mul_le_mul_of_nonneg_left ((div_le_iff₀ hδ).mp h1) (sqrt_nonneg L)
  rw [← mul_assoc, Real.mul_self_sqrt hL'.le] at h2
  refine ⟨hpos, (inv_anti₀ (exp_pos _) hp).trans ?_⟩
  rw [← Real.exp_neg, neg_neg, Real.exp_le_exp]
  linarith only [h2]

theorem row_at (h : G S L) (hA : 1 ≤ A) (hAS : A ≤ S) {N : ℕ} (hN : (N:ℝ) ≤ S + 50) :
    ∀ k u : ℕ, (k:ℝ) ≤ 2*A*L → u ≤ 2 → rowError (senders L) k u ≤ 1 / L^N := by
  intro k u hk hu
  have hb := norm_power_at h hA hAS hN
  have ht := Angle.loss_nonneg (senders L)
  apply le_trans _ (hb k (Angle.loss (senders L)) hk ht le_rfl).2
  unfold rowError
  exact mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by norm_num) hu)
      (by positivity)) (by positivity)

theorem pattern_at (h : G S L) (hδ : 0 < δ) {C : ℕ} (hC : 400 * C / δ ≤ log L ^ 23) :
    ∀ v d n s : ℕ,
      (v:ℝ) ≤ exp (δ * L / 1000) → (d:ℝ) ≤ L ^ C → n ≤ senders L → s ≤ 3 →
      ((v * (d ^ n * v ^ s) : ℕ) : ℝ) ≤ exp (δ*L/100) := by
  have he : 0 < log L := zero_lt_one.trans_le h.one
  have hL := h.Lpos
  have hr := raw_two h
  have h3 := (div_le_iff₀ hδ).mp hC
  have hk : (senders L : ℝ) * (C * log L) ≤ δ/200 * L := by
    calc
    _ ≤ 2 * raw L 24 * (C * log L) := mul_le_mul_of_nonneg_right (senders_high hr) (by positivity)
    _ = L / log L ^ 23 * (400*C) / 200 := by unfold raw; field_simp; ring
    _ ≤ L / log L ^ 23 * (log L ^ 23 * δ) / 200 := by gcongr
    _ = δ/200 * L := by field_simp
  intro v d n s hv hd hn hs
  apply count_bound (Y:=(C:ℝ)*log L) hv _ hs (by positivity)
  · apply (mul_le_mul_of_nonneg_right (show (n:ℝ) ≤ senders L by exact_mod_cast hn)
      (by positivity)).trans
    linarith only [hk]
  · rw [exp_nat_mul,exp_log hL]
    exact hd

theorem restoration_at (h : G S L) (hA : 1 ≤ A) (hAS : A ≤ S) (hδ : 0 < δ) (hd : δ⁻¹ ≤ S)
    {N C : ℕ} (hN : (N:ℝ) ≤ S + 50) (hC : 400 * C / δ ≤ log L ^ 23) :
    ∀ (v d n s k : ℕ) (M D : ℝ),
      (v:ℝ) ≤ exp (δ * L / 1000) → (d:ℝ) ≤ L ^ C → n ≤ senders L → s ≤ 3 →
      (k:ℝ) ≤ 2*A*L → 0 ≤ M → M ≤ exp (δ*L/100) → 0 < D → D⁻¹ ≤ exp (δ*L/100) →
      ((n:ℝ)+1) * (exp (-(δ*L))*M) / D *
        (((v * (d ^ n * v ^ s) : ℕ) : ℝ) * (1 + Angle.loss (senders L)) ^ k) ≤ 1 / L ^ N := by
  have hS := h.S5
  have hS1 := h.S1
  have hp := pattern_at h hδ hC
  have hc := norm_power_at h hA hAS hN
  have hx : 200 ≤ δ * L := by
    simpa using h.lin hδ hd (c := 200) (by norm_num) (by linarith only [hS, hS1]) (p := 0) (by norm_num)
  have ht : (senders L:ℝ) + 1 ≤ exp (δ/100*L) := by
    have h2 := h.lin hδ hd (c := 200) (by norm_num) (by linarith only [hS, hS1]) (p := 1) (by norm_num)
    rw [pow_one] at h2
    have hL : (2:ℝ) ≤ L := le_trans (by norm_num) h.L1
    apply le_trans _ (exp_le_exp.mpr (show 2 * log L ≤ δ/100*L by linarith only [h2]))
    rw [two_mul, Real.exp_add, Real.exp_log h.Lpos]
    nlinarith only [hL, senders_upper_at h]
  have hy : exp (-(δ/2)*L) ≤ 1 / L ^ N := by
    have h2 := h.lin hδ hd (c := 2*N) (by positivity) (by linarith only [hS, hS1, hN]) (p := 1) (by norm_num)
    rw [pow_one] at h2
    exact exp_poly h.Lpos (by linarith only [h2])
  intro v d n s k M D hv hd hn hs hk hM hM' hD hD'
  have hit : (n:ℝ)+1 ≤ exp (δ * L / 100) := by
    rw [show δ*L/100 = δ/100*L by ring]
    exact (add_le_add_left (by exact_mod_cast hn : (n:ℝ) ≤ senders L) 1).trans ht
  have hC := (hc k (Angle.loss (senders L)) hk (Angle.loss_nonneg _) le_rfl).1
  have hP := hp v d n s hv hd hn hs
  have h := restore_bound hx (by positivity) hit hM hM' hD hD' (by positivity)
    hP (H:=0) le_rfl (by norm_num) (by have := Angle.loss_nonneg (senders L); positivity) hC
  rw [add_zero] at h
  exact h.trans (by convert hy using 2; ring)

theorem support_at (h : G S L) (hA : 1 ≤ A) {C N : ℕ} (hN : ((C+N:ℕ):ℝ) ≤ 2*S + 50) :
    ∀ d : ℕ, (d:ℝ) ≤ L ^ C → ∀ x : ℝ, 0 ≤ x → x ≤ 97/100 →
      d * x ^ cutoff A L ≤ 1 / L ^ N := by
  have hL := h.Lpos
  have h := cutoff_at h hA (p := 1) (by norm_num) (X := ((C+N:ℕ):ℝ)/(1-97/100))
    (by rw [div_le_iff₀ (by norm_num)]; linarith only [hN, h.S1])
  intro d hd x hx hx'
  rw [pow_one] at h
  exact pay_poly (m:=C) (n:=N) hL hd
    ((pow_le_pow_left₀ hx hx' _).trans (geom_poly hL (by norm_num) (by norm_num) h)) (by positivity)

theorem tail_at (h : G S L) (hA : 1 ≤ A) (hAS : A ≤ S) {N C : ℕ} (hN : (N:ℝ) ≤ S + 20)
    (hC : (C:ℝ) ≤ S) :
    ∀ k n s u d e : ℕ,
      (k:ℝ) ≤ 2*A*L → n+s = senders L → s ≤ 3 → u ≤ 2 → (d:ℝ) ≤ L ^ C → (e:ℝ) ≤ L ^ C →
      (1 + Angle.loss (senders L)) ^ k * (((2 : ℝ) ^ s) ^ u *
        ((1 + (97/100:ℝ) ^ n) ^ k *
        ((1 + d * (97/100:ℝ) ^ cutoff A L) ^ n *
          (1 + e * ((2 : ℝ) ^ s * (1/16)) ^ cutoff A L)) - 1)) ≤ 1 / L ^ N := by
  have hL : (768:ℝ) ≤ L := le_trans (by norm_num) h.L1
  have hl := log_count_at h hA hAS
  have hc := norm_power_at h hA hAS (N := N) (by linarith only [hN])
  have ht := senders_upper_at h
  have hn := senders_at h (p := 1) (by norm_num) (X := ((2+(N+1):ℕ):ℝ)/(1-97/100)) (by
    have := le_self_pow₀ h.S1 (show 3 ≠ 0 by norm_num)
    rw [div_le_iff₀ (by norm_num)]; push_cast; linarith only [hN, h.S1, this])
  have hd' := support_at h hA (C := C) (N := 2+(N+1)) (by push_cast; linarith only [hN, hC])
  have he' := support_at h hA (C := C) (N := N+1) (by push_cast; linarith only [hN, hC])
  intro k n s u d e hk hns hs hu hd he
  have hL' : 0 < L := by linarith only [hL]
  have h0 : 1 ≤ L := by linarith only [hL]
  have heps : 1/L^(N+1) ≤ 1/6 := (unit_scale h0 N).trans
    (one_div_le_one_div_of_le (by norm_num) (by linarith only [hL]))
  have hC := (hc k (Angle.loss (senders L)) hk (Angle.loss_nonneg _) le_rfl).1
  have hit : (n:ℝ) ≤ L ^ 2 := (show (n:ℝ) ≤ senders L by
    exact_mod_cast (show n ≤ senders L by omega)).trans
      (ht.trans (le_self_pow₀ h0 (by decide)))
  have h1 : (k:ℝ) * (97/100:ℝ)^n ≤ 1/L^(N+1) := by
    refine pay_poly (m:=2) (n:=N+1) hL' (hk.trans hl) (geom_poly hL' ?_ ?_ ?_) (by positivity)
    · norm_num
    · norm_num
    · rw [pow_one,← hns,Nat.cast_add n s] at hn
      linarith only [hn,show (s:ℝ) ≤ 3 by exact_mod_cast hs]
  have h2 := pay_poly (m:=2) (n:=N+1) hL' hit (hd' d hd (97/100) (by norm_num) le_rfl)
    (by positivity)
  have h3 : (2:ℝ)^s * (1/16) ≤ 97/100 := by
    linarith only [pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) hs]
  have h4 := he' e he _ (by positivity) h3
  have h5 := triple_estimate (by positivity) (by positivity) (by positivity) h1 h2 h4 heps
  have hC' : 0 ≤ (1 + Angle.loss (senders L)) ^ k := by
    have := Angle.loss_nonneg (senders L)
    positivity
  rw [← mul_assoc]
  apply le_trans (mul_le_mul_of_nonneg_left h5 (by positivity))
  apply le_trans (mul_le_mul_of_nonneg_right
    (mul_le_mul hC (marked_count hs hu).2 (by positivity) (by norm_num)) (by positivity))
  linarith only [absorb_const hL' hL N]

theorem many_at (h : G S L) {C : ℝ} (hc : 2*C ≤ log L ^ 2) : ∀ n : ℕ, senders L ≤ n + 3 →
      C * L * log L ≤ n * log L ^ 27 := by
  intro n hn
  have hL := h.Lpos
  have he := zero_lt_one.trans_le h.one
  have ht : 6 ≤ senders L := senders_big_nat h (by norm_num)
  have hn' : senders L ≤ 2*n := by omega
  have hn'' : raw L 24 ≤ 2*(n:ℝ) :=
    (senders_low L).trans (by exact_mod_cast hn')
  calc
    _ ≤ (log L ^ 2 / 2) * L * log L :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (by linarith only [hc]) hL.le) he.le
    _ = raw L 24 * (log L ^ 27 / 2) := by unfold raw; field_simp
    _ ≤ 2*(n:ℝ) * (log L ^ 27 / 2) := mul_le_mul_of_nonneg_right hn'' (by positivity)
    _ = _ := by ring

theorem arc_loss_at (h : G S L) (hA : 1 ≤ A) (hAS : A ≤ S) (hδ : 0 < δ) (hd : δ⁻¹ ≤ S) {g : ℕ}
    (hg : (g:ℝ) ≤ S) :
    ∀ d : ℕ, d ≤ g+4 → Arc.loss (senders L) d ≤ δ/(200*A) := by
  have hA0 := zero_lt_one.trans_le hA
  have hS0 := zero_lt_one.trans_le h.S1
  have hε : 0 < δ/(200*A) := by positivity
  let C := 432 * 384^3 + 216 * 64 * ((g+4:ℕ):ℝ)
  have hinv : 2/(δ/(200*A)) = 400 * (A * δ⁻¹) := by field_simp; ring
  have hAd : A * δ⁻¹ ≤ S^2 := by
    rw [sq]; exact mul_le_mul hAS hd (by positivity) hS0.le
  have hS23 : S^2 ≤ S^3 := pow_le_pow_right₀ h.S1 (by norm_num)
  have h1 := normalizer_at h (N := 1) (by push_cast; linarith only [hS0])
  have hL : 2/(δ/(200*A)) ≤ L := by
    have := h.dom3 (c := 400 * (A * δ⁻¹)) (by linarith only [hAd, hS23, hS0, pow_pos hS0 3])
      (p := 0) (by norm_num)
    rw [hinv]; simpa using this
  have ht : 2*C/(δ/(200*A)) ≤ (senders L : ℝ) := by
    apply senders_big h
    have hC : C ≤ 10^12 * S := by
      unfold C; push_cast; linarith only [hg, h.S1]
    calc _ = C * (2/(δ/(200*A))) := by ring
      _ ≤ 10^12 * S * (400 * S^2) := by
        rw [hinv]
        exact mul_le_mul hC (by linarith only [hAd]) (by positivity) (by positivity)
      _ ≤ _ := by
        have := pow_pos hS0 3
        nlinarith only [this]
  have ht' : 0 < senders L := lt_of_lt_of_le (by norm_num) (senders_big_nat h (m := 1) (by norm_num))
  intro d hd
  have h2 : (432 * 384^3 + 216 * 64 * (d:ℝ)) / (senders L:ℝ) ≤ δ/(200*A)/2 := by
    rw [div_le_iff₀ (by positivity)]
    have h := (div_le_iff₀ hε).mp ht
    unfold C at h
    linarith only [h, show (d:ℝ) ≤ (↑(g+4:ℕ):ℝ) by exact_mod_cast hd]
  have h3 : 5 * √(senders L:ℝ) * (4/5:ℝ)^(senders L) ≤ 1/L := by
    rw [pow_one] at h1
    apply le_trans _ h1
    exact mul_le_mul (mul_le_mul_of_nonneg_right (by norm_num) (Real.sqrt_nonneg _))
      (pow_le_pow_of_le_one (by norm_num) (by norm_num) (Nat.sub_le _ _))
      (by positivity) (by positivity)
  have h4 : 1/L ≤ δ/(200*A)/2 := by
    have hL' : 0 < L := lt_of_lt_of_le (by positivity) hL
    rw [div_le_iff₀ hL']
    linarith only [(div_le_iff₀ hε).mp hL]
  unfold Arc.loss
  linarith only [h2,h3,h4]

theorem near_at (h : G S L) (hδ : 0 < δ) (hd : δ⁻¹ ≤ S) :
    ∀ (n : ℕ) (R : ℝ), n ≤ senders L → 64*(log L)^27 ≤ R →
      radiusX n (exp (δ*L/50)) (exp (-(δ*L)/2)) (exp (δ*L/50)) (exp (-R)) R ≤
        exp (-(δ*L)/4) := by
  have hS := h.S5
  have hS1 := h.S1
  have ht := senders_upper_at h
  have hL := h.Lpos
  have he := h.one
  have hx : 20 ≤ δ * L := by
    simpa using h.lin hδ hd (c := 20) (by norm_num) (by linarith only [hS, hS1]) (p := 0) (by norm_num)
  have h := h.lin hδ hd (c := 100) (by norm_num) (by linarith only [hS, hS1]) (p := 1) (by norm_num)
  intro n R hn hR
  have hn' : (n:ℝ) ≤ exp (log L) := by
    rw [exp_log hL]
    exact (show (n:ℝ) ≤ senders L by exact_mod_cast hn).trans ht
  rw [pow_one] at h
  have hi : (n:ℝ) ≤ exp (δ * L / 100) := hn'.trans (exp_le_exp.mpr (by linarith only [h]))
  refine near_bound hx hi (exp_pos _).le le_rfl (exp_pos _).le le_rfl (exp_pos _).le
    le_rfl (exp_pos _).le ?_
  apply (mul_le_mul_of_nonneg_right hn' (by positivity)).trans
  rw [← exp_add,← exp_add,Real.exp_le_one_iff]
  linarith only [hR,he,le_self_pow₀ he (by decide : (27:ℕ) ≠ 0)]

theorem mid_at (h : G S L) {D : ℝ} (hδ : 0 < δ) (hD : 0 ≤ D)
    (hm1 : 2*(4 + 4*D + δ) ≤ log L ^ 2) (hm2 : 2*(δ + 16*A) ≤ log L ^ 2) :
    ∀ (k n z : ℕ) (R : ℝ), (k:ℝ) ≤ 2*A*L → senders L ≤ n+3 →
      (z:ℝ) ≤ exp (D*L) → 64*(log L)^27 ≤ R →
      radiusY n z (exp (δ*L/50)) (exp (-R)) (exp (-(log L)^27)) R *
        (5 * √(senders L:ℝ))^k ≤ exp (-(δ*L)/4) := by
  let C := 4 + 4*D + δ
  have h1 := many_at h (C := C) hm1
  have h2 := many_at h hm2
  have ht := senders_upper_at h
  have hL : (5:ℝ) ≤ L := le_trans (by norm_num) h.L1
  have he : 4 ≤ log L := by linarith only [h.big]
  intro k n z R hk hn hz hR
  have hL' : 0 < L := by linarith only [hL]
  have he' : 1 ≤ log L := by linarith only [he]
  have hs : 4 ≤ (log L)^27 := he.trans (le_self_pow₀ he' (by decide))
  have hC : 0 ≤ C := by unfold C; positivity
  have hi : 4*(1 + D*L + δ*L/50) ≤ n * log L ^ 27 := by
    apply le_trans _ (h1 n hn)
    apply le_trans _ (le_mul_of_one_le_right (mul_nonneg hC hL'.le) he')
    unfold C
    linarith only [hL,mul_pos hδ hL']
  have h3 := mid_bound hs (Nat.cast_nonneg z) hz (exp_pos _).le (X:=δ*L) le_rfl hR
    (exp_pos _).le le_rfl (exp_pos _).le le_rfl hi
  have h4 : 5 * √(senders L:ℝ) ≤ exp (2*log L) := by
    rw [two_mul,exp_add,exp_log hL']
    apply mul_le_mul hL _ (by positivity) hL'.le
    apply le_of_sq_le_sq _ hL'.le
    rw [Real.sq_sqrt (by positivity)]
    nlinarith only [ht,hL]
  apply (mul_le_mul h3 (pow_le_pow_left₀ (by positivity) h4 k) (by positivity) (by positivity)).trans
  rw [← exp_nat_mul,← exp_add,exp_le_exp]
  linarith only [h2 n hn,mul_le_mul_of_nonneg_right hk (zero_le_one.trans he'),
    le_mul_of_one_le_right (mul_pos hδ hL').le he']

theorem integrated_at (h : G S L) {D : ℝ} (hA : 1 ≤ A) (hAS : A ≤ S) (hδ : 0 < δ) (hd : δ⁻¹ ≤ S)
    (hD : 0 ≤ D) {g N : ℕ} (hg : (g:ℝ) ≤ S) (hN : (N:ℝ) ≤ S + 50)
    (hm1 : 2*(4 + 4*D + δ) ≤ log L ^ 2) (hm2 : 2*(δ + 16*A) ≤ log L ^ 2) :
    ∀ (k n z d : ℕ) (R P : ℝ),
      (k:ℝ) ≤ 2*A*L → n ≤ senders L → senders L ≤ n+3 → (z:ℝ) ≤ exp (D*L) →
      d ≤ g+4 → 64*(log L)^27 ≤ R → 0 < P → P⁻¹ ≤ exp (δ*L/100) →
      (radiusX n (exp (δ*L/50)) (exp (-(δ*L)/2)) (exp (δ*L/50)) (exp (-R)) R *
        exp ((k:ℝ) * Arc.loss (senders L) d) +
      radiusY n z (exp (δ*L/50)) (exp (-R)) (exp (-(log L)^27)) R *
        (5 * √(senders L:ℝ))^k) / P ≤ 1 / L ^ N := by
  have hA' := zero_lt_one.trans_le hA
  have hS := h.S5
  have hS1 := h.S1
  have hε : 0 < δ/(200*A) := by positivity
  have h1 := near_at h hδ hd
  have h2 := mid_at h hδ hD hm1 hm2
  have h3 := arc_loss_at h hA hAS hδ hd hg
  have hx : 20 ≤ δ * L := by
    simpa using h.lin hδ hd (c := 20) (by norm_num) (by linarith only [hS, hS1]) (p := 0) (by norm_num)
  have h4 := h.lin hδ hd (c := 8*N) (by positivity) (by linarith only [hS, hS1, hN]) (p := 1) (by norm_num)
  have hL := h.Lpos
  intro k n z d R P hk hn hn' hz hd hR hP hP'
  have hZ : (k:ℝ) * Arc.loss (senders L) d ≤ δ*L/100 := by
    apply (mul_le_mul_of_nonneg_left (h3 d hd) (Nat.cast_nonneg k)).trans
    apply (mul_le_mul_of_nonneg_right hk hε.le).trans
    exact le_of_eq (by field_simp; norm_num)
  apply (arc_bound hx (h1 n R hn hR) hZ (h2 k n z R hk hn' hz hR) hP hP').trans
  rw [pow_one] at h4
  exact exp_poly hL (by linarith only [h4])

theorem total_at (h : G S L) (hA : 1 ≤ A) (hAS : A ≤ S) (hδ : 0 < δ) (hd : δ⁻¹ ≤ S)
    (hB : 0 ≤ B) {g v N : ℕ} (hg : (g:ℝ) ≤ S) (hv : (v:ℝ) ≤ S) (hN : (N:ℝ) ≤ S)
    (hm1 : 2*(4 + 4*B + δ) ≤ log L ^ 2) (hm2 : 2*(δ + 16*A) ≤ log L ^ 2)
    (hC : 400 * v / δ ≤ log L ^ 23) {R : ℝ} (hR : 64*(log L)^27 ≤ R) :
    ScaleCB.Total A δ B L R g v N := by
  have hN' : ((N+1:ℕ):ℝ) ≤ S + 20 := by push_cast; linarith only [hN]
  have hN'' : ((N+1:ℕ):ℝ) ≤ S + 50 := by linarith only [hN']
  have hL : (4:ℝ) ≤ L := le_trans (by norm_num) h.L1
  have hp := prior_at h hδ hd
  have hi := integrated_at h hA hAS hδ hd hB hg hN'' hm1 hm2
  have hr := restoration_at h hA hAS hδ hd hN'' hC
  have ht := tail_at h hA hAS hN' hv
  have hw := row_at h hA hAS hN''
  intro k n b j z d e w P hk hn hb hj hz hd he hv hP
  obtain ⟨hpos, hinv⟩ := hp _ hP
  have hn' : n ≤ senders L := by omega
  unfold assignmentError
  exact ScaleCB.add_errors hL
    (hi k n z (b + 1 + g) R P hk hn' (by omega) hz (by omega) hR hpos hinv)
    (hr w d n b k (exp (δ*L/100)) P hv hd hn' hb hk (exp_pos _).le le_rfl hpos hinv)
    (ht k n b j d e hk hn hb hj hd he) (hw k j hk hj)

/-! Los testigos de `choose_width`, explícitos. -/
def wT (δ α : ℝ) : ℝ := 2*δ/α
def wy (δ α : ℝ) (g : ℕ) : ℝ := δ / (200 * (exp (wT δ α) + g))
def wσ (A δ α : ℝ) (g : ℕ) : ℝ := (wy δ α g)^2 / (8*A)
def wη (A δ α : ℝ) (g : ℕ) : ℝ := wy δ α g / (4*A)

theorem width_at {α : ℝ} (hA : 0 < A) (hδ : 0 < δ) (hα : 0 < α) (g : ℕ) :
    0 ≤ wT δ α ∧ 0 < wσ A δ α g ∧ 0 < wη A δ α g ∧
      ∀ L k R w : ℝ, 0 ≤ L → 0 ≤ k → k ≤ 2*A*L → R ≤ wσ A δ α g*L → w ≤ k*wη A δ α g →
        2*(δ*L) ≤ ((⌊α * L⌋₊ + 1 : ℕ):ℝ)*wT δ α ∧
        exp (wT δ α) * (w + √(k * (wσ A δ α g * L))) ≤ δ*L/4 ∧
        (g:ℝ) * (w + √(k * R)) ≤ δ*L/200 := by
  unfold wσ wη wy
  let T := 2*δ/α
  change 0 ≤ T ∧ _
  rw [show wT δ α = T from rfl]
  let y := δ / (200 * (exp T + g))
  let σ := y^2 / (8*A)
  let η := y / (4*A)
  have hy : 0 < y := by unfold y; positivity
  have hσ : 0 < σ := by unfold σ; positivity
  have hη : 0 < η := by unfold η; positivity
  have hT : 0 ≤ T := by unfold T; positivity
  refine ⟨hT,hσ,hη,?_⟩
  intro L k R w hL hk hk' hr hw
  change R ≤ σ * L at hr
  change w ≤ k * η at hw
  change _ ∧ exp T * (w + √(k * (σ * L))) ≤ _ ∧ _
  have h1 : w ≤ y*L/2 := by
    apply hw.trans
    apply (mul_le_mul_of_nonneg_right hk' hη.le).trans
    exact le_of_eq (by unfold η; field_simp; ring)
  have h2 : √(k * (σ * L)) ≤ y*L/2 := by
    apply Real.sqrt_le_iff.mpr
    refine ⟨by positivity, (mul_le_mul_of_nonneg_right hk' (mul_nonneg hσ.le hL)).trans ?_⟩
    exact le_of_eq (by unfold σ; field_simp; ring)
  have hw' : w + √(k * (σ * L)) ≤ y*L := by linarith only [h1,h2]
  have h3 : (exp T + g) * (y*L) = δ*L/200 := by unfold y; field_simp
  refine ⟨?_,?_,?_⟩
  · push_cast
    apply le_trans _ (mul_le_mul_of_nonneg_right (Nat.lt_floor_add_one (α*L)).le hT)
    exact le_of_eq (by unfold T; field_simp)
  · apply (mul_le_mul_of_nonneg_left hw' (exp_pos _).le).trans
    linarith only [h3, mul_nonneg (Nat.cast_nonneg (α := ℝ) g) (mul_nonneg hy.le hL),
      mul_nonneg hδ.le hL]
  · have he := add_le_add (le_refl w) (Real.sqrt_le_sqrt (mul_le_mul_of_nonneg_left hr hk))
    apply (mul_le_mul_of_nonneg_left (he.trans hw') (Nat.cast_nonneg g)).trans
    exact (mul_le_mul_of_nonneg_right (le_add_of_nonneg_left (exp_pos T).le)
      (mul_nonneg hy.le hL)).trans_eq h3

/-- Suma de los parámetros: el umbral depende de ella sólo por su logaritmo. -/
def size (A δ α B : ℝ) (g v N : ℕ) : ℝ :=
  1 + A + δ + δ⁻¹ + B + (wσ A δ α g)⁻¹ + g + v + N

/-- Umbral para `log L`. -/
def X₀ (A δ α B : ℝ) (g v N : ℕ) : ℝ :=
  max (max (10^4) (12 * log (size A δ α B g v N)))
    (max (max ((6*A/wη A δ α g) ^ ((1:ℝ)/56)) ((46080*A) ^ ((1:ℝ)/56)))
      (max ((400*v/δ) ^ ((1:ℝ)/23))
        (max (√(2*(4 + 4*B + δ))) (√(2*(δ + 16*A))))))

theorem root_le {x y : ℝ} (hx : 0 ≤ x) (n : ℕ) (hn : n ≠ 0) (h : x ^ ((1:ℝ)/n) ≤ y) : x ≤ y ^ n := by
  calc x = (x ^ ((1:ℝ)/n)) ^ n := by
        rw [one_div]; exact (Real.rpow_inv_natCast_pow hx hn).symm
    _ ≤ _ := pow_le_pow_left₀ (rpow_nonneg hx _) h n

/-- `Ready` en todo `L` con `log L ≥ X₀`. -/
theorem ready_at {α : ℝ} {g : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ) (hα : 0 < α) (hB : 0 ≤ B)
    (hg : 0 < g) (v N : ℕ) (hL : 0 < L) (hX : X₀ A δ α B g v N ≤ log L) :
    ScaleCB.Ready A δ α B (wT δ α) (wσ A δ α g) L g v N := by
  have hA' := zero_lt_one.trans_le hA
  obtain ⟨hT,hσ,hη,hwidth⟩ := width_at hA' hδ hα g
  unfold X₀ at hX
  simp only [max_le_iff] at hX
  obtain ⟨⟨x1,x2⟩,⟨x3,x4⟩,x5,x6,x7⟩ := hX
  have he : 0 < log L := lt_of_lt_of_le (by norm_num) x1
  have y3 : 6*A/wη A δ α g ≤ log L ^ 56 := root_le (by positivity) 56 (by norm_num) (by exact_mod_cast x3)
  have y4 : 46080*A ≤ log L ^ 56 := root_le (by positivity) 56 (by norm_num) (by exact_mod_cast x4)
  have y5 : 400*v/δ ≤ log L ^ 23 := root_le (by positivity) 23 (by norm_num) (by exact_mod_cast x5)
  have y6 := (Real.sqrt_le_left he.le).mp x6
  have y7 := (Real.sqrt_le_left he.le).mp x7
  have i1 := inv_pos.mpr hδ
  have i2 := inv_pos.mpr hσ
  have i3 := Nat.cast_nonneg (α := ℝ) g
  have i4 := Nat.cast_nonneg (α := ℝ) v
  have i5 := Nat.cast_nonneg (α := ℝ) N
  have hS : size A δ α B g v N = 1 + A + δ + δ⁻¹ + B + (wσ A δ α g)⁻¹ + g + v + N := rfl
  have h : G (size A δ α B g v N) L :=
    ⟨by linarith only [hS,hA',hδ,hB,i1,i2,i3,i4,i5], hL, by linarith only [x1], x2⟩
  have hAS : A ≤ size A δ α B g v N := by linarith only [hS,hA',hδ,hB,i1,i2,i3,i4,i5]
  have hdS : δ⁻¹ ≤ size A δ α B g v N := by linarith only [hS,hA',hδ,hB,i1,i2,i3,i4,i5]
  have hsS : (wσ A δ α g)⁻¹ ≤ size A δ α B g v N := by linarith only [hS,hA',hδ,hB,i1,i2,i3,i4,i5]
  have hgS : (g:ℝ) ≤ size A δ α B g v N := by linarith only [hS,hA',hδ,hB,i1,i2,i3,i4,i5]
  have hvS : (v:ℝ) ≤ size A δ α B g v N := by linarith only [hS,hA',hδ,hB,i1,i2,i3,i4,i5]
  have hNS : (N:ℝ) ≤ size A δ α B g v N := by linarith only [hS,hA',hδ,hB,i1,i2,i3,i4,i5]
  have ht := sender_range_at h hgS
  refine ⟨hg, ht.1, ht.2, demand_at h hA, counts_at h hA y4, ?_,
    total_at h hA hAS hδ hdS hB hgS hvS hNS y6 y7 y5 le_rfl⟩
  intro J inst ξ m u d b k budget hk hd hb hh
  obtain ⟨hx,hxr,hrs,hs,hpoly⟩ := gap_at h hA hδ hdS hσ hsS hvS
  have htilt := tilt_at hA hη hL he y3
  have hw : ∑ j, |2 * (k j / (senders L:ℝ)) - 1| ≤ (Fintype.card J:ℝ) * wη A δ α g := by
    apply (Finset.sum_le_sum (fun j _ => htilt _ (hh j))).trans
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  obtain ⟨hr,hS,hR⟩ := hwidth L _ _ _ budget.Lpos.le (Nat.cast_nonneg _) hk hrs hw
  have hcard : (Arc.countShort J ⌊α*L⌋₊:ℝ) ≤ exp (δ * L / 1000) :=
    budget.short_count hk (show ⌊α*L⌋₊ ≤ 10*⌊α*L⌋₊ by omega)
  exact ⟨hrs, Arc.tune _ hx hT hr hb hS hR hg hxr hs (hd.trans hpoly) hcard le_rfl⟩

/-- Umbral en el número de vértices, con `L = log n`. -/
def N₀ (A δ α B : ℝ) (g v N : ℕ) : ℕ := ⌈exp (exp (X₀ A δ α B g v N))⌉₊

/-- **La fila 009:1904 con umbral explícito.** Los parámetros `δ, α, u` y el primer filtro son los de
`ScaleCB.choose`; el segundo filtro queda para todo `n ≥ N₀ A δ α B g (u+1) N`. -/
theorem choose_explicit {A ξ B : ℝ} (hA : 1 ≤ A) (hξ : 0 < ξ) (hB : 0 ≤ B) (m N : ℕ) :
    ∃ (δ α : ℝ) (u : ℕ), 0 < δ ∧ 0 < α ∧
      (∀ᶠ L : ℝ in atTop, Support82.Budget A ξ δ L m u ⌊α*L⌋₊) ∧
      ∀ g : ℕ, 0 < g → 0 < wσ A δ α g ∧
        (∀ L : ℝ, exp (X₀ A δ α B g (u+1) N) ≤ L →
          ScaleCB.Ready A δ α B (wT δ α) (wσ A δ α g) L g (u+1) N) ∧
        ∀ n : ℕ, N₀ A δ α B g (u+1) N ≤ n →
          ScaleCB.Ready A δ α B (wT δ α) (wσ A δ α g) (log n) g (u+1) N := by
  obtain ⟨δ, hδ, hd, hm⟩ := Support82.choose_delta m hξ
  obtain ⟨α, u, hα, hb⟩ := Support82.choose_budget (zero_lt_one.trans_le hA) hξ hδ hd hm
  have key : ∀ g : ℕ, 0 < g → ∀ L : ℝ, exp (X₀ A δ α B g (u+1) N) ≤ L →
      ScaleCB.Ready A δ α B (wT δ α) (wσ A δ α g) L g (u+1) N := fun g hg L hL =>
    have hL' := (exp_pos _).trans_le hL
    ready_at hA hδ hα hB hg (u+1) N hL' ((Real.le_log_iff_exp_le hL').mpr hL)
  refine ⟨δ, α, u, hδ, hα, hb, fun g hg =>
    ⟨(width_at (zero_lt_one.trans_le hA) hδ hα g).2.1, key g hg, fun n hn => key g hg _ ?_⟩⟩
  have h1 : exp (exp (X₀ A δ α B g (u+1) N)) ≤ (n:ℝ) := Nat.ceil_le.mp hn
  exact (Real.le_log_iff_exp_le ((exp_pos _).trans_le h1)).mpr h1

/-- Control: recupera literalmente el enunciado de `ScaleCB.choose`. -/
theorem choose_again {A ξ B : ℝ} (hA : 1 ≤ A) (hξ : 0 < ξ) (hB : 0 ≤ B) (m N : ℕ) :
    ∃ (δ α : ℝ) (u : ℕ), 0 < δ ∧ 0 < α ∧
      (∀ᶠ L : ℝ in atTop, Support82.Budget A ξ δ L m u ⌊α*L⌋₊) ∧
      ∀ g : ℕ, 0 < g → ∃ W η₀ : ℝ, 0 < η₀ ∧
        ∀ᶠ L : ℝ in atTop, ScaleCB.Ready A δ α B W η₀ L g (u+1) N := by
  obtain ⟨δ, α, u, hδ, hα, hb, h⟩ := choose_explicit hA hξ hB m N
  exact ⟨δ, α, u, hδ, hα, hb, fun g hg =>
    ⟨_, _, (h g hg).1, (eventually_ge_atTop _).mono (h g hg).2.1⟩⟩

/-! ## Forma cerrada: `δ, α, u` explícitos (los testigos de `choose_delta` y `choose_budget`). -/
def δ₁ (ξ : ℝ) (m : ℕ) : ℝ := ξ / 100 / (m + 1)
def α₁ (A ξ : ℝ) (m : ℕ) : ℝ := δ₁ ξ m / (20000 * (4000 * A / δ₁ ξ m))
def u₁ (A ξ : ℝ) : ℕ := ⌈(12 * A + 2 * ξ) / ξ⌉₊

theorem sparse_at (hA : 0 < A) (hδ : 0 < δ) : ∀ L : ℝ, 0 ≤ L →
      ∃ d : ℝ, 0 ≤ d ∧
        2 * A * L * exp (-d) + 10 * (⌊δ / (20000 * (4000 * A / δ)) * L⌋₊ : ℝ) * d ≤ δ * L / 1000 := by
  let d := 4000 * A / δ
  have hd : 0 < d := by unfold d; positivity
  let α := δ / (20000 * d)
  have hα : 0 < α := by unfold α; positivity
  refine fun L hL => ⟨d, hd.le, ?_⟩
  change 2 * A * L * exp (-d) + 10 * (⌊α * L⌋₊ : ℝ) * d ≤ _
  have hdec : exp (-d) ≤ 1 / d := by
    rw [exp_neg, ← one_div]
    exact one_div_le_one_div_of_le hd ((le_add_of_nonneg_right zero_le_one).trans (add_one_le_exp d))
  calc
    _ ≤ 2 * A * L * (1 / d) + 10 * (α * L) * d := by
      gcongr
      exact Nat.floor_le (by positivity)
    _ = _ := by
      have he : α * d = δ / 20000 := by unfold α; field_simp
      have he' : A / d = δ / 4000 := by unfold d; field_simp
      linear_combination 10 * L * he + 2 * L * he'

/-- La fila con `δ, α, u, W, η₀` y `N₀` dados por fórmulas cerradas en `A, ξ, B, m, g, N`. -/
theorem choose_closed {A ξ B : ℝ} (hA : 1 ≤ A) (hξ : 0 < ξ) (hB : 0 ≤ B) (m N : ℕ) :
    0 < δ₁ ξ m ∧ 0 < α₁ A ξ m ∧
      (∀ᶠ L : ℝ in atTop, Support82.Budget A ξ (δ₁ ξ m) L m (u₁ A ξ) ⌊α₁ A ξ m*L⌋₊) ∧
      ∀ g : ℕ, 0 < g → 0 < wσ A (δ₁ ξ m) (α₁ A ξ m) g ∧
        ∀ n : ℕ, N₀ A (δ₁ ξ m) (α₁ A ξ m) B g (u₁ A ξ+1) N ≤ n →
          ScaleCB.Ready A (δ₁ ξ m) (α₁ A ξ m) B (wT (δ₁ ξ m) (α₁ A ξ m))
            (wσ A (δ₁ ξ m) (α₁ A ξ m) g) (log n) g (u₁ A ξ+1) N := by
  have hA' := zero_lt_one.trans_le hA
  have hδ : 0 < δ₁ ξ m := by unfold δ₁; positivity
  have hα : 0 < α₁ A ξ m := by unfold α₁; positivity
  have hd : δ₁ ξ m ≤ ξ / 100 := div_le_self (by positivity) (by simp)
  have hm : m * δ₁ ξ m ≤ ξ / 100 := by
    unfold δ₁
    rw [← mul_div_assoc, div_le_iff₀ (by positivity)]
    linarith only [hξ]
  refine ⟨hδ, hα, ?_, fun g hg => ⟨(width_at hA' hδ hα g).2.1, fun n hn => ?_⟩⟩
  · filter_upwards [eventually_ge_atTop (1 : ℝ), eventually_ge_atTop (2 / α₁ A ξ m),
      Support82.linear_exp hξ (2 * A + 1), Support82.eventually_poly hA' (u₁ A ξ)] with L hL hαL hl hp
    refine ⟨hA', hξ, hδ, hd, hm, (div_le_iff₀ hξ).mp (Nat.le_ceil _), hL,
      Nat.le_floor ?_, sparse_at hA' hδ L (zero_le_one.trans hL), ?_, hp⟩
    · push_cast
      rw [mul_comm]
      exact (div_le_iff₀ hα).mp hαL
    · linarith only [hl]
  · have h1 : exp (exp (X₀ A (δ₁ ξ m) (α₁ A ξ m) B g (u₁ A ξ+1) N)) ≤ (n:ℝ) := Nat.ceil_le.mp hn
    have h2 := (Real.le_log_iff_exp_le ((exp_pos _).trans_le h1)).mpr h1
    have h3 := (exp_pos _).trans_le h2
    exact ready_at hA hδ hα hB hg _ N h3 ((Real.le_log_iff_exp_le h3).mpr h2)

/-- Altura: si los parámetros y `1/η` son a lo sumo `Z`, entonces `X₀ ≤ 10^5·Z`. Con `Z` de altura 2
en `X` esto es `N₀ ≤ exp₄`. -/
theorem X₀_le {α Z : ℝ} {g v N : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ) (hα : 0 < α) (hB : 0 ≤ B)
    (hZ : size A δ α B g v N ≤ Z) (hη : (wη A δ α g)⁻¹ ≤ Z) : X₀ A δ α B g v N ≤ 10^5 * Z := by
  have hA' := zero_lt_one.trans_le hA
  obtain ⟨_,hσ,hη',_⟩ := width_at hA' hδ hα g
  have i1 := inv_pos.mpr hδ
  have i2 := inv_pos.mpr hσ
  have i3 := Nat.cast_nonneg (α := ℝ) g
  have i4 := Nat.cast_nonneg (α := ℝ) v
  have i5 := Nat.cast_nonneg (α := ℝ) N
  have hS : size A δ α B g v N = 1 + A + δ + δ⁻¹ + B + (wσ A δ α g)⁻¹ + g + v + N := rfl
  have hs1 : 1 ≤ size A δ α B g v N := by linarith only [hS,hA',hδ,hB,i1,i2,i3,i4,i5]
  have hZ1 := hs1.trans hZ
  have zA : A ≤ Z := by linarith only [hZ,hS,hA',hδ,hB,i1,i2,i3,i4,i5]
  have zd : δ ≤ Z := by linarith only [hZ,hS,hA',hδ,hB,i1,i2,i3,i4,i5]
  have zd' : δ⁻¹ ≤ Z := by linarith only [hZ,hS,hA',hδ,hB,i1,i2,i3,i4,i5]
  have zB : B ≤ Z := by linarith only [hZ,hS,hA',hδ,hB,i1,i2,i3,i4,i5]
  have zv : (v:ℝ) ≤ Z := by linarith only [hZ,hS,hA',hδ,hB,i1,i2,i3,i4,i5]
  have hZ0 := zero_lt_one.trans_le hZ1
  have hY : 1 ≤ 10^5 * Z := by linarith only [hZ1]
  have root : ∀ (x : ℝ) (n : ℕ), 0 ≤ x → 2 ≤ n → x ≤ (10^5*Z)^2 → x ^ ((1:ℝ)/n) ≤ 10^5*Z := by
    intro x n hx hn h
    calc _ ≤ ((10^5*Z)^n) ^ ((1:ℝ)/n) :=
          rpow_le_rpow hx (h.trans (pow_le_pow_right₀ hY hn)) (by positivity)
      _ = _ := by rw [one_div]; exact Real.pow_rpow_inv_natCast (by positivity) (by omega)
  have hsq : Z ≤ Z^2 := le_self_pow₀ hZ1 (by norm_num)
  have q1 : A * (wη A δ α g)⁻¹ ≤ Z^2 := by
    rw [sq]; exact mul_le_mul zA hη (inv_pos.mpr hη').le hZ0.le
  have q2 : (v:ℝ) * δ⁻¹ ≤ Z^2 := by
    rw [sq]; exact mul_le_mul zv zd' i1.le hZ0.le
  have hE : (10^5*Z)^2 = 10^10 * Z^2 := by ring
  unfold X₀
  refine max_le (max_le (by linarith only [hZ1]) ?_) (max_le (max_le ?_ ?_) (max_le ?_ (max_le ?_ ?_)))
  · have := Real.log_le_sub_one_of_pos (zero_lt_one.trans_le hs1)
    linarith only [this, hZ, hZ1]
  · exact_mod_cast root _ 56 (by positivity) (by norm_num)
      (by rw [hE, div_eq_mul_inv]; linarith only [q1, hsq, hZ0])
  · exact_mod_cast root _ 56 (by positivity) (by norm_num) (by rw [hE]; linarith only [zA, hsq, hZ0])
  · exact_mod_cast root _ 23 (by positivity) (by norm_num)
      (by push_cast; rw [hE, div_eq_mul_inv]; linarith only [q2, hsq, hZ0])
  · rw [Real.sqrt_le_left (by positivity), hE]; linarith only [zB, zd, hsq, hZ1]
  · rw [Real.sqrt_le_left (by positivity), hE]; linarith only [zA, zd, hsq, hZ1]

/-- Con `Z ≤ exp₂ x`, `N₀ ≤ ⌈exp₄(x + 3)⌉`. -/
theorem N₀_le_exp4 {α x : ℝ} {g v N : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ) (hα : 0 < α) (hB : 0 ≤ B)
    (hx : 0 ≤ x) (hZ : size A δ α B g v N ≤ exp (exp x)) (hη : (wη A δ α g)⁻¹ ≤ exp (exp x)) :
    N₀ A δ α B g v N ≤ ⌈exp (exp (exp (exp (x + 3))))⌉₊ := by
  apply Nat.ceil_mono
  apply exp_le_exp.mpr
  apply exp_le_exp.mpr
  refine (X₀_le hA hδ hα hB hZ hη).trans ?_
  have h2 : (2:ℝ) ≤ exp 1 := by linarith only [Real.add_one_le_exp (1:ℝ)]
  have h3 : (10:ℝ)^5 ≤ exp 17 := by
    calc (10:ℝ)^5 ≤ 2^17 := by norm_num
      _ ≤ (exp 1)^17 := pow_le_pow_left₀ (by norm_num) h2 17
      _ = exp 17 := by rw [← exp_nat_mul]; norm_num
  have h4 : (18:ℝ) ≤ exp 3 := by
    calc (18:ℝ) ≤ 2.7^3 := by norm_num
      _ ≤ (exp 1)^3 := pow_le_pow_left₀ (by norm_num) (by linarith only [Real.exp_one_gt_d9]) 3
      _ = exp 3 := by rw [← exp_nat_mul]; norm_num
  have h5 : 1 ≤ exp x := Real.one_le_exp hx
  calc _ ≤ exp 17 * exp (exp x) := mul_le_mul_of_nonneg_right h3 (exp_pos _).le
    _ = exp (17 + exp x) := (exp_add _ _).symm
    _ ≤ _ := by
      apply exp_le_exp.mpr
      rw [exp_add]
      nlinarith only [h4, h5]

/-! ## Necesidad -/

/-- `Ready`, con cualquier `α, W, η₀`, obliga a `v ≤ 2·δ·(log L)^23`. -/
theorem ready_forces {α W η₀ : ℝ} {g v N : ℕ} (hL : 4 ≤ L) (hv : 1 ≤ v) (hδ : 0 < δ)
    (h : ScaleCB.Ready A δ α B W η₀ L g v N) (hA : 0 ≤ A) : (v:ℝ) ≤ 2 * δ * log L ^ 23 := by
  have hL0 : 0 < L := by linarith only [hL]
  have he : 0 < log L := Real.log_pos (by linarith only [hL])
  have hR : 0 ≤ Arc.innerRadius L := by unfold Arc.innerRadius; positivity
  have hLv : L ≤ L^v := le_self_pow₀ (by linarith only [hL]) (by omega)
  let d := ⌊L^v⌋₊
  have hd : (d:ℝ) ≤ L^v := Nat.floor_le (by positivity)
  have hd' : L^v < d + 1 := Nat.lt_floor_add_one _
  have hd4 : 0 < (d:ℝ) := by linarith only [hd', hLv, hL]
  have ht := h.total 0 (senders L) 0 0 0 d 0 1 1 (by push_cast; positivity) rfl (by norm_num) (by norm_num)
    (by rw [Nat.cast_zero]; exact (exp_pos _).le) hd (by rw [Nat.cast_zero]; positivity)
    (by rw [Nat.cast_one]; exact Real.one_le_exp (by positivity))
    (Real.exp_le_one_iff.mpr (neg_nonpos.mpr (Real.sqrt_nonneg _)))
  have r1 : 0 ≤ radiusX (senders L) (exp (δ*L/50)) (exp (-(δ*L)/2)) (exp (δ*L/50))
      (exp (-(Arc.innerRadius L))) (Arc.innerRadius L) := by unfold radiusX; positivity
  have r2 : tailBound (1 + Angle.loss (senders L)) (97/100) (1/16) 0 (senders L) 0 0 d 0 (cutoff A L)
      ≥ 0 := by
    unfold tailBound
    have : 1 ≤ (1 + (d:ℝ) * (97/100:ℝ)^cutoff A L)^(senders L) :=
      one_le_pow₀ (le_add_of_nonneg_right (by positivity))
    simp only [pow_zero, one_mul, Nat.cast_zero, zero_mul, add_zero, mul_one]
    linarith only [this]
  have r3 : 1 / L^N ≤ 1 := by
    rw [div_le_one (by positivity)]
    exact one_le_pow₀ (by linarith only [hL])
  have r4 : (d:ℝ)^(senders L) * exp (-(99/100*(δ*L))) ≤ restoreBound (exp (-(δ*L))) (exp (δ*L/100)) 1
      (1 + Angle.loss (senders L)) 0 (senders L) (countBound 1 (senders L) 0 d) := by
    unfold restoreBound countBound
    simp only [pow_zero, mul_one, one_mul, div_one]
    push_cast
    rw [← exp_add, show -(δ*L) + δ*L/100 = -(99/100*(δ*L)) by ring, mul_comm]
    apply mul_le_mul_of_nonneg_right _ (by positivity)
    exact le_mul_of_one_le_left (exp_pos _).le (le_add_of_nonneg_left (Nat.cast_nonneg _))
  have r5 : (d:ℝ)^(senders L) * exp (-(99/100*(δ*L))) ≤ 1 := by
    refine le_trans ?_ (ht.trans r3)
    unfold assignmentError rowError
    simp only [Nat.cast_zero, zero_mul, pow_zero, mul_one, exp_zero, div_one, add_zero]
    have r6 : 0 ≤ radiusY (senders L) 0 (exp (δ*L/50)) (exp (-(Arc.innerRadius L)))
      (exp (-(log L)^27)) (Arc.innerRadius L) := by unfold radiusY; positivity
    linarith only [r1, r2, r4, r6]
  have r7 : (senders L:ℝ) * log d ≤ δ * L := by
    rw [Real.exp_neg, ← div_eq_mul_inv, div_le_one (exp_pos _)] at r5
    have := Real.log_le_log (by positivity) r5
    rw [Real.log_pow, Real.log_exp] at this
    nlinarith only [this, mul_pos hδ hL0]
  have r8 : (v:ℝ) * log L ≤ 2 * log d := by
    have h1 : L^v ≤ (d:ℝ)^2 := by nlinarith only [hd', hLv, hL]
    have := Real.log_le_log (by positivity) h1
    rwa [Real.log_pow, Real.log_pow, Nat.cast_ofNat] at this
  have r9 : raw L 24 * (v * log L) ≤ 2 * (δ * L) := by
    calc _ ≤ (senders L:ℝ) * (2 * log d) :=
          mul_le_mul (senders_low L) r8 (by positivity) (Nat.cast_nonneg _)
      _ ≤ _ := by linarith only [r7]
  unfold raw at r9
  have e : L / log L^24 * (v * log L) = L * (v / log L^23) := by field_simp
  rw [e] at r9
  have r10 : (v:ℝ) / log L^23 ≤ 2 * δ := le_of_mul_le_mul_left (by linarith only [r9]) hL0
  exact (div_le_iff₀ (by positivity)).mp r10

/-- Con el primer filtro de `choose` (`Budget`) en el mismo `L`: **cualquier** elección de `δ, α, u, W, η₀`
obliga a `600·A·m ≤ ξ²·(log L)^23`. -/
theorem choose_forces {α W η₀ ξ : ℝ} {g u m N r : ℕ} (hL : 4 ≤ L)
    (hb : Support82.Budget A ξ δ L m u r)
    (h : ScaleCB.Ready A δ α B W η₀ L g (u+1) N) : 600 * A * m ≤ ξ^2 * log L ^ 23 := by
  have h1 := ready_forces hL (by omega) hb.δpos h hb.Apos.le
  have hA := hb.Apos
  have hξ := hb.ξpos
  have he : 0 < log L := Real.log_pos (by linarith only [hL])
  have h2 : 12 * A ≤ u * ξ := by linarith only [hb.many, hξ]
  push_cast at h1
  have h3 : (u:ℝ) * ξ ≤ 2 * δ * log L^23 * ξ :=
    mul_le_mul_of_nonneg_right (by linarith only [h1]) hξ.le
  have h4 := mul_le_mul_of_nonneg_right (h2.trans h3) (Nat.cast_nonneg (α := ℝ) m)
  have h5 := mul_le_mul_of_nonneg_right hb.moment (show 0 ≤ 2 * log L^23 * ξ by positivity)
  linarith only [h4, h5]

end
end Fila114
#print axioms Fila114.ready_at
#print axioms Fila114.choose_explicit
#print axioms Fila114.choose_again
#print axioms Fila114.choose_closed
#print axioms Fila114.N₀_le_exp4
#print axioms Fila114.ready_forces
#print axioms Fila114.choose_forces
