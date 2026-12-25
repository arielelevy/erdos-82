
/-! Tamaño en `C`: `D` es polinomial y `1/ξ` es una sola exponencial. -/
namespace Bounty.Regular82.Size
open Real DirectScale Residue Ent
noncomputable section

/-- `f` está entre 0 y un polinomio en `s`. -/
def PB {ι : Type} (s f : ι → ℝ) : Prop :=
  ∃ (c : ℝ) (k : ℕ), 0 ≤ c ∧ ∀ i, 0 ≤ f i ∧ f i ≤ c * s i ^ k
/-- `f` está entre 0 y la exponencial de un polinomio en `s`. -/
def EB {ι : Type} (s f : ι → ℝ) : Prop :=
  ∃ (c : ℝ) (k : ℕ), 0 ≤ c ∧ ∀ i, 0 ≤ f i ∧ f i ≤ exp (c * s i ^ k)

variable {ι : Type} {s f g : ι → ℝ}

theorem PB.mono (hg : PB s g) (h0 : ∀ i, 0 ≤ f i) (h : ∀ i, f i ≤ g i) : PB s f := by
  obtain ⟨c,k,hc,H⟩ := hg
  exact ⟨c,k,hc,fun i => ⟨h0 i,(h i).trans (H i).2⟩⟩
theorem EB.mono (hg : EB s g) (h0 : ∀ i, 0 ≤ f i) (h : ∀ i, f i ≤ g i) : EB s f := by
  obtain ⟨c,k,hc,H⟩ := hg
  exact ⟨c,k,hc,fun i => ⟨h0 i,(h i).trans (H i).2⟩⟩
theorem PB.const {c : ℝ} (hc : 0 ≤ c) : PB s (fun _ => c) := ⟨c,0,hc,fun i => ⟨hc,by simp⟩⟩
theorem PB.self (hs : ∀ i, 1 ≤ s i) : PB s s :=
  ⟨1,1,zero_le_one,fun i => ⟨zero_le_one.trans (hs i),by simp⟩⟩

theorem pow_up (hs : ∀ i, 1 ≤ s i) {c d : ℝ} (hc : 0 ≤ c) (hd : 0 ≤ d) (k l : ℕ) (i : ι) :
    c * s i ^ k + d * s i ^ l ≤ (c+d) * s i ^ (k+l) := by
  have h1 := pow_le_pow_right₀ (hs i) (Nat.le_add_right k l)
  have h2 := pow_le_pow_right₀ (hs i) (Nat.le_add_left l k)
  nlinarith [mul_le_mul_of_nonneg_left h1 hc, mul_le_mul_of_nonneg_left h2 hd]

theorem PB.add (hs : ∀ i, 1 ≤ s i) (hf : PB s f) (hg : PB s g) : PB s (fun i => f i + g i) := by
  obtain ⟨c,k,hc,F⟩ := hf
  obtain ⟨d,l,hd,G⟩ := hg
  exact ⟨c+d,k+l,by positivity,fun i => ⟨add_nonneg (F i).1 (G i).1,
    (add_le_add (F i).2 (G i).2).trans (pow_up hs hc hd k l i)⟩⟩
theorem PB.mul (hf : PB s f) (hg : PB s g) : PB s (fun i => f i * g i) := by
  obtain ⟨c,k,hc,F⟩ := hf
  obtain ⟨d,l,hd,G⟩ := hg
  refine ⟨c*d,k+l,by positivity,fun i => ⟨mul_nonneg (F i).1 (G i).1,?_⟩⟩
  refine (mul_le_mul (F i).2 (G i).2 (G i).1 ((F i).1.trans (F i).2)).trans (le_of_eq ?_)
  rw [pow_add]; ring
theorem PB.eb (hf : PB s f) : EB s f := by
  obtain ⟨c,k,hc,F⟩ := hf
  exact ⟨c,k,hc,fun i => ⟨(F i).1,(F i).2.trans (by linarith [add_one_le_exp (c * s i ^ k)])⟩⟩
theorem EB.mul (hs : ∀ i, 1 ≤ s i) (hf : EB s f) (hg : EB s g) : EB s (fun i => f i * g i) := by
  obtain ⟨c,k,hc,F⟩ := hf
  obtain ⟨d,l,hd,G⟩ := hg
  refine ⟨c+d,k+l,by positivity,fun i => ⟨mul_nonneg (F i).1 (G i).1,?_⟩⟩
  refine (mul_le_mul (F i).2 (G i).2 (G i).1 (exp_pos _).le).trans ?_
  rw [← exp_add]
  exact exp_le_exp.mpr (pow_up hs hc hd k l i)
