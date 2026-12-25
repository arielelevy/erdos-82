namespace Bounty.Regular82.Residue
open Real Filter Ent DirectScale
noncomputable section

/-- Base del umbral explícito de `packet_log`. -/
def YL (a b c α : ℝ) : ℝ := 1 + 4*a/(c*α) + 2*(a*log 3 + b)/c
/-- Umbral explícito de `packet_log`. -/
def TL (a b c α : ℝ) : ℝ := YL a b c α ^ (2/α)

theorem YL_ge {a b c α : ℝ} (ha : 0 < a) (hb : 0 ≤ b) (hc : 0 < c) (hα : 0 < α) :
    1 ≤ YL a b c α := by
  have := log_pos (show (1:ℝ) < 3 by norm_num)
  have h1 : 0 ≤ 4*a/(c*α) := by positivity
  have h2 : 0 ≤ 2*(a*log 3 + b)/c := by positivity
  unfold YL; linarith

theorem TL_ge {a b c α : ℝ} (ha : 0 < a) (hb : 0 ≤ b) (hc : 0 < c) (hα : 0 < α) :
    1 ≤ TL a b c α := one_le_rpow (YL_ge ha hb hc hα) (by positivity)

theorem packet_logE {a b c α : ℝ} (ha : 0 < a) (hb : 0 ≤ b) (hc : 0 < c) (hα : 0 < α)
    {d : ℕ} (hd : TL a b c α ≤ d) : a * log (2 * (d:ℝ) + 1) + b < c * (d:ℝ) ^ α := by
  have hY := YL_ge ha hb hc hα
  have hp : 1 ≤ (d:ℝ) := (TL_ge ha hb hc hα).trans hd
  have hp₀ : (0:ℝ) < d := by linarith
  have h3 := log_pos (show (1:ℝ) < 3 by norm_num)
  have hx : YL a b c α ≤ (d:ℝ)^(α/2) := by
    have h := rpow_le_rpow (by unfold TL; positivity) hd (show 0 ≤ α/2 by positivity)
    rwa [TL, ← rpow_mul (by linarith), show 2/α*(α/2) = 1 by field_simp, rpow_one] at h
  have hsq : (d:ℝ)^α = (d:ℝ)^(α/2) * (d:ℝ)^(α/2) := by
    rw [← rpow_add hp₀, add_halves]
  have hl := log_le_log (show 0 < 2 * (d:ℝ) + 1 by positivity)
    (show 2 * (d:ℝ) + 1 ≤ 3*d by linarith)
  rw [log_mul (by norm_num) hp₀.ne'] at hl
  have hle := log_le_rpow_div hp₀.le (show 0 < α/2 by positivity)
  set x := (d:ℝ)^(α/2)
  have hx1 : 1 ≤ x := hY.trans hx
  have e1 : 4*a/(c*α) * (c*α) = 4*a := by field_simp
  have e2 : 2*(a*log 3 + b)/c * c = 2*(a*log 3 + b) := by field_simp
  have e3 : a * (x/(α/2)) = (2*a/α) * x := by field_simp
  have e4 : (4*a/(c*α)) * c / 2 = 2*a/α := by field_simp; ring
  have p1 : 0 ≤ 4*a/(c*α) := by positivity
  have p2 : 0 ≤ 2*(a*log 3 + b)/c := by positivity
  have h5 : a * log d ≤ (2*a/α) * x := by
    rw [← e3]; exact mul_le_mul_of_nonneg_left hle ha.le
  have h6 : c * x * YL a b c α ≤ c * x * x := mul_le_mul_of_nonneg_left hx (by positivity)
  have h7 : c * x * YL a b c α = c*x + 2 * ((2*a/α) * x) + 2*(a*log 3 + b) * x := by
    rw [← e4, ← e2]; unfold YL; ring
  have h8 : a*log 3 + b ≤ (a*log 3 + b) * x := le_mul_of_one_le_right (by positivity) hx1
  have h9 : 0 < c * x := by positivity
  have h10 : 0 ≤ (2*a/α) * x := by positivity
  have h11 := mul_le_mul_of_nonneg_left hl ha.le
  have h12 : 0 ≤ a * log 3 + b := by positivity
  rw [hsq, ← mul_assoc]
  linarith

/-- Escala que cumple `ScaleOK`. -/
def scaleT (A β : ℝ) (d₀ : ℕ) : ℝ := 2 + d₀ + TL (2*(A+4)) 31 (β/200) (1/2) +
  TL (2*(A+4)) 31 (β/100*β/100) 1 + TL A 2 (1/64) (1/2)

/-- Escala a partir de la cual vale `prefix_packet`. -/
def prefT (C A : ℝ) : ℝ := 1 + TL (10*M C*(A+4)) (10*M C*12) (1/(128*(2:ℝ)^(alpha C))) (alpha C/2)

theorem scaleT_ge {A β : ℝ} (hA : 0 < A) (hβ : 0 < β) (d₀ : ℕ) : 2 ≤ scaleT A β d₀ ∧
    (d₀:ℝ) ≤ scaleT A β d₀ ∧ TL (2*(A+4)) 31 (β/200) (1/2) ≤ scaleT A β d₀ ∧
    TL (2*(A+4)) 31 (β/100*β/100) 1 ≤ scaleT A β d₀ ∧ TL A 2 (1/64) (1/2) ≤ scaleT A β d₀ := by
  have h1 := TL_ge (a := 2*(A+4)) (b := 31) (c := β/200) (α := 1/2) (by positivity) (by norm_num) (by positivity) (by norm_num)
  have h2 := TL_ge (a := 2*(A+4)) (b := 31) (c := β/100*β/100) (α := 1) (by positivity) (by norm_num) (by positivity) (by norm_num)
  have h3 := TL_ge (a := A) (b := 2) (c := 1/64) (α := 1/2) hA (by norm_num) (by norm_num) (by norm_num)
  have h4 : (0:ℝ) ≤ d₀ := Nat.cast_nonneg _
  unfold scaleT
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem scaleE {A β : ℝ} (hA : 0 < A) (hβ : 0 < β) (d₀ : ℕ) {d : ℕ} (h : scaleT A β d₀ ≤ d) :
    ScaleOK A β d₀ d := by
  obtain ⟨g1,g2,g3,g4,g5⟩ := scaleT_ge hA hβ d₀
  have hd : 2 ≤ d := by exact_mod_cast g1.trans h
  have hd0 : d₀ ≤ d := by exact_mod_cast g2.trans h
  have hr := packet_logE (by positivity) (by norm_num) (by positivity) (by norm_num) (g3.trans h)
  have hc' := packet_logE (by positivity) (by norm_num) (by positivity) (by norm_num) (g4.trans h)
  have hk := packet_logE hA (by norm_num) (by norm_num) (by norm_num) (g5.trans h)
  obtain ⟨hp,hp',hl,hu⟩ := priority_bounds hd
  rw [← sqrt_eq_rpow] at hr hk
  rw [rpow_one] at hc'
  have hb := packetB_nonneg hA d
  have hrad := Nat.ceil_lt_add_one (show 0 ≤ 2 * packetB A d + 8 by positivity)
  unfold packetB at hrad
  refine ⟨hd0,⟨hp, hp'⟩, ?_, ?_, ?_⟩
  · unfold radius packetB
    linarith only [hr, hrad, mul_le_mul_of_nonneg_left hl hβ.le]
  · unfold radius packetB
    linarith only [hc', hrad]
  · apply hk.trans_le
    rw [le_div_iff₀ (by positivity)]
    nlinarith only [mul_le_mul_of_nonneg_left hu (sqrt_nonneg (d:ℝ)),
      Real.sq_sqrt (Nat.cast_nonneg d)]

theorem prefT_ge {C A : ℝ} (hC : 1 ≤ C) (hA : 0 < A) : 1 ≤ prefT C A := by
  have hM : 0 < M C := by linarith only [M_ge hC]
  have hα := alpha_pos hC
  have := TL_ge (a := 10*M C*(A+4)) (b := 10*M C*12) (c := 1/(128*(2:ℝ)^(alpha C)))
    (α := alpha C/2) (by positivity) (by positivity) (by positivity) (by positivity)
  unfold prefT; linarith

theorem residueE {A C α : ℝ} (hA : 0 < A) (hC : 0 < C) (hα : 0 < α) {d : ℕ} (hd : 1 ≤ d)
    (hT : TL (C*(A+4)) (C*12) (1/(128*(2:ℝ)^α)) (α/2) ≤ d) : ∀ t : ℕ, d ≤ 2*t →
    C * (packetB A d + 1) * (t:ℝ) ^ (-α) < (d:ℝ) ^ (-(α/2)) / 128 := by
  have hr := packet_logE (by positivity) (by positivity) (by positivity) (by positivity) hT
  intro t ht
  have hd' : 0 < (d:ℝ) := by exact_mod_cast (show 0 < d by omega)
  have ht' : 0 < (t:ℝ) := by exact_mod_cast (show 0 < t by omega)
  have hpow := Real.rpow_le_rpow hd'.le (show (d:ℝ) ≤ 2*t by exact_mod_cast ht) hα.le
  rw [Real.mul_rpow (by norm_num) ht'.le] at hpow
  have h1 : C * (packetB A d + 1) * (128 * (2:ℝ)^α) < (d:ℝ) ^ (α/2) := by
    rw [div_mul_eq_mul_div, one_mul, lt_div_iff₀ (by positivity)] at hr
    unfold packetB
    linarith only [hr]
  rw [Real.rpow_neg ht'.le, Real.rpow_neg hd'.le, ← div_eq_mul_inv]
  have h2 := mul_lt_mul_of_pos_right h1 (by positivity : 0 < (d:ℝ) ^ (α/2))
  rw [← Real.rpow_add hd', add_halves] at h2
  have h3 := h2.trans_le hpow
  apply (div_lt_iff₀ (by positivity)).mpr
  field_simp
  exact lt_of_mul_lt_mul_left (a := (2:ℝ)^α) (by linarith only [h3]) (by positivity)

theorem prefixE {C A : ℝ} (hC : 1 ≤ C) (hA : 0 < A) {d : ℕ} (h : prefT C A ≤ d) :
    ∀ h : ℕ, d ≤ h → ∀ τ : ℝ, (d:ℝ)^(-(alpha C/2)) ≤ τ → PrefixOK C (packetB A d) τ h := by
  have hM : 0 < M C := by linarith only [M_ge hC]
  have hd₀ : 1 ≤ d := by exact_mod_cast (prefT_ge hC hA).trans h
  have hd := residueE hA (show 0 < 10*M C by positivity) (alpha_pos hC) hd₀
    (by unfold prefT at h; linarith)
  intro h hh τ hτ
  have hh' : h ≠ 0 := by omega
  have hs : d ≤ 2 * 2 ^ Nat.log 2 h := by
    have ht := Nat.lt_pow_succ_log_self (by decide : 1 < 2) h
    rw [pow_succ'] at ht
    exact hh.trans ht.le
  refine ⟨Nat.log 2 h, Nat.pow_log_le_self _ hh', ?_⟩
  rw [eps_power hC]
  have he := hd _ hs
  push_cast at he
  exact he.le.trans (div_le_div_of_nonneg_right hτ (by norm_num))

/-- Constante de rango explícita (`U+V` de `packet_rank_bound`). -/
def KX (C A D : ℝ) : ℝ := (10 * M C / log 2 * ((A + 4) * log (2 * (D+1) + 1) + 12) + 3) +
  10 * M C / log 2 * ((A + 4) * (2 / alpha C))

theorem KX_pos {C A D : ℝ} (hC : 1 ≤ C) (hA : 0 < A) (hD : 1 ≤ D) : 0 < KX C A D := by
  have hα := alpha_pos hC
  have hM : 0 < M C := by linarith only [M_ge hC]
  have h2 := log_pos (show (1:ℝ) < 2 by norm_num)
  have hlog := log_nonneg (show 1 ≤ 2 * (D+1) + 1 by linarith)
  unfold KX; positivity

theorem rankE {C A D : ℝ} (hC : 1 ≤ C) (hA : 0 < A) (hD : 1 ≤ D) : ∀ τ : ℝ, 0 < τ → τ ≤ 1 →
    rankRate C (packetB A (lengthScale D τ (alpha C))) ≤ KX C A D * (1 + log (1 / τ)) := by
  let P := 10 * M C / log 2
  let U := P * ((A + 4) * log (2 * (D+1) + 1) + 12) + 3
  let V := P * ((A + 4) * (2 / alpha C))
  have hα := alpha_pos hC
  have hM : 0 < M C := by linarith only [M_ge hC]
  have hP : 0 < P := div_pos (by positivity) (log_pos (by norm_num))
  have hlog := log_nonneg (show 1 ≤ 2 * (D+1) + 1 by linarith)
  have hU : 0 < U := by unfold U; positivity
  have hV : 0 < V := by unfold V; positivity
  intro τ hτ hτ'
  change _ ≤ (U+V) * _
  have ht := log_nonneg ((one_le_div hτ).mpr hτ')
  have hb := lengthScale_log hD hτ hτ' hα
  have hh := mul_le_mul_of_nonneg_left hb (show 0 ≤ P * (A+4) by positivity)
  have he (B : ℝ) : rankRate C B = P * (B+1) + 3 := by unfold rankRate P; ring
  rw [he]
  have hlin : P * (packetB A (lengthScale D τ (alpha C)) + 1) + 3 ≤
      U + V * log (1 / τ) := by
    unfold packetB U V
    linarith only [hh]
  exact hlin.trans (by linarith only [hV, mul_nonneg hU.le ht])

theorem paramsE {C A D : ℝ} (hC : 1 ≤ C) (hA : 0 < A) (hD : 1 ≤ D) (hD' : prefT C A ≤ D) :
    ∀ τ : ℝ, 0 < τ → τ ≤ 1 →
      let d := lengthScale D τ (alpha C)
      D ≤ (d : ℝ) ∧ (d : ℝ) ≤ (D+1) * τ ^ (-2 / alpha C) ∧
      rankRate C (packetB A d) ≤ KX C A D * (1 + log (1 / τ)) ∧
      ∀ h : ℕ, d ≤ h → PrefixOK C (packetB A d) τ h := by
  intro τ hτ hτ'
  obtain ⟨hl,hu,hp⟩ := lengthScale_bounds hD hτ hτ' (alpha_pos hC)
  exact ⟨hl,hu,rankE hC hA hD τ hτ hτ',fun h hh => prefixE hC hA (hD'.trans hl) h hh τ hp⟩

/-- Escala fija del primo `q`. -/
def dqR (A ρ σ : ℝ) (d₀ q : ℕ) : ℝ :=
  scaleT A (ρ/10) d₀ + prefT (entropyConstant q) A + (1/σ) ^ (2 / alpha (entropyConstant q))
def dq (A ρ σ : ℝ) (d₀ q : ℕ) : ℕ := ⌈max (scaleT A (ρ/10) d₀) (dqR A ρ σ d₀ q)⌉₊
/-- Primera escala y módulo máximo. -/
def d1 (A ρ : ℝ) (d₀ : ℕ) : ℕ := ⌈scaleT A (ρ/10) d₀⌉₊
def QX (A ρ : ℝ) (d₀ : ℕ) : ℕ := 2 * radius A (d1 A ρ d₀) + 1
def dX (A ρ σ : ℝ) (d₀ : ℕ) : FixedKind (QX A ρ d₀) → ℕ :=
  fun i => i.elim (d1 A ρ d₀) (fun q => dq A ρ σ d₀ q.val.val)
/-- Umbral de `reserve_large`. -/
def resT (Q : ℕ) (β θ : ℝ) : ℝ :=
  1 + (2 * need Q (reserve β) : ℕ) + 2*(reserve β:ℝ)*(6*Q+6)/β + 100/θ
/-- Escala binaria. -/
def DX (A ρ σ : ℝ) (d₀ : ℕ) : ℝ := scaleT A (ρ/10) d₀ + resT (QX A ρ d₀) (ρ/10) (ρ/100) +
  prefT (entropyConstant 2) A + d1 A ρ d₀ + ∑ q ∈ Finset.range (QX A ρ d₀ + 1), (dq A ρ σ d₀ q : ℝ)
/-- Constante de `SplitLemma`. -/
def Kfin (A ρ σ : ℝ) (d₀ : ℕ) : ℝ := KX (entropyConstant 2) A (DX A ρ σ d₀)

theorem small_of_ge {α σ : ℝ} (hα : 0 < α) (hσ : 0 < σ) {d : ℕ} (h : (1/σ)^(2/α) ≤ d) :
    (d:ℝ)^(-(α/2)) ≤ σ := by
  have hp : 0 < (1/σ)^(2/α) := by positivity
  have hd : (0:ℝ) < d := hp.trans_le h
  have := rpow_le_rpow hp.le h (show 0 ≤ α/2 by positivity)
  rw [← rpow_mul (by positivity), show 2/α*(α/2) = 1 by field_simp, rpow_one] at this
  rw [rpow_neg hd.le]
  exact inv_le_of_inv_le₀ hσ (by rwa [one_div] at this)

theorem reserveE {β θ : ℝ} (Q : ℕ) (hβ : 0 < β) (hθ : 0 < θ) {d : ℕ} (h : resT Q β θ ≤ d) :
    1 ≤ d ∧ 2 * need Q (reserve β) ≤ d ∧ 2*(reserve β:ℝ)*(6*Q+6)/β ≤ d ∧
      ∀ H : ℕ, d^3 ≤ H → 100 ≤ θ*H := by
  have p1 : (0:ℝ) ≤ (2 * need Q (reserve β) : ℕ) := Nat.cast_nonneg _
  have p2 : 0 ≤ 2*(reserve β:ℝ)*(6*Q+6)/β := by positivity
  have p3 : 0 ≤ 100/θ := by positivity
  unfold resT at h
  refine ⟨by exact_mod_cast (show (1:ℝ) ≤ d by linarith),
    by exact_mod_cast (show ((2 * need Q (reserve β) : ℕ):ℝ) ≤ d by linarith), by linarith, ?_⟩
  intro H hH
  have hdH : d ≤ H := (Nat.le_self_pow (by decide : 3 ≠ 0) d).trans hH
  rw [mul_comm]
  exact (div_le_iff₀ hθ).mp ((show 100/θ ≤ d by linarith).trans (by exact_mod_cast hdH))

theorem resT_ge {β θ : ℝ} (Q : ℕ) (hβ : 0 < β) (hθ : 0 < θ) : 1 ≤ resT Q β θ := by
  have p1 : (0:ℝ) ≤ (2 * need Q (reserve β) : ℕ) := Nat.cast_nonneg _
  have p2 : 0 ≤ 2*(reserve β:ℝ)*(6*Q+6)/β := by positivity
  have p3 : 0 ≤ 100/θ := by positivity
  unfold resT; linarith

theorem dq_ge {A ρ σ : ℝ} {d₀ : ℕ} (hA : 0 < A) (hρ : 0 < ρ) (hσ : 0 < σ) (q : ℕ) :
    scaleT A (ρ/10) d₀ ≤ dq A ρ σ d₀ q ∧
    (2 ≤ q → prefT (entropyConstant q) A ≤ dq A ρ σ d₀ q) ∧
    (2 ≤ q → (1/σ)^(2/alpha (entropyConstant q)) ≤ dq A ρ σ d₀ q) := by
  have h1 := (scaleT_ge hA (show 0 < ρ/10 by positivity) d₀).1
  have hp : 0 ≤ (1/σ)^(2/alpha (entropyConstant q)) := by positivity
  have hm : max (scaleT A (ρ/10) d₀) (dqR A ρ σ d₀ q) ≤ dq A ρ σ d₀ q := Nat.le_ceil _
  refine ⟨(le_max_left _ _).trans hm, fun hq => ?_, fun hq => ?_⟩ <;>
  · have h2 := prefT_ge (entropyConstant_ge hq) hA
    refine le_trans ?_ ((le_max_right _ _).trans hm)
    unfold dqR; linarith

theorem DX_ge {A ρ σ : ℝ} {d₀ : ℕ} (hA : 0 < A) (hρ : 0 < ρ) (_hσ : 0 < σ) :
    scaleT A (ρ/10) d₀ ≤ DX A ρ σ d₀ ∧ resT (QX A ρ d₀) (ρ/10) (ρ/100) ≤ DX A ρ σ d₀ ∧
    prefT (entropyConstant 2) A ≤ DX A ρ σ d₀ ∧ ∀ i, (dX A ρ σ d₀ i : ℝ) ≤ DX A ρ σ d₀ := by
  have h1 := (scaleT_ge hA (show 0 < ρ/10 by positivity) d₀).1
  have h2 := resT_ge (QX A ρ d₀) (show 0 < ρ/10 by positivity) (show 0 < ρ/100 by positivity)
  have h3 := prefT_ge (entropyConstant_ge le_rfl) hA
  have h4 : (0:ℝ) ≤ d1 A ρ d₀ := Nat.cast_nonneg _
  have h5 : 0 ≤ ∑ q ∈ Finset.range (QX A ρ d₀ + 1), (dq A ρ σ d₀ q : ℝ) :=
    Finset.sum_nonneg fun _ _ => Nat.cast_nonneg _
  refine ⟨by unfold DX; linarith, by unfold DX; linarith, by unfold DX; linarith, ?_⟩
  rintro (_|q)
  · change (d1 A ρ d₀ : ℝ) ≤ _
    unfold DX; linarith
  · change (dq A ρ σ d₀ q.val.val : ℝ) ≤ _
    have := Finset.single_le_sum (f := fun q => (dq A ρ σ d₀ q : ℝ))
      (fun _ _ => Nat.cast_nonneg _) (Finset.mem_range.mpr q.val.isLt)
    unfold DX
    linarith

theorem DX_one {A ρ σ : ℝ} {d₀ : ℕ} (hA : 0 < A) (hρ : 0 < ρ) (hσ : 0 < σ) : 1 ≤ DX A ρ σ d₀ :=
  (prefT_ge (entropyConstant_ge le_rfl) hA).trans (DX_ge hA hρ hσ).2.2.1

theorem Kfin_pos {A ρ σ : ℝ} {d₀ : ℕ} (hA : 0 < A) (hρ : 0 < ρ) (hσ : 0 < σ) :
    0 < Kfin A ρ σ d₀ := KX_pos (entropyConstant_ge le_rfl) hA (DX_one hA hρ hσ)
end
end Bounty.Regular82.Residue

namespace Bounty.Regular82.Rich
open Real Filter
/-- El `K` de `weights`, explícito. -/
noncomputable def KC (C : ℝ) : ℕ := ⌈1 + 128 * log (1 + 128*C) * C⌉₊
noncomputable def sigC (C : ℝ) : ℝ := 1 / (8 * (KC C : ℝ))
noncomputable def rhoC (C : ℝ) : ℝ := (1 - exp (-(sigC C / (64*(C+2))))) / 4

theorem weightsE {C : ℝ} (hC : 0 < C) :
    ∃ a d : ℝ, 0 ≤ a ∧ 0 ≤ d ∧ exp (-a) + exp (-d) ≤ 1 ∧
      128 * d * C ≤ 1 ∧ 1 ≤ (KC C : ℝ) ∧ 128 * a * C ≤ KC C := by
  have hl : 0 ≤ log (1 + 128*C) := log_nonneg (by linarith)
  have hk : 1 + 128 * log (1 + 128*C) * C ≤ KC C := Nat.le_ceil _
  have hp : 0 ≤ 128 * log (1 + 128*C) * C := by positivity
  refine ⟨log (1 + 128*C), 1/(128*C), hl, by positivity, ?_, le_of_eq (by field_simp),
    by linarith, by linarith⟩
  rw [exp_neg, exp_log (by positivity), exp_neg]
  have h := add_one_le_exp (1/(128*C))
  have h2 : (exp (1/(128*C)))⁻¹ ≤ (1/(128*C) + 1)⁻¹ := inv_anti₀ (by positivity) h
  have h3 : (1 + 128*C)⁻¹ + (1/(128*C) + 1)⁻¹ = 1 := by field_simp
  linarith

theorem scalesE (C : ℝ) (hC : 0 < C) : 0 < rhoC C ∧ rhoC C < 1/4 ∧ 0 < sigC C ∧ sigC C < 1/4 ∧
      ∀ᶠ N : ℕ in atTop, Nonempty (Scale C (rhoC C) (sigC C) N) := by
  obtain ⟨a, d, ha, hd, hw, hdC, hK, hK'⟩ := weightsE hC
  have hKp := lt_of_lt_of_le zero_lt_one hK
  have hs : 0 < sigC C := by unfold sigC; positivity
  have hs' : sigC C < 1 / 4 := by
    unfold sigC
    rw [div_lt_iff₀ (by positivity)]
    linarith only [hK]
  have hsK : sigC C * KC C = 1 / 8 := by
    unfold sigC
    field_simp
  have hp : 0 < sigC C / (64 * (C + 2)) := by positivity
  have he := exp_lt_one_iff.mpr (neg_neg_of_pos hp)
  have hr : 0 < rhoC C := by unfold rhoC; linarith only [he]
  have hr' : rhoC C < 1 / 4 := by unfold rhoC; linarith only [exp_pos (-(sigC C / (64 * (C + 2))))]
  have he' : exp (-(sigC C / (64 * (C + 2)))) ≤ 1 - 2 * rhoC C := by unfold rhoC; linarith only [he]
  refine ⟨hr, hr', hs, hs', ?_⟩
  have ht : Tendsto (fun n : ℕ => log n) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_gt_atTop (0 : ℕ), ht.eventually (eventually_ge_atTop 256),
    ht.eventually (eventually_ge_atTop (64 / rhoC C))] with N hn hl hl'
  exact at_order hC ha hd hw hdC hK hK' hs hs' hsK rfl hr he'
    (by exact_mod_cast hn) hl hl'

/-- `1/σ ≤ 16 + 1024·C·log(1+128C)`. -/
theorem sigC_inv_le {C : ℝ} (hC : 0 < C) : 1 / sigC C ≤ 16 + 1024 * C * log (1 + 128*C) := by
  have hl : 0 ≤ log (1 + 128*C) := log_nonneg (by linarith)
  have h := Nat.ceil_lt_add_one (show 0 ≤ 1 + 128 * log (1 + 128*C) * C by positivity)
  unfold sigC
  rw [one_div_one_div]
  change (KC C : ℝ) < _ at h
  linarith

/-- `1/ρ ≤ 4 + 256(C+2)/σ`. -/
theorem rhoC_inv_le {C : ℝ} (hC : 0 < C) : 1 / rhoC C ≤ 4 + 256 * (C+2) * (1 / sigC C) := by
  obtain ⟨hr,-,hs,-⟩ := scalesE C hC
  set b := sigC C / (64*(C+2)) with hb
  have hp : 0 < b := by positivity
  have h2 : (exp b)⁻¹ ≤ (b + 1)⁻¹ := inv_anti₀ (by positivity) (add_one_le_exp b)
  have h3 : 1 - (b+1)⁻¹ = b/(b+1) := by field_simp; ring
  have h4 : b/(b+1)/4 ≤ rhoC C := by
    unfold rhoC; rw [← hb, exp_neg]; linarith
  refine (one_div_le_one_div_of_le (by positivity) h4).trans (le_of_eq ?_)
  rw [hb]; field_simp; ring
end Bounty.Regular82.Rich
