import Conjectures.Erdos.P82.Part036

/-! Encargo 40. El cap mejora al convolucionar: la profundidad de `choose_depth` baja de `(1/l)·log` a `C·log(1/l)`. -/

namespace Bounty.Regular82.Ent
noncomputable section
open Finset Real
open scoped Classical
variable {F : Type} [AddCommGroup F] [Fintype F] {m : ℕ} {C l : ℝ} {p q : F → ℝ}

/-- Un paso: con `l = 1/(1+e)`, dos convoluciones dan cap `1/(1+e·13C/(13C+1))`. -/
theorem cap_double (hg : GGMT m C) (hC : 1 ≤ C) (hm : ∀ x : F, m • x = 0)
    (hp : Prob p) {e : ℝ} (he : 0 ≤ e) (hc : Cap p (1/(1+e))) :
    Cap (dyad p 2) (1/(1+e*(13*C/(13*C+1)))) := by
  intro V z
  have hC0 : 0 < C := by linarith
  have hl : 0 < 1/(1+e) := by positivity
  have hl' : 1/(1+e) ≤ 1 := by rw [div_le_one (by positivity)]; linarith
  rw [push_dyad]
  set r := push p (QuotientAddGroup.mk' V) with hr
  have hr' : Prob r := prob_push hp _
  have hR : log (Nat.card (F ⧸ V)) = log (Nat.card F) - log (Nat.card V) := by
    have h := V.index_mul_card
    rw [AddSubgroup.index_eq_card] at h
    rw [← h, Nat.cast_mul, log_mul]
    · ring
    · exact_mod_cast (Nat.card_pos (α := F ⧸ V)).ne'
    · exact_mod_cast (Nat.card_pos (α := V)).ne'
  have hR0 := log_nat_card_nn (F ⧸ V)
  obtain ⟨h1, h2⟩ := cap_contraction hg hC (quotient_exp hm V) hr'
    (Pairing.cap_quotient hc V) hl hl' (t := exp (1/(1+e) * (log (Nat.card V) - log (Nat.card F))))
    (fun x => hc V x)
  rw [log_exp] at h1 h2
  have hE := energy_pos (prob_conv hr' hr')
  have hs : dyad r 2 z ≤ energy (conv r r) := conv_le_energy (conv r r) z
  refine hs.trans ?_
  rw [← log_le_iff_le_exp hE]
  set v := -log (energy (conv r r)) with hv
  set R := log (Nat.card (F ⧸ V) : ℝ) with hRd
  have e1 : log (Nat.card V) - log (Nat.card F) = -R := by rw [hR]; ring
  rw [e1] at h1 h2 ⊢
  have e2 : 1/(1+e*(13*C/(13*C+1))) = (13*C+1)/(13*C*(1+e)+1) := by
    field_simp
    ring
  rw [e2]
  have h3 : (R - v) ≤ 13*C*(v*(1+e) - R) := by
    have h := mul_le_mul_of_nonneg_left h2 (show 0 ≤ 1+e by positivity)
    have a1 : (1+e)*(1/(1+e)*(R-v)) = R-v := by field_simp
    have a2 : (1+e)*(13*C*(v - -(1/(1+e) * -R))) = 13*C*(v*(1+e) - R) := by field_simp
    linarith only [h, a1, a2]
  have h4 : (13*C+1)/(13*C*(1+e)+1) * R ≤ v := by
    rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    linarith only [h3]
  linarith only [h4, hv]

/-- Iterado: el exceso `e = 1/l − 1` decae con razón absoluta. -/
theorem cap_iter (hg : GGMT m C) (hC : 1 ≤ C) (hm : ∀ x : F, m • x = 0)
    (hp : Prob p) {e : ℝ} (he : 0 ≤ e) (hc : Cap p (1/(1+e))) (k : ℕ) :
    Cap (dyad p (2*k)) (1/(1+e*(13*C/(13*C+1))^k)) := by
  have hC0 : 0 < C := by linarith
  induction k with
  | zero => simpa [dyad] using hc
  | succ k ih =>
    have h := cap_double hg hC hm (prob_dyad hp (2*k)) (by positivity) ih
    rw [mul_assoc, ← pow_succ] at h
    exact h

/-- Versión rápida de `cap_decay`: `l` entra una vez como factor `1/l`, no en el exponente. -/
theorem cap_decay_fast (hg : GGMT m C) (hC : 1 ≤ C) (hm : ∀ x : F, m • x = 0)
    (hp : Prob p) (hc : Cap p l) (hl : 0 < l) (hl' : l ≤ 1) (k : ℕ) :
    log (Nat.card F) + log (energy (dyad p (2*k))) ≤
      log (Nat.card F) * (1/l) * exp (-(k/(13*C+1))) := by
  have hC0 : 0 < C := by linarith
  have he : 0 ≤ 1/l - 1 := by rw [sub_nonneg, le_div_iff₀ hl]; linarith
  have hc' : Cap p (1/(1+(1/l-1))) := by
    rw [show 1/(1+(1/l-1)) = l by field_simp; ring]; exact hc
  have h := cap_iter hg hC hm hp he hc' k
  set x := (1/l-1)*(13*C/(13*C+1))^k with hx
  have hx0 : 0 ≤ x := by positivity
  have hR := log_nat_card_nn F
  have hP := prob_dyad hp (2*k)
  have hsup (y : F) : dyad p (2*k) y ≤ exp (-(1/(1+x)*log (Nat.card F))) := by
    have h1 := h ⊥ (QuotientAddGroup.mk' ⊥ y)
    rw [← mass_eq_push, mass_bot] at h1
    refine h1.trans_eq ?_
    congr 1
    simp
  have hen : energy (dyad p (2*k)) ≤ exp (-(1/(1+x)*log (Nat.card F))) := by
    calc
      _ ≤ ∑ y, dyad p (2*k) y * exp (-(1/(1+x)*log (Nat.card F))) := by
        apply sum_le_sum
        intro y _
        rw [sq]
        exact mul_le_mul_of_nonneg_left (hsup y) (hP.1 y)
      _ = _ := by rw [← sum_mul, hP.2, one_mul]
  have h2 := (log_le_iff_le_exp (energy_pos hP)).mpr hen
  have h3 : 1 - 1/(1+x) ≤ x := by
    rw [sub_le_iff_le_add, ← sub_le_iff_le_add', le_div_iff₀ (by positivity)]
    nlinarith
  have h4 : x ≤ 1/l * exp (-(k/(13*C+1))) := by
    have a : 13*C/(13*C+1) ≤ exp (-(1/(13*C+1))) := by
      refine le_trans (le_of_eq ?_) (add_one_le_exp _)
      field_simp
      ring
    have b := pow_le_pow_left₀ (by positivity) a k
    rw [← exp_nat_mul, show (k:ℝ) * -(1/(13*C+1)) = -(k/(13*C+1)) by ring] at b
    exact mul_le_mul (by linarith) b (by positivity) (by positivity)
  have h5 := mul_le_mul_of_nonneg_left (h3.trans h4) hR
  have h6 : log (Nat.card F) * (1 - 1/(1+x)) = log (Nat.card F) - 1/(1+x)*log (Nat.card F) := by ring
  linarith only [h2, h5, h6]

/-- Costo nuevo del momento de orden `2^(2k+1)`. -/
def fastCost (C l R K : ℝ) (k : ℕ) :=
  exp (R*(1/l)*exp (-(k/(13*C+1))) + (2:ℝ)^(2*k+1)*log K)

variable {X G : Type} [Fintype X] [AddCommGroup G] [Fintype G] {s : G → F → ℝ} {K : ℝ}

theorem moment_labels_fast (hg : GGMT m C) (hC : 1 ≤ C) (hm : ∀ x : F, m • x = 0)
    {a b : X → ℝ} (ha : Prob a) (hb : Prob b) (f : X → F)
    (hc : Cap (push a f) l) (hl : 0 < l) (hl' : l ≤ 1)
    (hK : 0 < K) (h : ∀ x, b x ≤ K*a x)
    (hχ : Pairing.Bichar (fun x y => (s x y : ℂ)))
    (hs : Pairing.Separates (fun x y => (s x y : ℂ))) (he : Nat.card G = Nat.card F) (k : ℕ) :
    ∑ z, |∑ x, b x * s z (f x)| ^ (2 ^ (2*k + 1)) ≤ fastCost C l (log (Nat.card F)) K k := by
  have heq (z : G) : ∑ x, b x * s z (f x) = ∑ y, push b f y * s z y := av_push b f (s z)
  simp_rw [heq]
  apply le_exp_of_log_le
  have hP := prob_push ha f
  have hQ := prob_push hb f
  rw [Pairing.log_sign_moment hχ hs hQ (2*k), he]
  have h1 := log_le_log (energy_pos (prob_dyad hQ (2*k)))
    (energy_bound hP hQ hK.le (push_bound h f) (2*k))
  rw [log_mul (pow_pos hK _).ne' (energy_pos (prob_dyad hP (2*k))).ne', log_pow,
    Nat.cast_pow, Nat.cast_ofNat] at h1
  linarith only [h1, cap_decay_fast hg hC hm hP hc hl hl' k]
end
end Bounty.Regular82.Ent

namespace Bounty.Regular82.CBS
open Filter Real Scale
noncomputable section
variable {C l D δ : ℝ}

/-- Profundidad nueva: logarítmica en `D/(lδ)`. -/
def fastDepth (C l D δ : ℝ) : ℕ := ⌈(13*C+1) * log (max 1 (16*D*log 2/(l*δ)))⌉₊

/-- El orden del momento es polinomial en `D/(lδ)`, con exponente que sólo depende de `C`. -/
theorem fastDepth_pow (hC : 1 ≤ C) :
    (2:ℝ)^(2*fastDepth C l D δ+1) ≤ 8 * (max 1 (16*D*log 2/(l*δ)))^((13*C+1)*log 4) := by
  set x := max 1 (16*D*log 2/(l*δ)) with hx
  have hx1 : 1 ≤ x := le_max_left _ _
  have h4 : 0 < log 4 := log_pos (by norm_num)
  have hn : (fastDepth C l D δ : ℝ) ≤ (13*C+1)*log x + 1 :=
    (Nat.ceil_lt_add_one (mul_nonneg (by linarith) (log_nonneg hx1))).le
  have e : (2:ℝ)^(2*fastDepth C l D δ+1) = 2 * exp (log 4 * fastDepth C l D δ) := by
    rw [pow_succ, pow_mul, mul_comm (log 4), exp_nat_mul, exp_log (by norm_num)]
    norm_num
    ring
  rw [e, rpow_def_of_pos (by linarith)]
  have h := exp_le_exp.mpr (mul_le_mul_of_nonneg_left hn h4.le)
  rw [show log 4 * ((13*C+1)*log x + 1) = log x * ((13*C+1)*log 4) + log 4 by ring, exp_add,
    exp_log (by norm_num)] at h
  linarith only [h]

theorem fastDepth_spec (hC : 1 ≤ C) (hl : 0 < l) (hD : 0 < D) (hδ : 0 < δ) :
    2*D*log 2*(1/l)*exp (-((fastDepth C l D δ : ℝ)/(13*C+1))) ≤ δ/8 := by
  have h2 := log_pos (show (1:ℝ) < 2 by norm_num)
  have hy : 0 < 16*D*log 2/(l*δ) := by positivity
  set x := max 1 (16*D*log 2/(l*δ)) with hx
  have hx0 : 0 < x := lt_of_lt_of_le one_pos (le_max_left _ _)
  have h : log x ≤ (fastDepth C l D δ : ℝ)/(13*C+1) := by
    rw [le_div_iff₀ (by linarith), mul_comm]
    exact Nat.le_ceil _
  have h3 : exp (-((fastDepth C l D δ : ℝ)/(13*C+1))) ≤ (16*D*log 2/(l*δ))⁻¹ := by
    refine (exp_le_exp.mpr (neg_le_neg h)).trans ?_
    rw [exp_neg, exp_log hx0]
    exact inv_anti₀ hy (le_max_right _ _)
  refine (mul_le_mul_of_nonneg_left h3 (by positivity)).trans_eq ?_
  field_simp
  norm_num

/-- Variante puntual de `prior_density`, con el umbral a la vista. -/
theorem prior_density_at (hδ : 0 < δ) (N : ℕ) (a : ℝ) {L : ℝ} (hL : 0 < L)
    (h1 : 1 ≤ log L) (h : 8*(2:ℝ)^N*a/δ ≤ log L) {K : ℝ} (hK : 0 < K)
    (hK' : K ≤ exp (a*L/(log L)^4)) : (2:ℝ)^N*log K ≤ δ*L/8 := by
  have h4 : log L ≤ (log L)^4 := le_self_pow₀ h1 (by decide)
  have hx := mul_le_mul_of_nonneg_right ((div_le_iff₀ hδ).mp (h.trans h4)) hL.le
  have hk := (log_le_iff_le_exp hK).mpr hK'
  apply (mul_le_mul_of_nonneg_left hk (by positivity : 0 ≤ (2:ℝ)^N)).trans
  rw [← mul_div_assoc,div_le_iff₀ (by positivity)]
  linarith only [hx]

/-- Reemplazo de `prior_depth`, con la profundidad explícita y sin `∀ᶠ`. -/
theorem prior_depth_at (hC : 1 ≤ C) (hl : 0 < l) (hD : 0 < D) (hδ : 0 < δ) (a : ℝ)
    {L : ℝ} (hL : 0 < L) (h1 : 1 ≤ log L)
    (h : 8*(2:ℝ)^(2*fastDepth C l D δ+1)*a/δ ≤ log L)
    {R K : ℝ} (hR : R ≤ 2*D*L*log 2) (hK : 0 < K) (hK' : K ≤ exp (a*L/(log L)^4)) :
    Ent.fastCost C l R K (fastDepth C l D δ) ≤ exp (δ*L/4) := by
  have h2 := prior_density_at hδ _ a hL h1 h hK hK'
  have h3 := mul_le_mul_of_nonneg_right (fastDepth_spec hC hl hD hδ) hL.le
  have h4 := mul_le_mul_of_nonneg_right hR
    (show 0 ≤ (1/l)*exp (-((fastDepth C l D δ : ℝ)/(13*C+1))) by positivity)
  rw [Ent.fastCost, exp_le_exp]
  linarith only [h2, h3, h4]
end
end Bounty.Regular82.CBS

namespace Bounty.Regular82.Ent
noncomputable section
open Finset Real
open scoped Classical
variable {F I J Y : Type} [AddCommGroup F] [Fintype F] [Fintype Y] [Fintype I] [DecidableEq I] [DecidableEq J]

/-- `prior_signs` con una cota `M` cualquiera del momento, en vez de `momentCost`. -/
theorem prior_signs_gen
    (hm : ∀ x : F, (2:ℕ) • x = 0) (p : Y → F) (s : F)
    (w : I → Y → ℝ) (hw : ∀ i, Prob (w i))
    (hatom : 0 < Fourier.mass (Spectrum.joint w) (fun y : I → Y => ∑ i, p (y i)) s)
    {τ M : ℝ} (hτ : 0 ≤ τ) (d : ℕ) (ht : 2^(d+1)+2 ≤ Fintype.card I)
    (hmo : ∀ i : I, ∑ z, |rowMoment p w i z| ^ (2^(d+1)) ≤ M)
    (r : J → AddChar F ℂ) (D : Finset (Finset J))
    (hrel : ∀ U : Finset J, U.card ≤ 2 → ∀ z ∈ Spectrum.large (rowMoment p w) τ,
      ∀ v ∈ Spectrum.large (rowMoment p w) τ, ∑ j ∈ U, r j = z+v → U ∈ D)
    (hgap : ∀ A ∈ D, A ≠ ∅ → 3 ≤ A.card)
    (b : J → ℝ) (hb : ∀ j, |b j| = 1)
    (B : (I → Y) → I → J → ℝ)
    (he : ∀ y i j, Moment.signOf (B y i j) = -(b j * χ (r j) (p (y i)))) :
    Moment.Signs (Moment.priorLaw (Spectrum.joint w) (fun y : I → Y => ∑ i, p (y i)) s
      (Spectrum.joint_nonneg w (fun i => (hw i).1)) hatom) B
      (τ * M / (Fintype.card (AddChar F ℂ) * Fourier.mass (Spectrum.joint w)
          (fun y : I → Y => ∑ i, p (y i)) s)) := by
  have hprod (A : Finset J) : ∃ c : ℝ, |c| = 1 ∧
      ∀ y, ∏ j ∈ A, (b j * χ (r j) (p y)) = c * χ (∑ j ∈ A, r j) (p y) := by
    refine ⟨∏ j ∈ A, b j,by simp [abs_prod,hb],?_⟩
    intro y
    rw [prod_mul_distrib, χ_sum_left hm]
  exact Spectrum.prior_signs χ p s (binaryOrthogonal hm s) (fun z x => χ_sum hm z univ x)
    (χ_add_left hm) (χ_abs hm) w (fun i => (hw i).1) (fun i => (hw i).2) hatom hτ
    (dual_binary hm) (rowMoment p w) (fun _ _ => rfl) (2^(d+1)) (by positivity) ht hmo
    1 le_rfl (fun A => ∑ j ∈ A, r j) D hrel hgap (fun j y => b j * χ (r j) (p y))
    hprod B he
end
end Bounty.Regular82.Ent

namespace Bounty.Regular82.Ent
noncomputable section
open Finset Real Selection Spectrum
open scoped Classical
variable {V S I J F : Type} [Fintype V] [Fintype I] [AddCommGroup F] [Fintype F]
  {q : ℕ} {G : SimpleGraph V} {R : Set V} {bank : Bank.Design q S}
  {Q : Bool → Finset V} {P W T : Finset V} {A : Bool → V → V → ZMod 2}
  {Apm : V → V → ZMod 2} {a : Bank.Vertex S → V} {word : V → Bank.Word q}
  {ordEdit : Bool → V → Prop} {sendEdit : V → Prop}
  {p : V → F} {b : Bool → V → ℝ} {k : Bool → V → F → ℝ}
  {center size rank l K ε δ η γ : ℝ}
  {w : I → Bank.Word q} {s : F} {μ : Law (I → V)} {d z H α C : ℝ}

omit [Fintype I] in
theorem fiber_moment_fast (hg : GGMT 2 C) (hC : 1 ≤ C)
    (hp : Trace.Prepared G R bank Q P W T A Apm a word ordEdit sendEdit p b k
      center size rank l K ε δ η γ) (hl : 0 < l) (hl' : l ≤ 1) (hK : 0 < K)
    (w : I → Bank.Word q) (j : ℕ) (i : I) :
    ∑ z, |rowMoment p (fiberWeights P word w) i z| ^ (2^(2*j+1)) ≤
      fastCost C l (log (Nat.card F)) K j :=
  moment_labels_fast (s := χ) hg hC hp.binary (Trace.uniform_prob T (hp.posP.mono hp.sub))
    (fiber_bound hp hK w i).1 p hp.cap hl hl' hK (fiber_bound hp hK w i).2
    (binary_bichar hp.binary) (binary_separates hp.binary) (binary_card F) j

theorem fiber_signs_fast [DecidableEq J] (hg : GGMT 2 C) (hC : 1 ≤ C)
    (hp : Trace.Prepared G R bank Q P W T A Apm a word ordEdit sendEdit p b k
      center size rank l K ε δ η γ)
    (hs : Condition.Selected G Q P A sendEdit word p k w s μ d (z/Fintype.card F) H α)
    (hl : 0 < l) (hl' : l ≤ 1) (hK : 0 < K)
    {o : J → Bool} {x : J → V} (hx : ∀ j, x j ∈ Q (o j))
    {τ σ : ℝ} (hτ : 0 ≤ τ) (j : ℕ) (ht : 2^(2*j+1)+2 ≤ Fintype.card I)
    (hcost : ∀ M : ℝ, z ≤ M → τ * fastCost C l (log (Nat.card F)) K j / M ≤ σ)
    (v : J → AddChar F ℂ) (hv : ∀ j t, χ (v j) t = k (o j) (x j) t)
    (D : Finset (Finset J))
    (hrel : ∀ U : Finset J, U.card ≤ 2 →
      ∀ z ∈ large (rowMoment p (fiberWeights P word w)) τ,
      ∀ t ∈ large (rowMoment p (fiberWeights P word w)) τ, ∑ j ∈ U, v j = z+t → U ∈ D)
    (hgap : ∀ U ∈ D, U ≠ ∅ → 3 ≤ U.card) :
    Moment.Signs μ (Post.bit A o x) σ := by
  have hu (j : J) : |-b (o j) (x j)| = 1 := by
    rcases hp.signs.unit (o j) (x j) with h|h <;> norm_num [h]
  obtain ⟨hm,hm',he⟩ := fiber_prior hs.pre
  have h := prior_signs_gen hp.binary p s (fiberWeights P word w)
    (fun i => (fiber_bound hp hK w i).1) hm hτ (2*j) ht
    (fiber_moment_fast hg hC hp hl hl' hK w j) v D hrel hgap
    (fun j => -b (o j) (x j)) hu (modelBit o x p b v) (model_sign o x p b v)
  refine bit_signs hs.pre hp.signs hx hv (δ := τ * fastCost C l (log (Nat.card F)) K j /
    (Fintype.card (AddChar F ℂ) * Fourier.mass (Spectrum.joint (fiberWeights P word w))
      (Condition.sumLabel p) s)) ?_ (hcost _ ?_)
  · rw [he]
    exact h
  · rw [AddChar.card_eq,mul_comm]
    exact (div_le_iff₀ (by positivity : 0 < (Fintype.card F : ℝ))).mp hm'
end
end Bounty.Regular82.Ent

namespace Bounty.Regular82.Ent
noncomputable section
open Finset Real Selection Spectrum MarkedQC Filter
open scoped Classical
variable {C l D ξ δ : ℝ}

/-- El orden de momento que reemplaza a `m` y a `g`. -/
def fastOrder (C l D δ : ℝ) : ℕ := 2^(2*CBS.fastDepth C l D δ+1)

/-- `RowBound` con umbral puntual en `L` y orden explícito. -/
theorem row_bound_at (hg : GGMT 2 C) (hC : 1 ≤ C) (hl : 0 < l) (hl' : l ≤ 1)
    (hD : 0 < D) (hξ : 0 < ξ) (a : ℝ) {L : ℝ} (hL : 0 < L) (h1 : 1 ≤ log L)
    (h : 8*(fastOrder C l D (ξ/25) : ℝ)*a/(ξ/25) ≤ log L) :
    RowBound l D ξ a L (fastOrder C l D (ξ/25)) := by
  intro V S I F _ _ _ q G R bank Q P W T A Apm f word oe se p b k c sz ε δ η γ hp w i
  have hR : log (Nat.card F) ≤ 2*D*L*log 2 := hp.order.trans_eq (by ring)
  refine (fiber_moment_fast hg hC hp hl hl' (exp_pos _) w _ i).trans ?_
  refine (CBS.prior_depth_at hC hl hD (show 0 < ξ/25 by positivity) a hL h1 ?_ hR
    (exp_pos _) le_rfl).trans_eq (by congr 1; ring)
  simpa [fastOrder] using h

/-- Mismo enunciado que `eventually_row_bound`, con `g` polinomial en `D/(lξ)`. -/
theorem eventually_row_bound_fast (hg : GGMT 2 C) (hC : 1 ≤ C) (hl : 0 < l) (hl' : l ≤ 1)
    (hD : 0 < D) (hξ : 0 < ξ) :
    ∃ g : ℕ, (g:ℝ) ≤ 8 * (max 1 (16*D*log 2/(l*(ξ/25))))^((13*C+1)*log 4) ∧
      0 < g ∧ Even g ∧ ∀ a : ℝ, ∀ᶠ L : ℝ in atTop,
      g+2 ≤ Scale.senders L ∧ RowBound l D ξ a L g := by
  refine ⟨fastOrder C l D (ξ/25), ?_, by unfold fastOrder; positivity,
    Even.pow_of_ne_zero even_two (Nat.succ_ne_zero _), ?_⟩
  · have h := CBS.fastDepth_pow (l := l) (D := D) (δ := ξ/25) hC
    simpa [fastOrder] using h
  intro a
  filter_upwards [Scale.senders_tendsto.eventually (eventually_ge_atTop (fastOrder C l D (ξ/25)+2)),
    eventually_gt_atTop (0:ℝ), tendsto_log_atTop.eventually (eventually_ge_atTop
      (max 1 (8*(fastOrder C l D (ξ/25) : ℝ)*a/(ξ/25))))] with L hs hL hlog
  exact ⟨hs, row_bound_at hg hC hl hl' hD hξ a hL ((le_max_left _ _).trans hlog)
    ((le_max_right _ _).trans hlog)⟩

/-- `PriorBound` con umbral puntual; `hsc` es `prior_scalar`, que pide `L ≥ (4/δ)(log L)^1099`. -/
theorem prior_bound_at (hg : GGMT 2 C) (hC : 1 ≤ C) (hl : 0 < l) (hl' : l ≤ 1)
    (hD : 0 < D) (hδ : 0 < δ) (a : ℝ) {L : ℝ} (hL : 0 < L) (h1 : 1 ≤ log L)
    (hthr : 8*(fastOrder C l D δ : ℝ)*a/δ ≤ log L)
    (hsend : fastOrder C l D δ + 2 ≤ Scale.senders L)
    (hsc : ∀ M P : ℝ, 0 ≤ M → M ≤ exp (δ*L/2) →
      exp (-(log L)^1099) ≤ P → exp (-(δ*L)) * M / P ≤ 1/L^7) :
    PriorBound l D δ a L := by
  intro V S I J Λ F _ _ _ _ _ _ q G R bank Q P W T A Apm f word oe se p b k c sz ε δ' η γ
    w s μ d H α o x i₀ tests m h u β ρ hp hs ht hx hm hh hgood
  have hR : log (Nat.card F) ≤ 2*D*L*log 2 := hp.order.trans_eq (by ring)
  have hτ : exp (-(δ*L)) < 1 := exp_lt_one_iff.mpr (neg_neg_of_pos (mul_pos hδ hL))
  choose v hv using fun j => sign_is_char (hp.signs.char (o j) (x j)) (hp.signs.mul (o j) (x j))
  have hu (j : J) : |-b (o j) (x j)| = 1 := by
    rcases hp.signs.unit (o j) (x j) with he|he <;> norm_num [he]
  have he (j : J) (y : V) (hy : fiberWeights P word w i₀ y ≠ 0) :
      reference Q A (x j) y = -b (o j) (x j) * χ (v j) (p y) := by
    have hy' : y ∈ Condition.cell (P : Set V) word (w i₀) := unif_support hy
    rw [reference_mem A hp.disQ (hx j), hp.signs.repr _ _ (hx j) _ hy'.1,
      neg_mul,χ,hv]
  obtain ⟨D',hrel,hgap⟩ := Support82.suite_prior hp.binary p (fiberWeights P word w)
    (reference Q A) i₀ tests x v (fun j => -b (o j) (x j))
    (fiber_bound hp (exp_pos _) w i₀).1.2 he hu hτ hm hh hgood
  have hcost := CBS.prior_depth_at hC hl hD hδ a hL h1 (by simpa [fastOrder] using hthr) hR
    (exp_pos _) le_rfl
  refine fiber_signs_fast hg hC hp hs hl hl' (exp_pos _) hx (exp_pos (-(δ*L))).le
    (CBS.fastDepth C l D δ) (hsend.trans_eq ht.symm) (fun M hM => hsc _ M (exp_pos _).le
      (hcost.trans (exp_le_exp.mpr (by linarith only [mul_pos hδ hL]))) hM)
    v hv D' hrel hgap

theorem eventually_prior_bound_fast (hg : GGMT 2 C) (hC : 1 ≤ C) (hl : 0 < l) (hl' : l ≤ 1)
    (hD : 0 < D) (hδ : 0 < δ) (a : ℝ) :
    ∀ᶠ L : ℝ in atTop, PriorBound l D δ a L := by
  filter_upwards [Scale.senders_tendsto.eventually (eventually_ge_atTop (fastOrder C l D δ+2)),
    eventually_gt_atTop (0:ℝ), tendsto_log_atTop.eventually (eventually_ge_atTop
      (max 1 (8*(fastOrder C l D δ : ℝ)*a/δ))), CBS.prior_scalar hδ] with L hs hL hlog hsc
  exact prior_bound_at hg hC hl hl' hD hδ a hL ((le_max_left _ _).trans hlog)
    ((le_max_right _ _).trans hlog) hs hsc
end
end Bounty.Regular82.Ent

namespace Bounty.Regular82.Post
open Real Filter Scale Bank Parity Selection
open scoped Classical
noncomputable section
theorem parameters_fast {A ξ D σ H : ℝ} (hA : 1 ≤ A) (hξ : 0 < ξ) (hD : 0 < D)
    (hσ : 0 < σ) (hσ' : σ < 1/4) (hg : Ent.GGMT 2 H) (hH : 1 ≤ H) (a : ℝ) :
    ∀ᶠ L : ℝ in atTop, Nonempty (Parameters A ξ (capRate ξ σ D) D a L) := by
  have ha := zero_lt_one.trans_le hA
  have hξ' : 0 < ξ / 8 := by positivity
  have hB : 0 ≤ spaceRate D := by unfold spaceRate; positivity
  have hl : 0 < capRate ξ σ D := by unfold capRate; positivity
  have hl' : capRate ξ σ D ≤ 1 := by
    have h2 : (1:ℝ)/2 ≤ log 2 := by
      have he := log_le_sub_one_of_pos (show 0 < (2:ℝ)⁻¹ by norm_num)
      rw [log_inv] at he
      linarith
    unfold capRate
    rw [div_le_iff₀ (by positivity)]
    apply (min_le_right _ _).trans
    linarith [mul_nonneg hD.le (by positivity : (0:ℝ) ≤ log 2)]
  obtain ⟨m,_,_,_,hm⟩ := Ent.eventually_row_bound_fast hg hH hl hl' hD hξ'
  obtain ⟨δ,α,u,hδ,_,hb,hr⟩ := ScaleCB.choose hA hξ' hB m 7
  obtain ⟨g,_,hg',_,hs⟩ := Ent.eventually_row_bound_fast hg hH hl hl' hD hδ
  obtain ⟨W,η,hη,hw⟩ := hr g hg'
  obtain ⟨ρ,hρ,ht⟩ := Tilt.eventually_sampling hA
    (show 0 < 1/(2*A) by positivity) hξ' hη hB
  filter_upwards [envelope hA hρ ξ, CBS.cutoff_large hA 0 3, hm a, hs a,
    Ent.eventually_prior_bound_fast hg hH hl hl' hD hδ a, hw, hb, ht] with L he hc hr₁ hr₂ hp hw' hb' ht'
  obtain ⟨N,hN⟩ := ht'
  have hc' : 3 ≤ CBS.cutoff A L := by
    rw [pow_zero, mul_one] at hc
    exact_mod_cast hc
  exact ⟨⟨m,g,u,N,δ,α,W,η,ρ,he,hc',hr₁.2,hr₂.2,hp,hw',hb',hN⟩⟩
end
end Bounty.Regular82.Post

namespace Bounty.Regular82
open Real Filter
open scoped Classical
noncomputable section
theorem construct_sample_fast {H : ℝ} (hg : Ent.GGMT 2 H) (hH : 1 ≤ H) : SampleConstruction := by
  intro A ρ σ D ξ hA hρ hρ' hσ hσ' hD hξ
  obtain ⟨C,_,hc⟩ := Trace.bank_preparation hρ hρ' hσ hσ' hD hξ
  have hu : Tendsto (fun n : ℕ => log (n:ℝ)) atTop atTop :=
    tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [hc, Condition.eventually_matrix hA hσ hσ' hξ, hu.eventually
    (Post.parameters_fast hA hξ hD hσ hσ' hg hH (Bank.expandedBound C + 2))]
    with n hbank hmat hp
  intro V _ G R hr rich pool
  obtain ⟨z⟩ := hp
  obtain ⟨S,_,bank,hscale,hposs⟩ := hbank G R hr rich pool
  obtain ⟨F,_,_,Q,P,W,T,B,Apm,f,word,ordEdit,sendEdit,p,b,k,center,hprep⟩ := hposs
  obtain ⟨B',ht,hrep,_⟩ := Support82.pad_prepared hprep
  obtain ⟨w,s,μ,Q',hw,hsel,hord⟩ := hmat hr pool ht z.sample.crop
  exact z.realize hscale (Fintype.card_fin _) ht hrep hw hsel hord
end
end Bounty.Regular82

/-- Control de encaje: el teorema final con los momentos rápidos. -/
theorem target_fast : Filter.Tendsto (fun n : ℕ => (Erdos82.F n : ℝ) / Real.log n)
    Filter.atTop Filter.atTop := by
  open Bounty.Regular82 in
  obtain ⟨H, hH, hg⟩ := Marton.exists_ggmt (m := 2) le_rfl
  exact conditional_limit (Pool.pool_of_ggmt hg hH (Update.split_of_trials Update.direct_trials))
    (construct_sample_fast hg hH)
#print axioms Bounty.Regular82.Ent.cap_decay_fast
#print axioms Bounty.Regular82.CBS.fastDepth_pow
#print axioms Bounty.Regular82.Ent.row_bound_at
#print axioms Bounty.Regular82.Ent.prior_bound_at
#print axioms target_fast