theorem EB.add (hs : ∀ i, 1 ≤ s i) (hf : EB s f) (hg : EB s g) : EB s (fun i => f i + g i) := by
  have h : EB s (fun i => (1 + f i) * (1 + g i)) := by
    have one (u : ι → ℝ) (hu : EB s u) : EB s (fun i => 1 + u i) := by
      obtain ⟨c,k,hc,F⟩ := hu
      refine ⟨c+1,k,by positivity,fun i => ⟨by linarith [(F i).1],?_⟩⟩
      have hp : 1 ≤ s i ^ k := one_le_pow₀ (hs i)
      have h1 : 1 ≤ exp (c * s i ^ k) := one_le_exp (by positivity)
      have h2 := add_one_le_exp (s i ^ k)
      rw [add_mul, one_mul, exp_add]
      nlinarith [(F i).2]
    exact (one f hf).mul hs (one g hg)
  obtain ⟨_,_,_,F⟩ := hf
  obtain ⟨_,_,_,G⟩ := hg
  refine h.mono (fun i => add_nonneg (F i).1 (G i).1) fun i => ?_
  nlinarith [mul_nonneg (F i).1 (G i).1]
theorem EB.log (hf : EB s f) (h : ∀ i, 1 ≤ f i) : PB s (fun i => Real.log (f i)) := by
  obtain ⟨c,k,hc,F⟩ := hf
  refine ⟨c,k,hc,fun i => ⟨log_nonneg (h i),?_⟩⟩
  exact (log_le_log (by linarith [h i]) (F i).2).trans_eq (log_exp _)
theorem EB.rpow (hf : EB s f) (h : ∀ i, 1 ≤ f i) (hg : PB s g) :
    EB s (fun i => f i ^ g i) := by
  obtain ⟨c,k,hc,H⟩ := (hf.log h).mul hg
  refine ⟨c,k,hc,fun i => ⟨rpow_nonneg (by linarith [h i]) _,?_⟩⟩
  change f i ^ g i ≤ _
  rw [rpow_def_of_pos (by linarith [h i])]
  exact exp_le_exp.mpr (H i).2
theorem PB.comp {κ : Type} (hf : PB s f) (φ : κ → ι) : PB (s ∘ φ) (f ∘ φ) := by
  obtain ⟨c,k,hc,H⟩ := hf
  exact ⟨c,k,hc,fun i => H _⟩
theorem PB.ceil (hs : ∀ i, 1 ≤ s i) (hf : PB s f) : PB s (fun i => (⌈f i⌉₊ : ℝ)) := by
  have hf' := hf
  obtain ⟨_,_,_,F⟩ := hf'
  exact (hf.add hs (PB.const zero_le_one)).mono (fun _ => Nat.cast_nonneg _)
    fun i => (Nat.ceil_lt_add_one (F i).1).le
theorem EB.ceil (hs : ∀ i, 1 ≤ s i) (hf : EB s f) : EB s (fun i => (⌈f i⌉₊ : ℝ)) := by
  have hf' := hf
  obtain ⟨_,_,_,F⟩ := hf'
  exact (hf.add hs (PB.const zero_le_one).eb).mono (fun _ => Nat.cast_nonneg _)
    fun i => (Nat.ceil_lt_add_one (F i).1).le

theorem tl_eb (hs : ∀ i, 1 ≤ s i) {a b c α : ι → ℝ} (ha : PB s a) (hb : PB s b)
    (hc : PB s (fun i => 1 / c i)) (hα : PB s (fun i => 1 / α i))
    (pa : ∀ i, 0 < a i) (pb : ∀ i, 0 ≤ b i) (pc : ∀ i, 0 < c i) (pα : ∀ i, 0 < α i) :
    EB s (fun i => TL (a i) (b i) (c i) (α i)) := by
  have h3 := log_pos (show (1:ℝ) < 3 by norm_num)
  have hY : PB s (fun i => YL (a i) (b i) (c i) (α i)) := by
    have h := ((PB.const (s := s) zero_le_one).add hs
      (((PB.const (by norm_num : (0:ℝ) ≤ 4)).mul ha).mul (hc.mul hα))).add hs
      (((PB.const (by norm_num : (0:ℝ) ≤ 2)).mul ((ha.mul (PB.const h3.le)).add hs hb)).mul hc)
    refine h.mono (fun i => zero_le_one.trans (YL_ge (pa i) (pb i) (pc i) (pα i))) fun i => le_of_eq ?_
    have := (pc i).ne'
    have := (pα i).ne'
    unfold YL
    field_simp
  have h := hY.eb.rpow (fun i => YL_ge (pa i) (pb i) (pc i) (pα i))
    ((PB.const (by norm_num : (0:ℝ) ≤ 2)).mul hα)
  refine h.mono (fun i => zero_le_one.trans (TL_ge (pa i) (pb i) (pc i) (pα i))) fun i => le_of_eq ?_
  unfold TL
  rw [mul_one_div]

