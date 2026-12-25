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

/-! Recorte 02 (`Sparse02.lean`), copiado para usarlo junto con los otros dos. -/
section
open Real
theorem choose_sparse_log {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) :
    ∃ α : ℝ, 0 < α ∧ exp (2*δ/α) = (1 + 4000*A/δ)^(40000:ℕ) ∧ ∀ L : ℝ, 0 ≤ L →
      ∃ d : ℝ, 0 ≤ d ∧ 2 * A * L * exp (-d) + 10 * (⌊α * L⌋₊ : ℝ) * d ≤ δ * L / 1000 := by
  have hx : 0 < 4000*A/δ := by positivity
  have hx1 : 0 < 1 + 4000*A/δ := by linarith
  let d := log (1 + 4000*A/δ)
  have hd : 0 < d := log_pos (by linarith)
  let α := δ / (20000 * d)
  have hα : 0 < α := by unfold α; positivity
  refine ⟨α, hα, ?_, fun L hL => ⟨d, hd.le, ?_⟩⟩
  · have h : 2*δ/α = (40000:ℕ) * d := by unfold α; push_cast; field_simp; ring
    rw [h, exp_nat_mul, exp_log hx1]
  · have hdec : exp (-d) ≤ δ / (4000*A) := by
      rw [exp_neg, exp_log hx1, show δ/(4000*A) = (4000*A/δ)⁻¹ by field_simp]
      exact inv_anti₀ hx (by linarith)
    calc
      _ ≤ 2 * A * L * (δ / (4000*A)) + 10 * (α * L) * d := by
        gcongr
        exact Nat.floor_le (by positivity)
      _ = _ := by
        have he : α * d = δ / 20000 := by unfold α; field_simp
        have he' : A * (δ / (4000*A)) = δ / 4000 := by field_simp
        linear_combination 10 * L * he + 2 * L * he'

end
namespace Bounty.Regular82.Support82
open Filter Real
noncomputable section
variable {A ξ δ L : ℝ} {g u r : ℕ}
theorem choose_budget_fast (hA : 0 < A) (hξ : 0 < ξ) (hδ : 0 < δ) (hd : δ ≤ ξ / 100)
    (hg : g * δ ≤ ξ / 100) :
    ∃ (α : ℝ) (u : ℕ), 0 < α ∧ exp (2*δ/α) = (1 + 4000*A/δ)^(40000:ℕ) ∧
      (u:ℝ) ≤ (12 * A + 2 * ξ) / ξ + 1 ∧ ∀ᶠ L : ℝ in atTop, Budget A ξ δ L g u ⌊α * L⌋₊ := by
  obtain ⟨α, hα, hT, hs⟩ := choose_sparse_log hA hδ
  let u := ⌈(12 * A + 2 * ξ) / ξ⌉₊
  have hu : (12 * A + 2 * ξ) / ξ ≤ u := Nat.le_ceil _
  refine ⟨α, u, hα, hT, (Nat.ceil_lt_add_one (by positivity)).le, ?_⟩
  filter_upwards [eventually_ge_atTop (1 : ℝ), eventually_ge_atTop (2 / α),
    linear_exp hξ (2 * A + 1), eventually_poly hA u] with L hL hαL hl hp
  refine ⟨hA, hξ, hδ, hd, hg, (div_le_iff₀ hξ).mp hu, hL,
    Nat.le_floor ?_, hs L (zero_le_one.trans hL), ?_, hp⟩
  · push_cast
    rw [mul_comm]
    exact (div_le_iff₀ hα).mp hαL
  · linarith only [hl]
end
end Bounty.Regular82.Support82
namespace Bounty.Regular82.ScaleCB
open Real Filter Scale CBS
open scoped Classical
noncomputable section
theorem choose_fast {A ξ B : ℝ} (hA : 1 ≤ A) (hξ : 0 < ξ) (hB : 0 ≤ B) (m N : ℕ) :
    ∃ (δ α : ℝ) (u : ℕ), 0 < δ ∧ 0 < α ∧
      δ = ξ/100/(m+1) ∧ exp (2*δ/α) = (1 + 4000*A/δ)^(40000:ℕ) ∧ (u:ℝ) ≤ (12*A + 2*ξ)/ξ + 1 ∧
      (∀ᶠ L : ℝ in atTop, Support82.Budget A ξ δ L m u ⌊α*L⌋₊) ∧
      ∀ g : ℕ, 0 < g → ∃ W η₀ : ℝ, 0 < η₀ ∧
        ∀ᶠ L : ℝ in atTop, Ready A δ α B W η₀ L g (u+1) N := by
  let δ := ξ/100/((m:ℝ)+1)
  have hδ : 0 < δ := by unfold δ; positivity
  have hd : δ ≤ ξ/100 := div_le_self (by positivity) (by simp)
  have hm : m * δ ≤ ξ/100 := by
    unfold δ
    rw [← mul_div_assoc, div_le_iff₀ (by positivity)]
    linarith only [hξ]
  obtain ⟨α, u, hα, hT, hu, hb⟩ := Support82.choose_budget_fast (zero_lt_one.trans_le hA) hξ hδ hd hm
  exact ⟨δ, α, u, hδ, hα, rfl, hT, hu, hb, fun _ hg => uniform hA hδ hα hB hg (u+1) N⟩
end
end Bounty.Regular82.ScaleCB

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
  obtain ⟨δ,α,u,hδ,_,_,_,_,hb,hr⟩ := ScaleCB.choose_fast hA hξ' hB m 7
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

/-! Segunda parte: la misma mejora en la dicotomía de piezas, y con ella `1/ξ` polinomial en `D/σ`. -/
namespace Bounty.Regular82.Ent
noncomputable section
open Finset Real
open scoped Classical
variable {F : Type} [AddCommGroup F] [Fintype F] {m : ℕ} {C l : ℝ} {p : F → ℝ}
/-- Reemplaza la condición `100*C*log 8 ≤ l*j`. -/
def Deep (C l : ℝ) (j : ℕ) : Prop := ∃ k : ℕ, j = 2*k ∧ 4/l ≤ exp (k/(13*C+1))