theorem alpha_bounds {C : ℝ} (hC : 0 ≤ C) :
    0 < alpha C ∧ 1 / alpha C ≤ 10000 * (C+1) ∧ alpha C ≤ 1 := by
  have h2 := log_pos (show (1:ℝ) < 2 by norm_num)
  have h2' : log 2 ≤ 1 := by linarith [log_two_lt_d9]
  have e : eps C = 1 / (10000 * (C+1)) := by unfold eps M; congr 1; ring
  have hp : 0 < eps C := by rw [e]; positivity
  have hu : eps C ≤ 1/2 := by
    rw [e]; exact one_div_le_one_div_of_le (by norm_num) (by linarith)
  have hl := log_le_sub_one_of_pos (show 0 < 1 - eps C by linarith)
  have hge : eps C ≤ alpha C := by
    unfold alpha
    rw [le_div_iff₀ h2]
    nlinarith
  refine ⟨hp.trans_le hge, ?_, ?_⟩
  · refine (one_div_le_one_div_of_le hp hge).trans (le_of_eq ?_)
    rw [e, one_div_one_div]
  · unfold alpha
    rw [div_le_one h2]
    have := log_le_log (show (0:ℝ) < 1/2 by norm_num) (show 1/2 ≤ 1 - eps C by linarith)
    rw [one_div, log_inv] at this
    linarith

theorem scale_eb (hs : ∀ i, 1 ≤ s i) {A ρ : ι → ℝ} (hA : PB s A) (pA : ∀ i, 0 < A i)
    (hρ : PB s (fun i => 1 / ρ i)) (pρ : ∀ i, 0 < ρ i) (d₀ : ℕ) :
    EB s (fun i => scaleT (A i) (ρ i/10) d₀) := by
  have h2 : PB s (fun i => 2*(A i+4)) :=
    (PB.const (by norm_num)).mul (hA.add hs (PB.const (by norm_num)))
  have c1 : PB s (fun i => 1/(ρ i/10/200)) :=
    ((PB.const (by norm_num : (0:ℝ) ≤ 2000)).mul hρ).mono (fun i => by have := pρ i; positivity)
      fun i => le_of_eq (by have := (pρ i).ne'; field_simp; norm_num)
  have c2 : PB s (fun i => 1/(ρ i/10/100*(ρ i/10)/100)) :=
    ((PB.const (by norm_num : (0:ℝ) ≤ 1000000)).mul (hρ.mul hρ)).mono (fun i => by have := pρ i; positivity)
      fun i => le_of_eq (by have := (pρ i).ne'; field_simp; norm_num)
  have t1 := tl_eb hs h2 (PB.const (by norm_num : (0:ℝ) ≤ 31)) c1
    (PB.const (by norm_num : (0:ℝ) ≤ 1/(1/2))) (fun i => by have := pA i; positivity)
    (fun _ => by norm_num) (fun i => by have := pρ i; positivity) (fun _ => by norm_num)
  have t2 := tl_eb hs h2 (PB.const (by norm_num : (0:ℝ) ≤ 31)) c2
    (PB.const (by norm_num : (0:ℝ) ≤ 1/1)) (fun i => by have := pA i; positivity)
    (fun _ => by norm_num) (fun i => by have := pρ i; positivity) (fun _ => by norm_num)
  have t3 := tl_eb hs hA (PB.const (by norm_num : (0:ℝ) ≤ 2))
    (PB.const (by norm_num : (0:ℝ) ≤ 1/(1/64)))
    (PB.const (by norm_num : (0:ℝ) ≤ 1/(1/2))) pA
    (fun _ => by norm_num) (fun _ => by norm_num) (fun _ => by norm_num)
  exact ((((PB.const (by positivity : (0:ℝ) ≤ 2 + d₀)).eb.add hs t1).add hs t2).add hs t3)

theorem pref_eb (hs : ∀ i, 1 ≤ s i) {A E : ι → ℝ} (hA : PB s A) (pA : ∀ i, 0 < A i)
    (hE : PB s E) (pE : ∀ i, 0 ≤ E i) : EB s (fun i => prefT (E i) (A i)) := by
  have hM : PB s (fun i => 10 * M (E i)) :=
    ((PB.const (by norm_num : (0:ℝ) ≤ 1000)).mul (hE.add hs (PB.const zero_le_one))).mono
      (fun i => by have := pE i; unfold M; positivity) fun i => le_of_eq (by unfold M; ring)
  have pM : ∀ i, 0 < 10 * M (E i) := fun i => by have := pE i; unfold M; positivity
  have hα : PB s (fun i => 1/(alpha (E i)/2)) :=
    ((PB.const (by norm_num : (0:ℝ) ≤ 20000)).mul (hE.add hs (PB.const zero_le_one))).mono
      (fun i => by have := (alpha_bounds (pE i)).1; positivity) fun i => by
        rw [one_div_div, div_eq_mul_one_div]
        linarith [(alpha_bounds (pE i)).2.1]
  have hc : PB s (fun i => 1/(1/(128*(2:ℝ)^(alpha (E i))))) :=
    (PB.const (by norm_num : (0:ℝ) ≤ 256)).mono (fun i => by positivity) fun i => by
      rw [one_div_one_div]
      have := rpow_le_rpow_of_exponent_le (show (1:ℝ) ≤ 2 by norm_num) (alpha_bounds (pE i)).2.2
      rw [rpow_one] at this
      linarith
  exact (PB.const zero_le_one).eb.add hs (tl_eb hs (hM.mul (hA.add hs (PB.const (by norm_num))))
    (hM.mul (PB.const (by norm_num))) hc hα
    (fun i => mul_pos (pM i) (by linarith [pA i])) (fun i => by have := pM i; positivity)
    (fun i => by positivity) (fun i => half_pos (alpha_bounds (pE i)).1))

theorem q_pb (hs : ∀ i, 1 ≤ s i) {A ρ : ι → ℝ} (hA : PB s A) (pA : ∀ i, 0 < A i)
    (hρ : PB s (fun i => 1 / ρ i)) (pρ : ∀ i, 0 < ρ i) (d₀ : ℕ) :
    EB s (fun i => (d1 (A i) (ρ i) d₀ : ℝ)) ∧ PB s (fun i => (QX (A i) (ρ i) d₀ : ℝ)) := by
  have hd : EB s (fun i => (d1 (A i) (ρ i) d₀ : ℝ)) := (scale_eb hs hA pA hρ pρ d₀).ceil hs
  refine ⟨hd, ?_⟩
  have hl := (((PB.const (by norm_num : (0:ℝ) ≤ 2)).eb.mul hs hd).add hs
    (PB.const zero_le_one).eb).log (fun i => by
      have : (0:ℝ) ≤ d1 (A i) (ρ i) d₀ := Nat.cast_nonneg _
      linarith)
  have hB : PB s (fun i => packetB (A i) (d1 (A i) (ρ i) d₀)) :=
    ((hA.add hs (PB.const (by norm_num))).mul hl).add hs (PB.const (by norm_num))
  have hr : PB s (fun i => (radius (A i) (d1 (A i) (ρ i) d₀) : ℝ)) :=
    (((PB.const (by norm_num : (0:ℝ) ≤ 2)).mul hB).add hs (PB.const (by norm_num))).ceil hs
  refine (((PB.const (by norm_num : (0:ℝ) ≤ 2)).mul hr).add hs (PB.const zero_le_one)).mono
    (fun _ => Nat.cast_nonneg _) fun i => le_of_eq (by unfold QX; push_cast; ring)

theorem DX_eb (hs : ∀ i, 1 ≤ s i) {A ρ σ : ι → ℝ} (hA : PB s A) (pA : ∀ i, 0 < A i)
    (hρ : PB s (fun i => 1 / ρ i)) (pρ : ∀ i, 0 < ρ i)
    (hσ : PB s (fun i => 1 / σ i)) (pσ : ∀ i, 0 < σ i) (uσ : ∀ i, σ i ≤ 1) (d₀ : ℕ) :
    EB s (fun i => DX (A i) (ρ i) (σ i) d₀) := by
  obtain ⟨hd,hQ⟩ := q_pb hs hA pA hρ pρ d₀
  have hS := scale_eb hs hA pA hρ pρ d₀
  -- `dq`, uniforme en `q ≤ Q`
  let κ := {p : ι × ℕ // p.2 ≤ QX (A p.1) (ρ p.1) d₀}
  let φ : κ → ι := fun p => p.val.1
  have hs' : ∀ p : κ, 1 ≤ (s ∘ φ) p := fun p => hs _
  have hq : PB (s ∘ φ) (fun p : κ => (p.val.2 : ℝ)) :=
    (hQ.comp φ).mono (fun _ => Nat.cast_nonneg _) fun p => Nat.cast_le.mpr p.property
  have hE : PB (s ∘ φ) (fun p : κ => entropyConstant p.val.2) :=
    ((PB.const (by norm_num : (0:ℝ) ≤ 64)).mul (hq.mul (hq.mul hq))).mono
      (fun p => by unfold entropyConstant; positivity)
      fun p => le_of_eq (by unfold entropyConstant; ring)
  have pE : ∀ p : κ, 0 ≤ entropyConstant p.val.2 := fun p => by unfold entropyConstant; positivity
  have hS' := scale_eb hs' (hA.comp φ) (fun p => pA _) (hρ.comp φ) (fun p => pρ _) d₀
  have hP' := pref_eb hs' (hA.comp φ) (fun p => pA _) hE pE
  have hα : PB (s ∘ φ) (fun p : κ => 2 / alpha (entropyConstant p.val.2)) :=
    ((PB.const (by norm_num : (0:ℝ) ≤ 20000)).mul (hE.add hs' (PB.const zero_le_one))).mono
      (fun p => by have := (alpha_bounds (pE p)).1; positivity) fun p => by
        rw [div_eq_mul_one_div]
        linarith [(alpha_bounds (pE p)).2.1]
  have hR := (hσ.comp φ).eb.rpow (fun p => (one_le_div (pσ _)).mpr (uσ _)) hα
  have hdq : EB (s ∘ φ) (fun p : κ => (dq (A (φ p)) (ρ (φ p)) (σ (φ p)) d₀ p.val.2 : ℝ)) := by
    have hdR := (hS'.add hs' hP').add hs' hR
    have hsum := hS'.add hs' hdR
    obtain ⟨_,_,_,F⟩ := hS'
    obtain ⟨_,_,_,G⟩ := hdR
    refine EB.ceil hs' (hsum.mono (fun p => (F p).1.trans (le_max_left _ _)) fun p => ?_)
    exact max_le (le_add_of_nonneg_right (G p).1) (le_add_of_nonneg_left (F p).1)
  have hsum : EB s (fun i => ∑ q ∈ Finset.range (QX (A i) (ρ i) d₀ + 1),
      (dq (A i) (ρ i) (σ i) d₀ q : ℝ)) := by
    obtain ⟨c,k,hc,F⟩ := hdq
    have he : EB s (fun i => exp (c * s i ^ k)) := ⟨c,k,hc,fun i => ⟨(exp_pos _).le,le_rfl⟩⟩
    refine ((hQ.add hs (PB.const zero_le_one)).eb.mul hs he).mono
      (fun i => Finset.sum_nonneg fun _ _ => Nat.cast_nonneg _) fun i => ?_
    refine (Finset.sum_le_card_nsmul _ _ (exp (c * s i ^ k)) fun q hq => ?_).trans (le_of_eq ?_)
    · exact (F ⟨(i,q),Nat.lt_succ_iff.mp (Finset.mem_range.mp hq)⟩).2
    · rw [Finset.card_range, nsmul_eq_mul]; push_cast; ring
  have hres : PB s (fun i => (reserve (ρ i/10) : ℝ)) :=
    PB.ceil hs (((PB.const (by norm_num : (0:ℝ) ≤ 80)).mul hρ).mono
      (fun i => by have := pρ i; positivity)
      fun i => le_of_eq (by have := (pρ i).ne'; field_simp; norm_num))
  have one := PB.const (s := s) zero_le_one
  have two := PB.const (s := s) (by norm_num : (0:ℝ) ≤ 2)
  have hneed : PB s (fun i => ((2 * need (QX (A i) (ρ i) d₀) (reserve (ρ i/10)) : ℕ) : ℝ)) :=
    (two.mul (((two.mul (hQ.add hs one)).mul (hQ.add hs one)).add hs
      ((hres.add hs one).mul (((PB.const (by norm_num : (0:ℝ) ≤ 3)).mul hQ).add hs two)))).mono
      (fun _ => Nat.cast_nonneg _) fun i => le_of_eq (by unfold need; push_cast; ring)
  have h6 := PB.const (s := s) (by norm_num : (0:ℝ) ≤ 6)
  have hT : PB s (fun i => resT (QX (A i) (ρ i) d₀) (ρ i/10) (ρ i/100)) :=
    (((one.add hs hneed).add hs (((two.mul hres).mul ((h6.mul hQ).add hs h6)).mul
      ((PB.const (by norm_num : (0:ℝ) ≤ 10)).mul hρ))).add hs
      ((PB.const (by norm_num : (0:ℝ) ≤ 10000)).mul hρ)).mono
      (fun i => zero_le_one.trans (resT_ge _ (by have := pρ i; positivity) (by have := pρ i; positivity)))
      fun i => le_of_eq (by
        have := (pρ i).ne'
        unfold resT
        have e1 : ∀ x : ℝ, x/(ρ i/10) = x*(10*(1/ρ i)) := fun x => by field_simp
        have e2 : (100:ℝ)/(ρ i/100) = 10000*(1/ρ i) := by field_simp; norm_num
        rw [e1, e2])
  have hP2 := pref_eb (E := fun _ => entropyConstant 2) hs hA pA
    (PB.const (zero_le_one.trans (entropyConstant_ge le_rfl)))
    (fun _ => zero_le_one.trans (entropyConstant_ge le_rfl))
  exact (((hS.add hs hT.eb).add hs hP2).add hs hd).add hs hsum

theorem Kfin_pb (hs : ∀ i, 1 ≤ s i) {A ρ σ : ι → ℝ} (hA : PB s A) (pA : ∀ i, 0 < A i)
    (hρ : PB s (fun i => 1 / ρ i)) (pρ : ∀ i, 0 < ρ i)
    (hσ : PB s (fun i => 1 / σ i)) (pσ : ∀ i, 0 < σ i) (uσ : ∀ i, σ i ≤ 1) (d₀ : ℕ) :
    PB s (fun i => Kfin (A i) (ρ i) (σ i) d₀) := by
  have hD := DX_eb hs hA pA hρ pρ hσ pσ uσ d₀
  have one := PB.const (s := s) zero_le_one
  have two := PB.const (s := s) (by norm_num : (0:ℝ) ≤ 2)
  have hl := ((two.eb.mul hs (hD.add hs one.eb)).add hs one.eb).log (fun i => by
    have := DX_one (d₀ := d₀) (pA i) (pρ i) (pσ i)
    linarith)
  have hE := entropyConstant_ge (le_refl 2)
  have hM : 0 ≤ 10 * M (entropyConstant 2) / log 2 := by
    have h2 := log_pos (show (1:ℝ) < 2 by norm_num)
    unfold M; positivity
  have hα := (alpha_bounds (zero_le_one.trans hE)).1
  have h4 := hA.add hs (PB.const (by norm_num : (0:ℝ) ≤ 4))
  exact (((PB.const hM).mul ((h4.mul hl).add hs (PB.const (by norm_num)))).add hs
    (PB.const (by norm_num))).add hs ((PB.const hM).mul (h4.mul (PB.const (by positivity))))

/-- **Tamaño de los parámetros en `C`.** Con `ρ = rhoC C`, `σ = sigC C` y el `D` explícito de la
extracción simultánea (llamada con `2C`, como en `exclude`), `1/σ`, `1/ρ` y `D` son polinomiales en
`C` y `1/ξ` es una sola exponencial. `c` y `k` son absolutas. -/
theorem sizes : ∃ (c : ℝ) (k : ℕ), 0 ≤ c ∧ ∀ C : ℝ, 1 ≤ C →
    1 / Rich.sigC C ≤ c * C^k ∧ 1 / Rich.rhoC C ≤ c * C^k ∧
    Pool.Dflat (2*C) (Rich.rhoC C) (Rich.sigC C) ≤ c * C^k ∧
    (Pool.xi 512 (Rich.sigC C) (Pool.Dflat (2*C) (Rich.rhoC C) (Rich.sigC C)))⁻¹ ≤ exp (c * C^k) := by
  let ι := {C : ℝ // 1 ≤ C}
  let s : ι → ℝ := Subtype.val
  have hs : ∀ i : ι, 1 ≤ s i := fun i => i.property
  have p0 : ∀ i : ι, 0 < s i := fun i => zero_lt_one.trans_le (hs i)
  have hC : PB s s := PB.self hs
  have one := PB.const (s := s) zero_le_one
  have pr (i : ι) := Rich.scalesE (s i) (p0 i)
  have pσ : ∀ i : ι, 0 < Rich.sigC (s i) := fun i => (pr i).2.2.1
  have pρ : ∀ i : ι, 0 < Rich.rhoC (s i) := fun i => (pr i).1
  have hlog := ((one.add hs ((PB.const (by norm_num : (0:ℝ) ≤ 128)).mul hC)).eb).log
    (fun i => by linarith [p0 i])
  have hσ : PB s (fun i => 1 / Rich.sigC (s i)) :=
    ((PB.const (by norm_num : (0:ℝ) ≤ 16)).add hs
      (((PB.const (by norm_num : (0:ℝ) ≤ 1024)).mul hC).mul hlog)).mono
      (fun i => (one_div_pos.mpr (pσ i)).le) fun i => Rich.sigC_inv_le (p0 i)
  have hρ : PB s (fun i => 1 / Rich.rhoC (s i)) :=
    ((PB.const (by norm_num : (0:ℝ) ≤ 4)).add hs
      (((PB.const (by norm_num : (0:ℝ) ≤ 256)).mul (hC.add hs (PB.const (by norm_num)))).mul hσ)).mono
      (fun i => (one_div_pos.mpr (pρ i)).le) fun i => Rich.rhoC_inv_le (p0 i)
  have hσ4 : PB s (fun i => 1 / (Rich.sigC (s i)/4)) :=
    ((PB.const (by norm_num : (0:ℝ) ≤ 4)).mul hσ).mono
      (fun i => by have := pσ i; positivity) fun i => le_of_eq (by have := (pσ i).ne'; field_simp)
  have hA : PB s (fun i => 4*(2*s i+1)) := (PB.const (by norm_num)).mul
    (((PB.const (by norm_num)).mul hC).add hs one)
  have hK := Kfin_pb hs hA (fun i => by have := p0 i; positivity) hρ pρ hσ4
    (fun i => by have := pσ i; positivity) (fun i => by linarith [(pr i).2.2.2.1]) 2
  have hl2 : PB s (fun i => log (1/(Rich.sigC (s i)/2048))) :=
    (((PB.const (by norm_num : (0:ℝ) ≤ 2048)).mul hσ).eb.mono
      (fun i => by have := pσ i; positivity)
      (fun i => le_of_eq (by have := (pσ i).ne'; field_simp))).log
      (fun i => by
        have := pσ i
        rw [le_div_iff₀ (by positivity)]; linarith [(pr i).2.2.2.1])
  have hD : PB s (fun i => Pool.Dflat (2*s i) (Rich.rhoC (s i)) (Rich.sigC (s i))) :=
    hK.mul (one.add hs hl2)
  have pD : ∀ i : ι, 0 < Pool.Dflat (2*s i) (Rich.rhoC (s i)) (Rich.sigC (s i)) := fun i =>
    Pool.Dflat_pos (by have := p0 i; positivity) (pρ i) (pσ i) (pr i).2.2.2.1
  have h2 := log_pos (show (1:ℝ) < 2 by norm_num)
  have h8 := log_pos (show (1:ℝ) < 8 by norm_num)
  have hE : PB s (fun i => 2 * log 2 * (100 * 512 * log 8 * (1 + 16384 * log 2 *
      (Pool.Dflat (2*s i) (Rich.rhoC (s i)) (Rich.sigC (s i)) * (1 / Rich.sigC (s i)))) + 1)) :=
    (PB.const (by positivity)).mul (((PB.const (by positivity)).mul
      (one.add hs ((PB.const (by positivity)).mul (hD.mul hσ)))).add hs one)
  have hX : EB s (fun i => (Pool.xi 512 (Rich.sigC (s i))
      (Pool.Dflat (2*s i) (Rich.rhoC (s i)) (Rich.sigC (s i))))⁻¹) := by
    have he : EB s (fun i => exp (2 * log 2 * (100 * 512 * log 8 * (1 + 16384 * log 2 *
      (Pool.Dflat (2*s i) (Rich.rhoC (s i)) (Rich.sigC (s i)) * (1 / Rich.sigC (s i)))) + 1))) := by
      obtain ⟨c,k,hc,F⟩ := hE
      exact ⟨c,k,hc,fun i => ⟨(exp_pos _).le,exp_le_exp.mpr (F i).2⟩⟩
    refine ((PB.const (by norm_num : (0:ℝ) ≤ 128)).eb.mul hs he).mono
      (fun i => (inv_pos.mpr (Pool.xi_pos _ _ _)).le) fun i => ?_
    rw [mul_one_div]
    exact Pool.xi_inv_le (by norm_num) (pσ i) (pD i)
  obtain ⟨c1,k1,h1,F1⟩ := hσ
  obtain ⟨c2,k2,h2',F2⟩ := hρ
  obtain ⟨c3,k3,h3,F3⟩ := hD
  obtain ⟨c4,k4,h4,F4⟩ := hX
  refine ⟨c1+c2+c3+c4,k1+k2+k3+k4,by positivity,fun C hC1 => ?_⟩
  have up {c : ℝ} {k : ℕ} (hc : 0 ≤ c) (hc' : c ≤ c1+c2+c3+c4) (hk : k ≤ k1+k2+k3+k4) :
      c * C^k ≤ (c1+c2+c3+c4) * C^(k1+k2+k3+k4) :=
    mul_le_mul hc' (pow_le_pow_right₀ hC1 hk) (by positivity) (hc.trans hc')
  exact ⟨(F1 ⟨C,hC1⟩).2.trans (up h1 (by linarith) (by omega)),
    (F2 ⟨C,hC1⟩).2.trans (up h2' (by linarith) (by omega)),
    (F3 ⟨C,hC1⟩).2.trans (up h3 (by linarith) (by omega)),
    (F4 ⟨C,hC1⟩).2.trans (exp_le_exp.mpr (up h4 (by linarith) (by omega)))⟩

/-- `H = 512`, explícita. -/
theorem ggmt512 : Ent.GGMT 2 512 := by
  have h := Marton.ggmt (m := 2) le_rfl
  norm_num at h
  exact h

/-- Los cuatro bloques con todos los parámetros como funciones cerradas de `C`. -/
theorem four_closed (C : ℝ) (hC : 0 < C) {M : ℝ} (hM : 0 < M) :
    ∀ᶠ n : ℕ in Filter.atTop, ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V),
      Pool.Context G R n (2*C) (Rich.rhoC C) (Rich.sigC C) →
      Pool.Four G R ((n:ℝ)^(1 - Rich.sigC C/1024))
        (Pool.Dflat (2*C) (Rich.rhoC C) (Rich.sigC C) * log n)
        (Pool.power n (Pool.xi 512 (Rich.sigC C) (Pool.Dflat (2*C) (Rich.rhoC C) (Rich.sigC C))))
        (Pool.err n M) := by
  obtain ⟨h1,h2,h3,h4,-⟩ := Rich.scalesE C hC
  exact Pool.four_at_onceE ggmt512 (by norm_num) (by positivity) h1 h2 h3 h4 hM

/-- `Conclusion` entera con `D` y `ξ` cerrados en `C`. -/
theorem pool_closed (C : ℝ) (hC : 0 < C) {M B : ℝ} (hM : 0 < M) (hB : 0 < B) :
    ∀ᶠ n : ℕ in Filter.atTop, ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V), R.ncard = n →
      Rich.IsRich G R (Rich.rhoC C) (Rich.sigC C) →
      (∀ S ⊆ R, Regular G S → (S.ncard : ℝ) ≤ 2*C * log R.ncard) →
      Pool.Conclusion G R (Rich.sigC C) (Pool.Dflat (2*C) (Rich.rhoC C) (Rich.sigC C))
        (Pool.xi 512 (Rich.sigC C) (Pool.Dflat (2*C) (Rich.rhoC C) (Rich.sigC C))) M B
        (exp (-(log n / log (log n)))) := by
  obtain ⟨h1,h2,h3,h4,-⟩ := Rich.scalesE C hC
  filter_upwards [four_closed C hC hM, Pool.get_ordinary (Update.split_of_trials Update.direct_trials)
    (Pool.reassembly_of_ggmt ggmt512 (by norm_num)) (show 0 < 2*C by positivity) h1 h2 h3 h4 hM hB]
    with n hfour hord
  intro V _ G R hR hr hb
  constructor
  · rw [hR]; exact hfour G R ⟨hR,hr,hb⟩
  · rw [hR]; exact hord G R ⟨hR,hr,hb⟩
end
end Bounty.Regular82.Size

namespace Bounty.Regular82.Rich
open Filter
--RES--
end Bounty.Regular82.Rich
namespace Bounty.Regular82
open Real Filter
open scoped Classical
noncomputable section
--EXC--
/-- Encaje: el teorema final pasando por los parámetros cerrados. -/
theorem target_closed : Filter.Tendsto (fun n : ℕ => (Erdos82.F n : ℝ) / Real.log n)
    Filter.atTop Filter.atTop :=
  from_exclusion (excludeE (construct_sample Size.ggmt512 (by norm_num)))
end
end Bounty.Regular82
#print axioms Bounty.Regular82.Size.sizes
#print axioms Bounty.Regular82.Size.four_closed
#print axioms Bounty.Regular82.Size.pool_closed
#print axioms Bounty.Regular82.target_closed
example : Bounty.Regular82.target_closed = Bounty.target := rfl
set_option pp.fullNames true
#check @Bounty.Regular82.Size.sizes
#check @Bounty.Regular82.Size.pool_closed