theorem cap_energy_fast (hg : GGMT m C) (hC : 1 ≤ C) (hm : ∀ x : F, m • x = 0)
    (hp : Prob p) (hc : Cap p l) (hl : 0 < l) (hl' : l ≤ 1) {j : ℕ} (hj : Deep C l j) :
    energy (dyad p j) ≤ exp (-3*log (Nat.card F)/4) := by
  obtain ⟨k, rfl, hk⟩ := hj
  have h := cap_decay_fast hg hC hm hp hc hl hl' k
  have h1 : 1/l * exp (-(k/(13*C+1))) ≤ 1/4 := by
    rw [exp_neg, ← div_eq_mul_inv, div_le_iff₀ (exp_pos _)]
    linarith only [hk, show 4/l = 4*(1/l) by ring]
  have h2 := mul_le_mul_of_nonneg_left h1 (log_nat_card_nn F)
  rw [← log_le_iff_le_exp (energy_pos (prob_dyad hp _))]
  linarith only [h, h2]
end
end Bounty.Regular82.Ent

namespace Bounty.Regular82.Pairing
open Finset Ent Real
open scoped Classical
noncomputable section
variable {X Y W F G : Type} [Fintype X] [Fintype Y] [Fintype W]
variable [AddCommGroup F] [AddCommGroup G] [Fintype F] [Fintype G]
variable {m j : ℕ} {C l : ℝ} {K : F → G → ℂ}
theorem cap_quotient_energy_fast (hg : GGMT m C) (hC : 1 ≤ C) (hm : ∀ x : F, m • x = 0)
    (hl : 0 < l) (hl' : l ≤ 1) (hj : Ent.Deep C l j)
    {p : X → ℝ} {φ : X → F} (hp : Prob p) (hc : Cap (push p φ) l) (U : AddSubgroup F) :
    energy (dyad (push p (QuotientAddGroup.mk' U ∘ φ)) j) ≤
      exp (-3 * log (Nat.card (F ⧸ U)) / 4) := by
  rw [← push_comp]
  exact cap_energy_fast hg hC (quotient_exp hm U) (prob_push (prob_push hp φ) _)
    (cap_quotient hc U) hl hl' hj
theorem cap_pool_norm_fast (h : Bichar K) (hg : GGMT m C) (hC : 1 ≤ C)
    (hm : ∀ x : F, m • x = 0) (hm' : ∀ y : G, m • y = 0)
    (hl : 0 < l) (hl' : l ≤ 1) (hj : Ent.Deep C l j)
    {S T : Set W} {φ : W → F} {ψ : W → G} {A : W → W → ℝ}
    (hS : S.Nonempty) (hT : T.Nonempty)
    (hcφ : Cap (push (uniform S.toFinset) φ) l) (hcψ : Cap (push (uniform T.toFinset) ψ) l)
    {f g : W → ℂ} (hf : ∀ x ∈ S, ‖f x‖ ≤ 1) (hfg : ∀ y ∈ T, ‖g y‖ ≤ 1)
    (hA : ∀ x ∈ S, ∀ y ∈ T, (A x y : ℂ) = f x * K (φ x) (ψ y) * g y) :
    Pool.NormLE S T A (opRate (log (Nat.card (F ⧸ h.leftKernel))) j) := by
  have hS' : S.toFinset.Nonempty := by simpa using hS
  have hT' : T.toFinset.Nonempty := by simpa using hT
  have h₁ := cap_quotient_energy_fast hg hC hm hl hl' hj (prob_uniform hS') hcφ h.leftKernel
  have h₂ := cap_quotient_energy_fast hg hC hm' hl hl' hj (prob_uniform hT') hcψ h.rightKernel
  rw [← h.descend_card] at h₂
  refine pool_norm h.descend_bichar h.descend_separates hS hT (card_exp _) h₁ h₂ hf hfg ?_
  simpa only [Function.comp_apply, h.descend_mk] using hA
end
end Bounty.Regular82.Pairing
namespace Bounty.Regular82.Pairing
open Finset Ent Real
open scoped Classical
noncomputable section
variable {X Y W : Type} [Fintype X] [Fintype Y] [Fintype W]
variable {m d j : ℕ} [NeZero m] {C l : ℝ}
variable {U V : AddSubgroup (Fin d → ZMod m)}
variable {a₀ b₀ : Fin d → ZMod m}
theorem affine_dot_norm_fast (hg : GGMT m C) (hC : 1 ≤ C)
    (hl : 0 < l) (hl' : l ≤ 1) (hj : Ent.Deep C l j)
    {S T : Set W} {φ : W → U} {ψ : W → V} {a b : W → Fin d → ZMod m}
    {A : W → W → ℝ} {u v : W → ℂ}
    (hS : S.Nonempty) (hT : T.Nonempty)
    (ha : ∀ x ∈ S, a x = (φ x).val + a₀) (hb : ∀ y ∈ T, b y = (ψ y).val + b₀)
    (hcφ : Cap (push (uniform S.toFinset) φ) l) (hcψ : Cap (push (uniform T.toFinset) ψ) l)
    (hu : ∀ x ∈ S, ‖u x‖ ≤ 1) (hv : ∀ y ∈ T, ‖v y‖ ≤ 1)
    (hA : ∀ x ∈ S, ∀ y ∈ T, (A x y : ℂ) = u x * dotChar (a x) (b y) * v y) :
    Pool.NormLE S T A
      (opRate (log (Nat.card (U ⧸ ((dotChar_bichar m d).restrict U V).leftKernel))) j) := by
  let h := dotChar_bichar m d
  let f := fun x => u x * (dotChar a₀ b₀ * dotChar (φ x).val b₀)
  let g := fun y => dotChar a₀ (ψ y).val * v y
  have hf (x) (hx : x ∈ S) : ‖f x‖ ≤ 1 := by
    dsimp [f]
    rw [norm_mul, norm_mul, h.norm, h.norm, mul_one, mul_one]
    exact hu x hx
  have hfg (y) (hy : y ∈ T) : ‖g y‖ ≤ 1 := by
    dsimp [g]
    rw [norm_mul, h.norm, one_mul]
    exact hv y hy
  refine cap_pool_norm_fast (h.restrict U V) hg hC (ZModModule.char_nsmul_eq_zero m)
    (ZModModule.char_nsmul_eq_zero m) hl hl' hj hS hT hcφ hcψ hf hfg ?_
  intro x hx y hy
  rw [hA x hx y hy, ha x hx, hb y hy, add_comm _ a₀, add_comm _ b₀, h.translate]
  dsimp [f, g]
  ring
end
end Bounty.Regular82.Pairing
namespace Bounty.Regular82.Pool
open Real Filter
open scoped Classical
noncomputable section
theorem piece_dichotomy_fast {ρ σ C : ℝ} (hρ : 0 < ρ) (hσ : 0 < σ) (hσ' : σ < 1/4)
    (hg : Ent.GGMT 2 C) (hC : 1 ≤ C) :
    ∀ᶠ n : ℕ in atTop, ∀ {V : Type} [Fintype V] {G : SimpleGraph V} {R S T : Set V}
    {A : V → V → ZMod 2} {d j : ℕ} {f g : V → Fin d → ZMod 2} {l : ℝ},
    R.ncard = n → Rich.IsRich G R ρ σ → S ⊆ R → T ⊆ R →
    (n : ℝ) ^ (1 - σ/4) ≤ S.ncard → (n : ℝ) ^ (1 - σ/4) ≤ T.ncard →
    0 < l → l ≤ 1 → Ent.Deep C l j →
    (∀ x ∈ S, ∀ y ∈ T, A x y = ∑ i, f x i * g y i) →
    Residue.CappedPiece f l S.toFinset → Residue.CappedPiece g l T.toFinset →
    ρ/4 * S.ncard * T.ncard ≤ ∑ x ∈ S.toFinset, ∑ y ∈ T.toFinset, error G A x y ∨
    NormLE S T (sign A) (Pairing.opRate (log n / 4) j) := by
  filter_upwards [piece_rich_scale hσ,eventually_gt_atTop (1:ℕ)] with n hscale hn
  intro V _ G R S T A d j f g l hnR hr hS hT hs ht hl hl' hj hA hX hY
  obtain ⟨hs',U,u,φ,hφ,cφ⟩ := hX
  obtain ⟨ht',W,w,ψ,hψ,cψ⟩ := hY
  let K := U ⧸ ((Pairing.dotChar_bichar 2 d).restrict U W).leftKernel
  by_cases hk : log (Nat.card K) < log n / 4
  · left
    have hrich := Residue.rich_graph (m := 2) hr (by norm_num)
      (S := S.toFinset) (T := T.toFinset) (by simpa using hS) (by simpa using hT)
    rw [hnR] at hrich
    have h₁ : (n : ℝ) ^ (1 - σ) ≤ (T.toFinset.card : ℝ) / (2:ℕ) := by
      rw [← Set.ncard_eq_toFinset_card']
      push_cast
      linarith
    have h₂ : (Nat.card K : ℝ) * (n : ℝ) ^ (1/8 : ℝ) ≤ S.toFinset.card / 2 := by
      rw [← Set.ncard_eq_toFinset_card']
      exact (piece_low_scale Nat.card_pos hσ' hn hk).trans (hscale.trans (by linarith))
    have hlow := Residue.low_order hrich hρ.le hφ hψ h₁ h₂
    rw [← Set.ncard_eq_toFinset_card', ← Set.ncard_eq_toFinset_card'] at hlow
    norm_num only [Nat.cast_ofNat, show (2:ℝ) * 2 = 4 by norm_num] at hlow
    refine hlow.trans_eq (Finset.sum_congr rfl fun x hx => Finset.sum_congr rfl fun y hy => ?_)
    rw [← hA x (Set.mem_toFinset.mp hx) y (Set.mem_toFinset.mp hy)] <;> rfl
  · right
    have hsign : ∀ x ∈ S, ∀ y ∈ T, (sign A x y : ℂ) =
        (1:ℂ) * Pairing.dotChar (f x) (g y) * 1 := by
      intro x hx y hy
      rw [one_mul, mul_one, Pairing.dotChar, ← hA x hx y hy, Pairing.std_sign, sign]
      split <;> simp
    have hnorm := Pairing.affine_dot_norm_fast (S := S) (T := T) (u := fun _ => 1) (v := fun _ => 1)
      (A := sign A) (a := f) (b := g) (a₀ := u) (b₀ := w) hg hC hl hl' hj
      (by simpa using hs') (by simpa using ht')
      (fun x hx => hφ x (Set.mem_toFinset.mpr hx)) (fun y hy => hψ y (Set.mem_toFinset.mpr hy))
      cφ cψ (by simp) (by simp) hsign
    apply hnorm.mono
    exact mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr
      (div_le_div_of_nonneg_right (neg_le_neg (le_of_not_gt hk)) (by positivity))) (by norm_num)
end
end Bounty.Regular82.Pool


namespace Bounty.Regular82.Ent
noncomputable section
open Finset Real
open scoped Classical

/-- El cap pasa a imágenes por homomorfismos sobreyectivos. -/
theorem Cap.map_surj {F G : Type} [AddCommGroup F] [Fintype F] [AddCommGroup G] [Fintype G]
    {p : F → ℝ} {l : ℝ} (h : Cap p l) (ψ : F →+ G) (hψ : Function.Surjective ψ) :
    Cap (push p ψ) l := by
  intro V z
  obtain ⟨b, rfl⟩ := QuotientAddGroup.mk'_surjective V z
  obtain ⟨a, rfl⟩ := hψ b
  have key : push (push p ψ) (QuotientAddGroup.mk' V) (QuotientAddGroup.mk' V (ψ a)) =
      push p (QuotientAddGroup.mk' (V.comap ψ)) (QuotientAddGroup.mk' (V.comap ψ) a) := by
    rw [push_comp]
    unfold push
    refine sum_congr rfl fun x _ => ?_
    have e : ((QuotientAddGroup.mk' V ∘ ψ) x = QuotientAddGroup.mk' V (ψ a)) ↔
        (QuotientAddGroup.mk' (V.comap ψ) x = QuotientAddGroup.mk' (V.comap ψ) a) := by
      simp only [Function.comp_apply, QuotientAddGroup.mk'_apply, QuotientAddGroup.eq,
        AddSubgroup.mem_comap, map_add, map_neg]
    split_ifs with h1 h2 h2
    · rfl
    · exact absurd (e.mp h1) h2
    · exact absurd (e.mpr h2) h1
    · rfl
  rw [key]
  refine (h (V.comap ψ) _).trans (le_of_eq ?_)
  congr 2
  have hi := AddSubgroup.index_comap_of_surjective V hψ
  have h1 := AddSubgroup.card_mul_index (V.comap ψ)
  have h2 := AddSubgroup.card_mul_index V
  rw [hi] at h1
  have hk : (0:ℝ) < V.index := by
    exact_mod_cast Nat.pos_of_ne_zero (AddSubgroup.index_ne_zero_of_finite (H := V))
  have hv : (0:ℝ) < Nat.card V := by exact_mod_cast Nat.card_pos
  have hw : (0:ℝ) < Nat.card (V.comap ψ) := by exact_mod_cast Nat.card_pos
  rw [← h1, ← h2]
  push_cast
  rw [log_mul hw.ne' hk.ne', log_mul hv.ne' hk.ne']
  ring
end
end Bounty.Regular82.Ent

namespace Bounty.Regular82.Residue
noncomputable section
open Finset Real Ent Pairing
open scoped Classical

/-- Una pieza con cap para el mapa conjunto lo es para cada proyección. -/
theorem CappedPiece.map {F G X : Type} [AddCommGroup F] [Fintype F] [AddCommGroup G] [Fintype G]
    [Fintype X] {f : X → F} {l : ℝ} {S : Finset X} (h : CappedPiece f l S) (q : F →+ G) :
    CappedPiece (fun x => q (f x)) l S := by
  obtain ⟨hS, H, a, φ, hφ, hc⟩ := h
  refine ⟨hS, H.map q, q a, fun x => q.addSubgroupMap H (φ x), ?_, ?_⟩
  · intro x hx
    change q (f x) = _
    rw [hφ x hx, map_add]
    rfl
  · have := hc.map_surj (q.addSubgroupMap H) (q.addSubgroupMap_surjective H)
    rw [push_comp] at this
    exact this

/-- Elegir una pieza con cap que sea buena para cuatro costos a la vez. -/
theorem pick {F X : Type} [AddCommGroup F] [Fintype F] [Fintype X]
    (f : X → F) (S : Finset X) (hS : S.Nonempty) {l a : ℝ} (hl : 0 ≤ l) (ha : 0 < a)
    (w : Fin 4 → X → ℝ) (hw : ∀ k x, 0 ≤ w k x) (hs : ∀ k, ∑ x ∈ S, w k x ≤ a * S.card) :
    ∃ P ⊆ S, CappedPiece f l P ∧ pieceSize F l S ≤ P.card ∧
      ∀ k, ∑ x ∈ P, w k x ≤ 9 * a * P.card := by
  by_contra hn
  push Not at hn
  have hsum := sum_over_pieces f S hl (show 0 ≤ 9 * a by positivity) (fun x => ∑ k, w k x)
    (fun x => sum_nonneg fun k _ => hw k x) (by
      intro P hP hc hz
      obtain ⟨k, hk⟩ := hn P hP hc hz
      refine hk.le.trans (sum_le_sum fun x _ => ?_)
      exact single_le_sum (f := fun k => w k x) (fun k _ => hw k x) (mem_univ k))
  rw [sum_comm] at hsum
  have h4 : ∑ k, ∑ x ∈ S, w k x ≤ 4 * (a * S.card) := by
    refine (sum_le_sum fun k _ => hs k).trans (le_of_eq ?_)
    simp
  have hp : 0 < a * S.card := mul_pos ha (by exact_mod_cast card_pos.mpr hS)
  linarith
end
end Bounty.Regular82.Residue

namespace Bounty.Regular82.Pool
noncomputable section
open Real
open scoped Classical
variable {V : Type} [Fintype V] {G : SimpleGraph V}

/-- Rango a lo sumo `r` escrito con exactamente `N` coordenadas. -/
theorem RankLE.pad {S T : Set V} {A : V → V → ZMod 2} {r : ℝ} (h : RankLE S T A r) {N : ℕ}
    (hN : ⌊r⌋₊ ≤ N) : ∃ f g : V → Fin N → ZMod 2,
      ∀ x ∈ S, ∀ y ∈ T, A x y = ∑ k, f x k * g y k := by
  obtain ⟨d, hd, f, g, hfg⟩ := h
  obtain ⟨e, rfl⟩ := Nat.exists_eq_add_of_le ((Nat.le_floor hd).trans hN)
  refine ⟨fun x => Fin.append (f x) 0, fun y => Fin.append (g y) 0, fun x hx y hy => ?_⟩
  rw [hfg x hx y hy, Fin.sum_univ_add]
  simp

/-- Costo simétrico de los seis pares. -/
def cost (G : SimpleGraph V) (A : Fin 4 → Fin 4 → V → V → ZMod 2) (i j : Fin 4) (x y : V) : ℝ :=
  if i < j then error G (A i j) x y else if j < i then error G (A j i) y x else 0

theorem cost_nonneg (A : Fin 4 → Fin 4 → V → V → ZMod 2) (i j : Fin 4) (x y : V) :
    0 ≤ cost G A i j x y := by
  unfold cost
  split_ifs
  · exact error_nonneg _ _ _ _
  · exact error_nonneg _ _ _ _
  · exact le_rfl

theorem cost_symm (A : Fin 4 → Fin 4 → V → V → ZMod 2) (i j : Fin 4) (x y : V) :
    cost G A i j x y = cost G A j i y x := by
  unfold cost
  rcases lt_trichotomy i j with h | h | h
  · simp [h, h.not_gt]
  · simp [h]
  · simp [h, h.not_gt]

/-- Los pares de una familia cuestan a lo sumo `a` en promedio. -/
def PairLE (G : SimpleGraph V) (A : Fin 4 → Fin 4 → V → V → ZMod 2) (Q : Fin 4 → Set V)
    (a : ℝ) : Prop :=
  ∀ i j, ∑ x ∈ (Q i).toFinset, ∑ y ∈ (Q j).toFinset, cost G A i j x y ≤
    a * (Q i).ncard * (Q j).ncard

/-- Recorte simultáneo: todas las filas y columnas de los seis pares. -/
theorem trim_all {A : Fin 4 → Fin 4 → V → V → ZMod 2} {Q : Fin 4 → Set V} {a : ℝ}
    (h : PairLE G A Q a) (ha : 0 < a) (hQ : ∀ i, 0 < ((Q i).ncard : ℝ)) :
    ∃ X : Fin 4 → Set V, (∀ i, X i ⊆ Q i) ∧ (∀ i, ((Q i).ncard : ℝ) ≤ 2 * (X i).ncard) ∧
      ∀ i j, i < j → RowLE G (X i) (X j) (A i j) (16 * a) ∧
        ColLE G (X i) (X j) (A i j) (16 * a) := by
  let f i j x := ∑ y ∈ (Q j).toFinset, cost G A i j x y
  let B i j := {x | x ∈ Q i ∧ 8 * a * (Q j).ncard < f i j x}
  have hB : ∀ i j, ((B i j).ncard : ℝ) ≤ 1/8 * (Q i).ncard := by
    intro i j
    apply small_bad (Q i) (f i j) (fun x => Finset.sum_nonneg fun y _ => cost_nonneg A i j x y)
      (mul_pos (by positivity) (hQ j))
    exact (h i j).trans (le_of_eq (by ring))
  obtain ⟨X, hXd⟩ : ∃ X : Fin 4 → Set V, ∀ i, X i = Q i \ ⋃ j, B i j := ⟨_, fun _ => rfl⟩
  have hX : ∀ i, X i ⊆ Q i := fun i => (hXd i).symm ▸ Set.sdiff_subset
  have hs : ∀ i, ((Q i).ncard : ℝ) ≤ 2 * (X i).ncard := by
    intro i
    have hu : ((⋃ j, B i j).ncard : ℝ) ≤ 1/2 * (Q i).ncard := by
      calc
        _ ≤ ∑ j, ((B i j).ncard : ℝ) := by exact_mod_cast Set.ncard_iUnion_le_of_fintype (B i)
        _ ≤ ∑ _j : Fin 4, 1/8 * ((Q i).ncard : ℝ) := Finset.sum_le_sum fun j _ => hB i j
        _ = _ := by simp; ring
    have := sdiff_size (Q i) (⋃ j, B i j)
    rw [hXd]
    linarith
  have hrow : ∀ i j, ∀ x ∈ X i, ∑ y ∈ (X j).toFinset, cost G A i j x y ≤
      16 * a * (X j).ncard := by
    intro i j x hx
    rw [hXd] at hx
    have h1 : f i j x ≤ 8 * a * (Q j).ncard :=
      le_of_not_gt fun hh => hx.2 (Set.mem_iUnion.mpr ⟨j, hx.1, hh⟩)
    calc
      _ ≤ f i j x := Finset.sum_le_sum_of_subset_of_nonneg
        (Set.toFinset_subset_toFinset.mpr (hX j)) (fun y _ _ => cost_nonneg A i j x y)
      _ ≤ 8 * a * (2 * (X j).ncard) := h1.trans (by gcongr; exact hs j)
      _ = _ := by ring
  refine ⟨X, hX, hs, fun i j hij => ⟨?_, ?_⟩⟩
  · intro x hx
    refine le_trans (le_of_eq (Finset.sum_congr rfl fun y _ => ?_)) (hrow i j x hx)
    simp [cost, hij]
  · intro y hy
    refine le_trans (le_of_eq (Finset.sum_congr rfl fun x _ => ?_)) (hrow j i y hy)
    simp [cost, hij, hij.not_gt]

/-- Perder un factor 2 en cada lado cuesta un factor 2 en la norma. -/
theorem norm_half {S T X Y : Set V} {K : V → V → ℝ} {ε : ℝ} (h : NormLE S T K ε) (hε : 0 ≤ ε)
    (hX : X ⊆ S) (hY : Y ⊆ T) (hx : (S.ncard : ℝ) ≤ 2 * X.ncard)
    (hy : (T.ncard : ℝ) ≤ 2 * Y.ncard) : NormLE X Y K (2 * ε) := by
  apply h.restrict hX hY
  calc
    _ ≤ ε * √((2 * X.ncard) * (2 * Y.ncard)) := by gcongr
    _ = ε * (2 * √(X.ncard * (Y.ncard : ℝ))) := by
      rw [show (2 * (X.ncard : ℝ)) * (2 * Y.ncard) = 2^2 * (X.ncard * (Y.ncard : ℝ)) by ring,
        Real.sqrt_mul (by norm_num), Real.sqrt_sq (by norm_num)]
    _ = _ := by ring
end
end Bounty.Regular82.Pool

namespace Bounty.Regular82.Pool
noncomputable section
open Real
open scoped Classical
variable {V : Type} [Fintype V] {G : SimpleGraph V}

theorem cost_self (A : Fin 4 → Fin 4 → V → V → ZMod 2) (i : Fin 4) (x y : V) :
    cost G A i i x y = 0 := by simp [cost]

/-- Un paso: cambiar sólo el bloque `i₀` por una pieza con cap. -/
theorem refine_step {A : Fin 4 → Fin 4 → V → V → ZMod 2} {F : Type} [AddCommGroup F] [Fintype F]
    (c : V → F) {P : Fin 4 → Set V} {a l : ℝ} (hl : 0 ≤ l) (ha : 0 < a)
    (h : PairLE G A P a) (hP : ∀ i, 0 < ((P i).ncard : ℝ)) (i₀ : Fin 4) :
    ∃ R : Set V, R ⊆ P i₀ ∧ Residue.CappedPiece c l R.toFinset ∧ 0 < (R.ncard : ℝ) ∧
      ((P i₀).ncard : ℝ) / 2 * exp (-(l * log (Nat.card F))) ≤ R.ncard ∧
      PairLE G A (Function.update P i₀ R) (9 * a) := by
  have hne : (P i₀).toFinset.Nonempty := by
    rw [Set.toFinset_nonempty]
    exact Set.nonempty_of_ncard_ne_zero (by exact_mod_cast (hP i₀).ne')
  obtain ⟨R, hR, hc, hz, hw⟩ := Residue.pick c (P i₀).toFinset hne hl ha
    (fun k x => (∑ y ∈ (P k).toFinset, cost G A i₀ k x y) / (P k).ncard)
    (fun k x => div_nonneg (Finset.sum_nonneg fun y _ => cost_nonneg A i₀ k x y) (hP k).le)
    (by
      intro k
      rw [← Finset.sum_div, div_le_iff₀ (hP k), ← Set.ncard_eq_toFinset_card']
      exact h i₀ k)
  have hrow : ∀ k, ∑ x ∈ R, ∑ y ∈ (P k).toFinset, cost G A i₀ k x y ≤
      9 * a * R.card * (P k).ncard := by
    intro k
    have := hw k
    rwa [← Finset.sum_div, div_le_iff₀ (hP k)] at this
  have hR0 : 0 < (R.card : ℝ) := by exact_mod_cast hc.1.card_pos
  refine ⟨(R : Set V), ?_, by simpa using hc, by simpa using hR0, ?_, ?_⟩
  · intro x hx
    exact Set.mem_toFinset.mp (hR hx)
  · rw [Residue.pieceSize, ← Set.ncard_eq_toFinset_card'] at hz
    simpa using hz
  intro i j
  by_cases hi : i = i₀
  · subst hi
    by_cases hj : j = i
    · subst hj
      simp only [cost_self, Finset.sum_const_zero]
      positivity
    · rw [Function.update_self, Function.update_of_ne hj]
      simpa using hrow j
  · by_cases hj : j = i₀
    · subst hj
      rw [Function.update_self, Function.update_of_ne hi, Finset.sum_comm]
      simp only [cost_symm A i j, Finset.toFinset_coe, Set.ncard_coe_finset]
      exact (hrow i).trans (le_of_eq (by ring))
    · rw [Function.update_of_ne hi, Function.update_of_ne hj]
      refine (h i j).trans ?_
      have : 0 ≤ a * (P i).ncard * (P j).ncard := by positivity
      linarith

/-- Los cuatro bloques a la vez, con el mismo `l`. -/
theorem refine_all {A : Fin 4 → Fin 4 → V → V → ZMod 2} {F : Type} [AddCommGroup F] [Fintype F]
    (c : Fin 4 → V → F) {Q : Fin 4 → Set V} {a l : ℝ} (hl : 0 ≤ l) (ha : 0 < a)
    (h : PairLE G A Q a) (hQ : ∀ i, 0 < ((Q i).ncard : ℝ)) :
    ∃ P : Fin 4 → Set V, (∀ i, P i ⊆ Q i) ∧
      (∀ i, Residue.CappedPiece (c i) l (P i).toFinset) ∧ (∀ i, 0 < ((P i).ncard : ℝ)) ∧
      (∀ i, ((Q i).ncard : ℝ) / 2 * exp (-(l * log (Nat.card F))) ≤ (P i).ncard) ∧
      PairLE G A P (9^4 * a) := by
  have main : ∀ s : ℕ, s ≤ 4 → ∃ P : Fin 4 → Set V, (∀ i, P i ⊆ Q i) ∧
      (∀ i, 0 < ((P i).ncard : ℝ)) ∧ (∀ i : Fin 4, s ≤ i.val → P i = Q i) ∧
      (∀ i : Fin 4, i.val < s → Residue.CappedPiece (c i) l (P i).toFinset ∧
        ((Q i).ncard : ℝ) / 2 * exp (-(l * log (Nat.card F))) ≤ (P i).ncard) ∧
      PairLE G A P (9^s * a) := by
    intro s
    induction s with
    | zero =>
      intro _
      exact ⟨Q, fun _ => Set.Subset.rfl, hQ, fun _ _ => rfl, fun i hi => absurd hi (by omega),
        by simpa using h⟩
    | succ s ih =>
      intro hs
      obtain ⟨P, h1, h2, h3, h4, h5⟩ := ih (by omega)
      let i₀ : Fin 4 := ⟨s, by omega⟩
      obtain ⟨R, hR, hc, h0, hz, hp⟩ := refine_step (c i₀) hl (by positivity) h5 h2 i₀
      have he : P i₀ = Q i₀ := h3 i₀ le_rfl
      refine ⟨Function.update P i₀ R, ?_, ?_, ?_, ?_, ?_⟩
      · intro i
        by_cases hi : i = i₀
        · subst hi; rw [Function.update_self]; exact hR.trans (h1 _)
        · rw [Function.update_of_ne hi]; exact h1 i
      · intro i
        by_cases hi : i = i₀
        · subst hi; rw [Function.update_self]; exact h0
        · rw [Function.update_of_ne hi]; exact h2 i
      · intro i hi
        have : i ≠ i₀ := fun e => by rw [e] at hi; simp [i₀] at hi
        rw [Function.update_of_ne this]
        exact h3 i (by omega)
      · intro i hi
        by_cases hi' : i = i₀
        · subst hi'
          simp only [Function.update_self]
          rw [← he]
          exact ⟨hc, hz⟩
        · simp only [Function.update_of_ne hi']
          have : i.val ≠ s := fun e => hi' (Fin.ext e)
          exact h4 i (by omega)
      · rw [pow_succ, show (9:ℝ)^s * 9 * a = 9 * (9^s * a) by ring]
        exact hp
  obtain ⟨P, h1, h2, -, h4, h5⟩ := main 4 le_rfl
  exact ⟨P, h1, fun i => (h4 i i.isLt).1, h2, fun i => (h4 i i.isLt).2, h5⟩
end
end Bounty.Regular82.Pool

namespace Bounty.Regular82.Pool
noncomputable section
open Real Filter
open scoped Classical

/-- Parámetro de cap, común a los cuatro bloques. -/
def capL (σ D : ℝ) : ℝ := min 1 (σ/4096 / (4 * D * log 2))
/-- Profundidad, una sola. -/
def depth (H σ D : ℝ) : ℕ := 2 * ⌈(13*H+1) * log (4 / capL σ D)⌉₊
/-- El `ξ` explícito: una exponencial en `D/σ`. -/
def xi (H σ D : ℝ) : ℝ := 1 / (128 * (2:ℝ) ^ (2 * depth H σ D))

theorem xi_pos (H σ D : ℝ) : 0 < xi H σ D := by unfold xi; positivity

variable {C ρ σ M H : ℝ}

/-- `1/ξ` es un polinomio en `D/σ`, de grado que depende sólo de `H`. -/
theorem xi_inv_le (hH : 1 ≤ H) (hσ : 0 < σ) {D : ℝ} (hD : 0 < D) :
    (xi H σ D)⁻¹ ≤ 2048 * (4 * (1 + 16384 * log 2 * (D / σ))) ^ ((13*H+1) * log 16) := by
  have h2 := Real.log_pos (show (1:ℝ) < 2 by norm_num)
  have h16 := Real.log_pos (show (1:ℝ) < 16 by norm_num)
  have hq : 0 < σ/4096 / (4 * D * log 2) := by positivity
  have hl : 0 < capL σ D := by unfold capL; positivity
  have hl1 : capL σ D ≤ 1 := min_le_left _ _
  have hi : 1 / capL σ D ≤ 1 + 16384 * log 2 * (D / σ) := by
    have e : 1 / (σ/4096 / (4 * D * log 2)) = 16384 * log 2 * (D / σ) := by
      field_simp
      ring
    have hp : 0 < 16384 * log 2 * (D / σ) := by positivity
    unfold capL
    rcases min_cases (1:ℝ) (σ/4096 / (4 * D * log 2)) with ⟨h, -⟩ | ⟨h, -⟩
    · rw [h]; linarith
    · rw [h, e]; linarith
  have hy : 1 ≤ 4 / capL σ D := by rw [le_div_iff₀ hl]; linarith
  have hy0 : 0 < 4 / capL σ D := by positivity
  set k := ⌈(13*H+1) * log (4 / capL σ D)⌉₊ with hk
  have hn : (k : ℝ) ≤ (13*H+1) * log (4 / capL σ D) + 1 :=
    (Nat.ceil_lt_add_one (mul_nonneg (by linarith) (log_nonneg hy))).le
  have e : (xi H σ D)⁻¹ = 128 * exp (log 16 * k) := by
    unfold xi depth
    rw [one_div, inv_inv, ← hk, ← mul_assoc, pow_mul, mul_comm (log 16), exp_nat_mul,
      exp_log (by norm_num)]
    norm_num
  rw [e]
  have h := exp_le_exp.mpr (mul_le_mul_of_nonneg_left hn h16.le)
  rw [show log 16 * ((13*H+1) * log (4 / capL σ D) + 1) =
    log (4 / capL σ D) * ((13*H+1) * log 16) + log 16 by ring, exp_add,
    exp_log (show (0:ℝ) < 16 by norm_num), ← rpow_def_of_pos hy0] at h
  have h3 : (4 / capL σ D) ^ ((13*H+1) * log 16) ≤
      (4 * (1 + 16384 * log 2 * (D / σ))) ^ ((13*H+1) * log 16) := by
    apply rpow_le_rpow hy0.le _ (mul_nonneg (by linarith) h16.le)
    rw [show 4 / capL σ D = 4 * (1 / capL σ D) by ring]
    linarith
  linarith only [h, h3]

/-- Partición con densidad y rango constantes en cada `W` ancho. -/
theorem const_split (split : SplitLemma) (hC : 0 < C) (hρ : 0 < ρ) (hρ' : ρ < 1/4)
    (hσ : 0 < σ) (hσ' : σ < 1/4) (hM : 0 < M) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ n : ℕ in atTop, ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V),
      Context G R n C ρ σ → ∀ W ⊆ R, wide n σ ≤ W.ncard →
        HasSplit G W (power n (σ/16384)) (D * log n) (err n M ^ 3 / 2000) := by
  have ht : 0 < σ/2048 := by positivity
  obtain ⟨D, hD, hsp⟩ := local_splits (τ := fun _ => σ/2048) split hC hρ hρ' hσ hσ'
    (show 0 < M+2 by positivity) (Or.inl ⟨σ/2048, ht, by linarith, fun _ => rfl⟩)
  have hd : 0 < D * (1 + log (1 / (σ/2048))) := by
    have h := Real.log_nonneg (show 1 ≤ 1 / (σ/2048) by rw [le_div_iff₀ ht]; linarith)
    positivity
  refine ⟨_, hd, ?_⟩
  filter_upwards [hsp, error_window hσ' hM,
    power_cost (show 0 < σ/16384 by positivity) (show (0:ℝ) < 6 by norm_num),
    (wide_lim hσ').eventually (eventually_ge_atTop 4)] with n h₁ h₃ h₄ h₅
  intro V _ G R hR W hw hW
  have hwn : W.ncard ≤ n := hR.size ▸ Set.ncard_le_ncard hw
  have hw' : 4 ≤ (W.ncard : ℝ) := h₅.trans hW
  have h₆ := side_compare (κ := σ/16384/2) (d := σ/2048/64) hw' hwn (by positivity)
    (by linarith) (by linarith)
  have h₇ := side_compare (κ := σ/16384/2) (d := σ/2048/16) hw' hwn (by positivity)
    (by linarith) (by linarith)
  have hc := mul_le_mul_of_nonneg_right h₄ (show 0 ≤ (W.ncard : ℝ) by positivity)
  rw [mul_assoc] at hc
  refine ⟨_, _, h₆.1, h₇.1, hc.trans h₆.2, hc.trans h₇.2, ?_⟩
  obtain ⟨X, Y, hX, hY, hx, hy, A, hr, hE⟩ :=
    h₁ G R hR.size hR.rich hR.bound W hw (by rw [hR.size]; exact hW)
  refine ⟨X, Y, hX, hY, hx, hy, A, hr.mono (mul_le_mul_of_nonneg_left
    (Real.log_le_log (by linarith) (by exact_mod_cast hwn)) hd.le), ?_⟩
  have := (h₃ W.ncard hW).1
  exact le_trans hE (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
    (show err W.ncard (M+2) ≤ err n M ^ 3 / 2000 by linarith) (by positivity)) (by positivity))

theorem log_card_four (N : ℕ) :
    log (Nat.card (Fin 4 → Fin N → ZMod 2)) = 4 * N * log 2 := by
  simp [Nat.card_eq_fintype_card, ZMod.card, Real.log_pow]
  ring

/-- Los cuatro bloques con un solo `ξ`. Reemplaza a `get_smalls`. -/
theorem four_at_once (split : SplitLemma) (hg : Ent.GGMT 2 H) (hH : 1 ≤ H)
    (hC : 0 < C) (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4) (hM : 0 < M) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ n : ℕ in atTop, ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V),
      Context G R n C ρ σ →
      Four G R ((n:ℝ)^(1 - σ/1024)) (D * log n) (power n (xi H σ D)) (err n M) := by
  obtain ⟨D, hD, hsplit⟩ := const_split split hC hρ hρ' hσ hσ' hM
  refine ⟨D, hD, ?_⟩
  have h2 := Real.log_pos (show (1:ℝ) < 2 by norm_num)
  have hl : 0 < capL σ D := by unfold capL; positivity
  have hl' : capL σ D ≤ 1 := min_le_left _ _
  have hlc : capL σ D * (4 * D * log 2) ≤ σ/4096 :=
    (le_div_iff₀ (by positivity)).mp (min_le_right _ _)
  have hj : Ent.Deep H (capL σ D) (depth H σ D) := by
    refine ⟨⌈(13*H+1) * log (4 / capL σ D)⌉₊, rfl, ?_⟩
    rw [← log_le_iff_le_exp (by positivity), le_div_iff₀ (by linarith), mul_comm]
    exact Nat.le_ceil _
  have hr : 0 < 2 * xi H σ D := by have := xi_pos H σ D; positivity
  filter_upwards [hsplit, piece_dichotomy_fast hρ hσ hσ' hg hH, eventually_gt_atTop (1:ℕ),
    power_cost (show 0 < σ/1024 by positivity) (show (0:ℝ) < 4 by norm_num),
    power_cost hr (show (0:ℝ) < 6 by norm_num),
    (err_vanishes hM).eventually (gt_mem_nhds hρ),
    (err_vanishes hM).eventually (gt_mem_nhds (show (0:ℝ) < 1/1000 by norm_num))]
    with n hsp hdich hn hcost hrate he₁ he₂
  intro V _ G R hR
  have hn0 : (0:ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have hlog : 0 < log (n:ℝ) := Real.log_pos (by exact_mod_cast hn)
  have he := err_pos n M
  change err n M < ρ at he₁
  change err n M < 1/1000 at he₂
  -- cuatro conjuntos, rango bajo, error chico, sin norma
  have hpow : power n (σ/16384) ^ 4 = power n (σ/4096) := by
    unfold power
    rw [← Real.exp_nat_mul]
    congr 1
    push_cast
    ring
  have hfam := iter_classes (m := 4) (power_pos n (σ/16384))
    (power_le_one hn (by positivity)) (show 0 < err n M ^ 3 / 2000 by positivity)
    (fun W hW hs => hsp G R hR W hW hs) Set.Subset.rfl (by
      rw [hpow, hR.size, power_mul_card hn]
      exact Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast hn.le) (by linarith))
  rw [hpow, hR.size] at hfam
  obtain ⟨Q, hQ, hsQ, hdQ, hpQ⟩ := hfam
  have hQ0 : ∀ i, 0 < ((Q i).ncard : ℝ) := fun i =>
    lt_of_lt_of_le (mul_pos (power_pos _ _) hn0) (hsQ i)
  have hA' : ∀ i j, ∃ A : V → V → ZMod 2, i < j →
      RankLE (Q i) (Q j) A (D * log n) ∧ MeanLE G (Q i) (Q j) A (18 * (err n M ^ 3 / 2000)) := by
    intro i j
    by_cases h : i < j
    · obtain ⟨A, hA⟩ := hpQ i j h
      exact ⟨A, fun _ => hA⟩
    · exact ⟨0, fun h' => absurd h' h⟩
  choose A hA using hA'
  let N := ⌊D * log n⌋₊
  have hfg : ∀ i j, ∃ f g : V → Fin N → ZMod 2, i < j →
      ∀ x ∈ Q i, ∀ y ∈ Q j, A i j x y = ∑ k, f x k * g y k := by
    intro i j
    by_cases h : i < j
    · obtain ⟨f, g, h'⟩ := (hA i j h).1.pad (N := N) le_rfl
      exact ⟨f, g, fun _ => h'⟩
    · exact ⟨0, 0, fun h' => absurd h' h⟩
  choose f g hfg using hfg
  -- el mapa conjunto de cada bloque
  let c : Fin 4 → V → (Fin 4 → Fin N → ZMod 2) := fun i x j => if i < j then f i j x else g j i x
  have hpair : PairLE G A Q (18 * (err n M ^ 3 / 2000)) := by
    intro i j
    rcases lt_trichotomy i j with h | h | h
    · have := (hA i j h).2
      unfold MeanLE at this
      simpa [cost, h] using this
    · subst h
      simp only [cost_self, Finset.sum_const_zero]
      positivity
    · have := (hA j i h).2
      unfold MeanLE at this
      rw [Finset.sum_comm] at this
      simp only [cost, h, h.not_gt, ite_true, ite_false]
      exact this.trans (le_of_eq (by ring))
  obtain ⟨P, hPQ, hcap, hP0, hsP, hpP⟩ := refine_all c hl.le (by positivity) hpair hQ0
  have hsize : ∀ i, 2 * (n:ℝ)^(1 - σ/1024) ≤ (P i).ncard := by
    intro i
    refine le_trans ?_ (hsP i)
    have h1 : power n (σ/4096) ≤ exp (-(capL σ D * log (Nat.card (Fin 4 → Fin N → ZMod 2)))) := by
      rw [log_card_four, power, Real.exp_le_exp, neg_mul, neg_le_neg_iff]
      have hN : (N:ℝ) ≤ D * log n := Nat.floor_le (by positivity)
      calc
        _ ≤ capL σ D * (4 * (D * log n) * log 2) := by gcongr
        _ = capL σ D * (4 * D * log 2) * log n := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_right hlc hlog.le
    calc
      _ = (4 * power n (σ/1024)) * n / 2 := by rw [← power_mul_card hn]; ring
      _ ≤ power n (σ/1024/2) * n / 2 := by gcongr
      _ = (power n (σ/4096) * n) / 2 * power n (σ/4096) := by
        rw [show σ/1024/2 = σ/4096 + σ/4096 by ring, power_add]; ring
      _ ≤ _ := by
        have := hsQ i
        have hp := power_pos n (σ/4096)
        gcongr
  have hbig : ∀ i, (n:ℝ)^(1 - σ/4) ≤ (P i).ncard := by
    intro i
    refine le_trans ?_ (hsize i)
    have h1 : (n:ℝ)^(1 - σ/4) ≤ (n:ℝ)^(1 - σ/1024) :=
      Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast hn.le) (by linarith)
    linarith [Real.rpow_nonneg hn0.le (1 - σ/1024)]
  have he3 : err n M ^ 3 ≤ err n M / 1000000 := by
    have : err n M ^ 2 ≤ (1/1000)^2 := by gcongr
    nlinarith
  -- la dicotomía se aplica a los seis pares con la misma profundidad
  have hnorm : ∀ i j, i < j → NormLE (P i) (P j) (sign (A i j))
      (Pairing.opRate (log n / 4) (depth H σ D)) := by
    intro i j hij
    have hci := (hcap i).map (Pi.evalAddMonoidHom (fun _ => Fin N → ZMod 2) j)
    have hcj := (hcap j).map (Pi.evalAddMonoidHom (fun _ => Fin N → ZMod 2) i)
    rcases hdich (A := A i j) hR.size hR.rich ((hPQ i).trans (hQ i)) ((hPQ j).trans (hQ j))
      (hbig i) (hbig j) hl hl' hj (by
        intro x hx y hy
        have := hfg i j hij x (hPQ i hx) y (hPQ j hy)
        simpa [c, hij, hij.not_gt] using this) hci hcj with h | h
    · exfalso
      have h1 := hpP i j
      simp only [cost, hij, ite_true] at h1
      have h3 := h.trans h1
      have hp := mul_pos (hP0 i) (hP0 j)
      have h4 : ρ/4 ≤ 9^4 * (18 * (err n M ^ 3 / 2000)) := by
        apply le_of_mul_le_mul_right _ hp
        linarith
      linarith
    · exact h
  obtain ⟨X, hXP, hsX, hX⟩ := trim_all hpP (by positivity) hP0
  refine ⟨X, fun i => (hXP i).trans ((hPQ i).trans (hQ i)), ?_, ?_, ?_⟩
  · intro i
    linarith [hsize i, hsX i]
  · intro i j hij
    exact (hdQ hij).mono ((hXP i).trans (hPQ i)) ((hXP j).trans (hPQ j))
  · intro i j hij
    have hle : 16 * (9^4 * (18 * (err n M ^ 3 / 2000))) ≤ err n M := by linarith
    refine ⟨A i j, (hA i j hij).1.restrict ((hXP i).trans (hPQ i)) ((hXP j).trans (hPQ j)),
      ?_, ?_, ?_⟩
    · refine (norm_half (hnorm i j hij) (by unfold Pairing.opRate; positivity) (hXP i) (hXP j)
        (hsX i) (hsX j)).mono ?_
      have e1 : 2 * Pairing.opRate (log n / 4) (depth H σ D) = 6 * power n (2 * xi H σ D) := by
        unfold Pairing.opRate power xi
        rw [← mul_assoc]
        congr 1
        · norm_num
        · congr 1
          field_simp
          ring
      rw [e1]
      refine hrate.trans (le_of_eq ?_)
      congr 1
      ring
    · intro x hx
      exact ((hX i j hij).1 x hx).trans (mul_le_mul_of_nonneg_right hle (by positivity))
    · intro y hy
      exact ((hX i j hij).2 y hy).trans (mul_le_mul_of_nonneg_right hle (by positivity))

/-- `PoolLemma` con `ξ` explícito. -/
theorem pool_explicit (split : SplitLemma) (hg : Ent.GGMT 2 H) (hH : 1 ≤ H) :
    ∀ C ρ σ M B : ℝ, 0 < C → 0 < ρ → ρ < 1/4 → 0 < σ → σ < 1/4 → 0 < M → 0 < B →
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ n : ℕ in atTop,
      ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V), R.ncard = n →
      Rich.IsRich G R ρ σ →
      (∀ S ⊆ R, Regular G S → (S.ncard : ℝ) ≤ C * log R.ncard) →
      Conclusion G R σ D (xi H σ D) M B (exp (-(log n / log (log n)))) := by
  intro C ρ σ M B hC hρ hρ' hσ hσ' hM hB
  obtain ⟨D, hD, h4⟩ := four_at_once split hg hH hC hρ hρ' hσ hσ' hM
  refine ⟨D, hD, ?_⟩
  filter_upwards [h4, get_ordinary split (reassembly_of_ggmt hg hH) hC hρ hρ' hσ hσ' hM hB]
    with n hfour hord
  intro V _ G R hR hr hb
  have hctx : Context G R n C ρ σ := ⟨hR, hr, hb⟩
  constructor
  · rw [hR]
    exact hfour G R hctx
  · rw [hR]
    exact hord G R hctx

/-- El enunciado original, sin `get_smalls` ni `Extraction`. -/
theorem pool_lemma_flat (split : SplitLemma) (hg : Ent.GGMT 2 H) (hH : 1 ≤ H) : PoolLemma := by
  intro C ρ σ M B hC hρ hρ' hσ hσ' hM hB
  obtain ⟨D, hD, h⟩ := pool_explicit split hg hH C ρ σ M B hC hρ hρ' hσ hσ' hM hB
  exact ⟨D, xi H σ D, hD, xi_pos _ _ _, h⟩
end
end Bounty.Regular82.Pool
/-- Control de encaje: el teorema final, pasando por `pool_lemma_flat`. -/
theorem target_flat_fast : Filter.Tendsto (fun n : ℕ => (Erdos82.F n : ℝ) / Real.log n)
    Filter.atTop Filter.atTop := by
  open Bounty.Regular82 in
  obtain ⟨H, hH, hg⟩ := Marton.exists_ggmt (m := 2) le_rfl
  exact conditional_limit
    (Pool.pool_lemma_flat (Update.split_of_trials Update.direct_trials) hg hH)
    (construct_sample_fast hg hH)
#print axioms Bounty.Regular82.Pool.pool_explicit
#print axioms Bounty.Regular82.Pool.xi_inv_le
#print axioms target_flat_fast
#print axioms Bounty.Regular82.ScaleCB.choose_fast
#print axioms Bounty.Regular82.Ent.cap_energy_fast
