import Conjectures.Erdos.P82.Part004
namespace Gate17
open Bounty.Regular82 Bounty.Regular82.Bank Bounty.Regular82.Assembly Bounty.Regular82.Selection Finset
open scoped Classical
noncomputable section
variable {V S X Y Ω J : Type} [Fintype V] [Fintype S] [Fintype X] [Fintype Y]
  [Fintype Ω] [Fintype J] {q : ℕ}

theorem deficit_le (D : Design q S) (f : S → State) (o : X → Bool) (w : Y → Word q)
    (z : Y → ℤ) (d : ℤ) (h : Correct D f o w z d) (y : Y) : z y ≤ Fintype.card S := by
  have h1 := h.1 y
  have h2 : ∑ p : Pair S, D.hit (w y) (Bank.lift f p) ≤ ∑ _p : Pair S, (1:ℤ) :=
    sum_le_sum fun p _ => (D.hit_binary _ _).2
  rw [h1] at h2
  simp [Pair, Fintype.card_prod] at h2
  linarith

theorem radius_le {G : SimpleGraph V} {D : Design q S} {x : X → V} {y : Y → V}
    {a : Vertex S → V} {o : X → Bool} {w : Y → Word q} {d m : ℕ} {U : ℤ} {R : ℝ}
    (h : Ready G D x y a o w d m U R) (hc : CanCorrect D m (Fintype.card Y))
    (ht : 2 ≤ Fintype.card Y) :
    R^2 < 8 * ((Fintype.card S : ℝ) + 1)^2 := by
  by_contra hcon
  push Not at hcon
  obtain ⟨u, v, huv⟩ := Fintype.exists_pair_of_one_lt_card (α := Y) (by omega)
  let s : ℤ := Fintype.card S + 1
  let z : Y → ℤ := fun i => if i = u then s else if i = v then -s else 0
  have hz : ∑ i, z i = 0 := by
    have : ∀ i, z i = (if i = u then s else 0) + (if i = v then -s else 0) := by
      intro i; by_cases h1 : i = u
      · subst h1; simp [z, huv]
      · simp [z, h1]
    simp [this, sum_add_distrib]
  have hz2 : ∑ i, ((z i : ℝ))^2 = 2 * (s:ℝ)^2 := by
    have : ∀ i, ((z i : ℝ))^2 =
        (if i = u then (s:ℝ)^2 else 0) + (if i = v then (s:ℝ)^2 else 0) := by
      intro i; by_cases h1 : i = u
      · subst h1; simp [z, huv]
      · by_cases h2 : i = v
        · subst h2; simp [z, h1]
        · simp [z, h1, h2]
    simp only [this, sum_add_distrib]
    simp; ring
  have hzr : (∑ i, (z i : ℝ)) = 0 := by exact_mod_cast hz
  have hcen : Centered z R := by
    unfold Centered
    simp only [hzr, zero_div, sub_zero, abs_zero]
    refine ⟨by positivity, ?_⟩
    rw [hz2]
    have : (s:ℝ) = (Fintype.card S : ℝ) + 1 := by simp [s]
    rw [this]; nlinarith
  obtain ⟨f, hf⟩ := hc o w z d U R rfl h.equi h.center h.round h.bal h.small hcen h.radius
    (by rw [hz]; exact Even.zero)
  have := deficit_le D f o w z d hf u
  simp [z, s] at this

/-- Cota producto: sale de `Sample.cost` y de `CanCorrect`, sin usar `rowbound`. -/
theorem product_bound {G : SimpleGraph V} {D : Design q S}
    {x : X → V} {y : Ω → Y → V} {a : Vertex S → V} {o : X → Bool} {w : Y → Word q}
    {μ ν : Law Ω} {B : Ω → Y → X → ℝ} {E : J → Ω → Prop} {F : X → Y → Ω → Prop}
    {d m : ℕ} {U : ℤ} {R p ε α β H δ : ℝ}
    (s : Sample G D x y a o w μ ν B E F d m U R p ε α β H δ)
    (hc : CanCorrect D m (Fintype.card Y)) [Nonempty X] :
    (Fintype.card X : ℝ) * Fintype.card Y < ((Fintype.card S : ℝ) + 1)^2 := by
  obtain ⟨ω, hω⟩ := to_ready s
  have j₀ : X := Classical.arbitrary X
  have hδ : 0 ≤ δ := (abs_nonneg _).trans (s.xclose j₀)
  have ht : 2 ≤ Fintype.card Y := by
    have := s.window
    have : (2:ℝ) ≤ Fintype.card Y := by linarith
    exact_mod_cast this
  have hr := radius_le hω hc ht
  have prob0 : ∀ E : Ω → Prop, 0 ≤ μ.prob E := by
    intro E; unfold Law.prob Law.mean
    exact sum_nonneg fun i _ => mul_nonneg (μ.nonneg i) (by beta_reduce; split <;> norm_num)
  have hα : 0 ≤ α := (sum_nonneg fun u _ => prob0 (E u)).trans s.rare
  have hβ : 0 ≤ β := (sum_nonneg fun i _ => prob0 (F j₀ i)).trans (s.edits j₀)
  have hH : 0 ≤ H := by
    refine le_trans ?_ s.init
    unfold Law.mean Moment.intErr
    exact sum_nonneg fun i _ => mul_nonneg (μ.nonneg i) (sum_nonneg fun _ _ => sq_nonneg _)
  have he := s.err
  have hcost := s.cost
  unfold Moment.cost at hcost
  have hR2 : 0 < (R/2)^2 := by have := s.pos; positivity
  generalize hk' : (Fintype.card X : ℝ) = k at *
  generalize ht' : (Fintype.card Y : ℝ) = t at *
  have hk : 0 ≤ k := by rw [← hk']; positivity
  have ht0 : 0 ≤ t := by rw [← ht']; positivity
  have h1 : (2 * ((H + t^3 * (3 * ε)) + t * (k + k^2 * (3 * ε)))) / (R/2)^2 < 1 := by
    have : 0 ≤ (α + (Fintype.card J : ℝ) * ε) + k * (2 * β + t * ε) := by positivity
    linarith
  rw [div_lt_one hR2] at h1
  have h3 : 0 ≤ t^3 * (3 * ε) := by positivity
  have h4 : 0 ≤ t * (k^2 * (3 * ε)) := by positivity
  nlinarith

/-- `rowbound` se puede cambiar por una cota sobre la SUMA de las demandas centradas. -/
theorem avg_deficit_le_sum {I J : Type} [Fintype I] [Fintype J] [DecidableEq I]
    (hI : 0 < Fintype.card I) {d : ℝ}
    (A : I → I → ℝ) (B : I → J → ℝ) (h : J → ℝ)
    (hA : ∀ i l, A i l ∈ Set.Icc 0 1) (he : ∀ j, ∑ i, B i j = h j)
    (hd : |d - ((Fintype.card J : ℝ) + Fintype.card I)/2| ≤ 1)
    (hc : |∑ j, (h j - (Fintype.card I : ℝ)/2)| ≤ (Fintype.card I : ℝ)^2) :
    |Moment.avg (Moment.deficit d A B)| ≤ 4 * (Fintype.card I : ℝ) := by
  have ht : (0 : ℝ) < Fintype.card I := by positivity
  have h1 : (1 : ℝ) ≤ Fintype.card I := by exact_mod_cast hI
  have ident : Moment.target h (Fintype.card I) - (Fintype.card J : ℝ)/2 =
      (∑ j, (h j - (Fintype.card I : ℝ)/2)) / Fintype.card I := by
    rw [Moment.target, ← sum_div, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul]
    field_simp
  have hh : |Moment.target h (Fintype.card I) - (Fintype.card J : ℝ)/2| ≤ Fintype.card I := by
    rw [ident, abs_div, abs_of_pos ht, div_le_iff₀ ht, ← sq]; exact hc
  obtain ⟨hl,hu⟩ := Moment.avg_internal_bounds A hA
  rw [Moment.avg_deficit_eq hI d A B h he, abs_le]
  rw [abs_le] at hd hh
  constructor <;> linarith

abbrev XX (a : ℕ) := Bool × Fin (2*a+1)
abbrev VV (a : ℕ) (S : Type) := (XX a ⊕ Bool) ⊕ Vertex S

def ww (y : Bool) : Word 2 := fun s j => s && decide (j = if y then 1 else 0)

def rel (a : ℕ) (D : Design 2 S) : VV a S → VV a S → Prop
  | .inl (.inl x), .inl (.inl x') => x.1 ≠ x'.1
  | .inl (.inl x), .inl (.inr b) => x.1 ≠ b
  | .inl (.inr b), .inl (.inl x) => x.1 ≠ b
  | .inl (.inr _), .inl (.inr _) => False
  | .inl (.inl x), .inr r => x.1 = r.2.2
  | .inr r, .inl (.inl x) => x.1 = r.2.2
  | .inl (.inr b), .inr r => D.hit (ww b) r = 1
  | .inr r, .inl (.inr b) => D.hit (ww b) r = 1
  | .inr r, .inr r' => D.edge r r' = 1

def host (a : ℕ) (D : Design 2 S) : SimpleGraph (VV a S) where
  Adj := rel a D
  symm := by
    constructor
    rintro ((x|b)|r) ((x'|b')|r') h <;> simp only [rel] at h ⊢ <;>
      first | exact h | exact fun e => h e.symm | (rw [D.symm]; exact h)
  loopless := by
    constructor
    rintro ((x|b)|r) h <;> simp [rel, D.loopless] at h

theorem bin_ite {z : ℤ} [Decidable (z = 1)] (h : Binary z) :
    (if z = 1 then (1:ℤ) else 0) = z := by
  obtain ⟨h0, h1⟩ := h
  split <;> omega

/-- `Ready` y `CanCorrect` con banco FIJO y `|X| = 4a+2` arbitrario. -/
theorem no_bound : ∃ (S : Type) (_ : Fintype S) (D : Design 2 S),
    CanCorrect D 32 2 ∧ ∀ a : ℕ, ∃ (G : SimpleGraph (VV a S)) (x : XX a → VV a S)
      (y : Bool → VV a S) (v : Vertex S → VV a S) (o : XX a → Bool) (w : Bool → Word 2),
      Ready G D x y v o w (2*a+2) 32 1 32 := by
  obtain ⟨K, hK⟩ := Bank.universal
  obtain ⟨S, fS, D, -, hD⟩ := hK (q := 2) (m := 32) (t := 2) (h := 6)
    (by norm_num) (by norm_num) (by norm_num) (by decide) (by norm_num)
  refine ⟨S, fS, D, hD, fun a => ⟨host a D, fun x => .inl (.inl x), fun b => .inl (.inr b),
    fun r => .inr r, fun x => x.1, ww, ?_⟩⟩
  have tx (i : XX a) : total (host a D) (fun x : XX a => (.inl (.inl x) : VV a S))
      (.inl (.inl i)) = 2*a+1 := by
    unfold total edge host rel
    rw [Fintype.sum_prod_type]
    rcases i with ⟨_|_, i⟩ <;> simp
  have ty (i : XX a) : total (host a D) (fun b : Bool => (.inl (.inr b) : VV a S))
      (.inl (.inl i)) = 1 := by
    unfold total edge host rel
    rcases i with ⟨_|_, i⟩ <;> simp
  have ux (b : Bool) : total (host a D) (fun x : XX a => (.inl (.inl x) : VV a S))
      (.inl (.inr b)) = 2*a+1 := by
    unfold total edge host rel
    rw [Fintype.sum_prod_type]
    rcases b with _|_ <;> simp
  have uy (b : Bool) : total (host a D) (fun b : Bool => (.inl (.inr b) : VV a S))
      (.inl (.inr b)) = 0 := by
    unfold total edge host rel
    simp
  have df (b : Bool) : deficit (host a D) (fun x : XX a => (.inl (.inl x) : VV a S))
      (fun b : Bool => .inl (.inr b)) (2*a+2) b = 1 := by
    unfold deficit
    rw [total_join, ux, uy]; push_cast; ring
  have inst : Installed (host a D) D (fun x : XX a => (.inl (.inl x) : VV a S))
      (fun b : Bool => .inl (.inr b)) (fun r => .inr r) (fun x => x.1) ww :=
    { xi := fun _ _ h => by simpa using h
      yi := fun _ _ h => by simpa using h
      ai := fun _ _ h => by simpa using h
      xy := fun _ _ h => by simp at h
      xa := fun _ _ h => by simp at h
      ya := fun _ _ h => by simp at h
      xedge := fun i r => by simp only [edge, host, rel, side]; congr
      yedge := fun j r => by
        simp only [edge, host, rel]; convert bin_ite (D.hit_binary (ww j) r); congr
      aedge := fun r s => by
        simp only [edge, host, rel]; convert bin_ite (D.edge_binary r s); congr }
  refine { toInstalled := inst, de := ⟨a+1, by ring⟩, ordinary := ?_, equi := ?_, center := ?_,
           round := ?_, bal := ?_, small := by norm_num, scatter := ?_, radius := ?_ }
  · intro i; rw [total_join, tx, ty]; push_cast; ring
  · have : Bank.count (fun x : XX a => x.1) true = 2*a+1 := by
      unfold Bank.count side
      rw [Fintype.sum_prod_type]; simp
    rw [this]; simp [Fintype.card_prod]
  · simp [Fintype.card_prod]
    rw [abs_le]; constructor <;> linarith
  · intro z hz
    refine ⟨fun j => z (decide (j = 1)), ?_, ?_⟩
    · intro j
      have h1 : ((z (decide (j = 1)) : ℝ))^2 ≤ (32:ℝ)^2 :=
        (single_le_sum (f := fun y => ((z y : ℝ))^2) (fun _ _ => sq_nonneg _)
          (mem_univ (decide (j = 1)))).trans hz
      have h2 := abs_le_of_sq_le_sq h1 (by norm_num)
      exact_mod_cast h2
    · intro y
      cases y <;> simp [delta, ww, bit, Fin.sum_univ_two]
  · intro s j
    cases s <;> fin_cases j <;> simp [ww, bit]
  · unfold Centered
    simp only [df]
    norm_num
  · norm_num
end
end Gate17
#print axioms Gate17.product_bound
#print axioms Gate17.avg_deficit_le_sum
#print axioms Gate17.no_bound
#check @Gate17.no_bound
#check @Gate17.product_bound
namespace Gate59
open Bounty.Regular82 Bounty.Regular82.Bank Bounty.Regular82.Assembly Bounty.Regular82.Selection Finset
open scoped Classical

/-- (B), sobre los testigos mismos: `X ≠ ∅`, `Sample` y `CanCorrect` dan `k ≤ t²`, `k t < (s+1)²`, `k³ < (s+1)⁴`. -/
theorem B {V S X Y Ω J : Type} [Fintype V] [Fintype S] [Fintype X] [Fintype Y] [Fintype Ω] [Fintype J]
    {q : ℕ} {G : SimpleGraph V} {D : Design q S}
    {x : X → V} {y : Ω → Y → V} {a : Vertex S → V} {o : X → Bool} {w : Y → Word q}
    {μ ν : Law Ω} {B : Ω → Y → X → ℝ} {E : J → Ω → Prop} {F : X → Y → Ω → Prop}
    {d m : ℕ} {U : ℤ} {R p ε α β H δ : ℝ}
    (h : Sample G D x y a o w μ ν B E F d m U R p ε α β H δ)
    (hc : CanCorrect D m (Fintype.card Y)) [Nonempty X] :
    (Fintype.card X : ℝ) ≤ (Fintype.card Y : ℝ)^2 ∧
      (Fintype.card X : ℝ) * Fintype.card Y < ((Fintype.card S : ℝ)+1)^2 ∧
      (Fintype.card X : ℝ)^3 < ((Fintype.card S : ℝ)+1)^4 := by
  have hX : 0 < Fintype.card X := Fintype.card_pos
  have hδ : 0 ≤ δ := (abs_nonneg _).trans (h.xclose (Classical.arbitrary X))
  have h1 := Gate17.product_bound h hc
  have h2 : (Fintype.card X : ℝ) ≤ (Fintype.card Y : ℝ)^2 := by
    refine le_trans ?_ h.rowbound
    nlinarith [(Nat.cast_nonneg (Fintype.card X) : (0:ℝ) ≤ _)]
  refine ⟨h2, h1, ?_⟩
  have h0 : (0:ℝ) < Fintype.card X := by exact_mod_cast hX
  calc (Fintype.card X : ℝ)^3 = (Fintype.card X:ℝ)^2 * Fintype.card X := by ring
    _ ≤ (Fintype.card X:ℝ)^2 * (Fintype.card Y:ℝ)^2 := by gcongr
    _ = ((Fintype.card X:ℝ) * Fintype.card Y)^2 := by ring
    _ < (((Fintype.card S:ℝ)+1)^2)^2 := by gcongr
    _ = _ := by ring

/-- `D` fijo y `|X|` más grande que cualquier `N`; regular de `|X|+2+2s` vértices y `|V| = |X|+2+216s`. -/
theorem fixed_design : ∃ (S : Type) (_ : Fintype S) (D : Design 2 S), CanCorrect D 32 2 ∧
    ∀ N : ℕ, ∃ (V X : Type) (_ : Fintype V) (_ : Fintype X) (G : SimpleGraph V) (x : X → V)
      (y : Bool → V) (v : Vertex S → V) (o : X → Bool) (w : Bool → Word 2) (d : ℕ),
      N < Fintype.card X ∧ Ready G D x y v o w d 32 1 32 ∧
      Fintype.card V = Fintype.card X + 2 + 216 * Fintype.card S ∧
      ∃ T, Regular G T ∧ T.ncard = Fintype.card X + 2 + 2 * Fintype.card S := by
  obtain ⟨S, fS, D, hD, h⟩ := Gate17.no_bound
  refine ⟨S, fS, D, hD, fun N => ?_⟩
  obtain ⟨G, x, y, v, o, w, hr⟩ := h N
  refine ⟨_, _, inferInstance, inferInstance, G, x, y, v, o, w, _, ?_, hr, ?_, ?_⟩
  · simp only [Gate17.XX, Fintype.card_prod, Fintype.card_bool, Fintype.card_fin]; omega
  · change Fintype.card ((Gate17.XX N ⊕ Bool) ⊕ (S × State × Bool)) = _
    rw [Fintype.card_sum, Fintype.card_sum, Fintype.card_prod (α := S), Fintype.card_prod (α := State),
      state_card, Fintype.card_bool]; ring
  · have hD' : CanCorrect D 32 (Fintype.card Bool) := by rw [Fintype.card_bool]; exact hD
    have h := finish G D x y v o w _ 32 1 32 hr hD'
    rwa [Fintype.card_bool] at h

/-- La hipótesis sobre la suma es consecuencia de las de `Moment.avg_deficit_le`. -/
theorem sum_from_rowbound {J : Type} [Fintype J] (h : J → ℝ) {t δ : ℝ}
    (hw : ∀ j, |h j - t/2| ≤ δ) (hc : (Fintype.card J : ℝ) * δ ≤ t^2) :
    |∑ j, (h j - t/2)| ≤ t^2 :=
  ((abs_sum_le_sum_abs _ _).trans ((sum_le_sum (s := univ) fun j _ => hw j).trans_eq
    (by simp))).trans hc
end Gate59
#print axioms Gate59.B
#print axioms Gate59.fixed_design
#print axioms Gate59.sum_from_rowbound

namespace Gate59
open Finset Bounty.Regular82 Bounty.Regular82.Moment Bounty.Regular82.Selection
open scoped Classical
variable {Ω I J U : Type} [Fintype Ω] [Fintype I] [Fintype J] [Fintype U] [DecidableEq I]
/-- `Moment.choose` de Howe con `hw` y `hc` cambiadas por la cota de la suma. -/
theorem choose_sum (μ ν : Law Ω) (A : Ω → I → I → ℝ) (B : Ω → I → J → ℝ)
    (E : U → Ω → Prop) (F : J → I → Ω → Prop) (h : J → ℝ)
    {p ε α β D R d : ℝ}
    (hI : 0 < Fintype.card I) (hp : p ∈ Set.Icc 0 1) (hε : 0 ≤ ε) (hR : 0 < R)
    (hA : ∀ x i l, A x i l ∈ Set.Icc 0 1) (hB : ∀ x i j, B x i j ∈ Set.Icc 0 1)
    (hh : ∀ j, h j / (Fintype.card I : ℝ) ∈ Set.Icc 0 1)
    (hd : |d - ((Fintype.card J : ℝ) + Fintype.card I)/2| ≤ 1)
    (hc : |∑ j, (h j - (Fintype.card I : ℝ)/2)| ≤ (Fintype.card I : ℝ)^2)
    (hexact : ∀ x, 0 < ν.wt x → ∀ j, ∑ i, B x i j = h j)
    (he : ∑ u, μ.prob (E u) ≤ α) (hf : ∀ j, ∑ i, μ.prob (F j i) ≤ β)
    (hD : μ.mean (fun x => intErr (A x) p) ≤ D)
    (hcomp : Comparison μ ν A B E F h ε)
    (hcost : cost (Fintype.card I) (Fintype.card J) (Fintype.card U) α β D ε R < 1) :
    ∃ x, 0 < ν.wt x ∧ (∀ u, ¬E u x) ∧ (∀ j i, ¬F j i x) ∧
      (∀ j, ∑ i, B x i j = h j) ∧ |avg (deficit d (A x) (B x))| ≤ 4 * Fintype.card I ∧
      ∑ i, (deficit d (A x) (B x) i - avg (deficit d (A x) (B x)))^2 ≤ R^2 := by
  have hi := (intErr_compare μ ν A hp hε hcomp.adj hcomp.wedge).trans
    (add_le_add hD le_rfl)
  have hj := rowErr_le ν B h hε hB hh hcomp.bit hcomp.pair
  let G := fun x => 2 * (intErr (A x) p + rowErr (B x) h)
  have hG (x : Ω) : 0 ≤ G x := by
    unfold G intErr rowErr
    positivity
  have hu := mul_le_mul_of_nonneg_left (add_le_add hi hj) (by norm_num : (0:ℝ) ≤ 2)
  rw [← Law.mean_add, ← Law.mul_mean] at hu
  have hb := fail_le μ ν E F he hf hcomp.bank hcomp.edit
  obtain ⟨x,hx,hclean,hsq⟩ := select_clean ν _ G (sq_pos_of_pos hR) hb hG hu hcost
  exact ⟨x, hx, fun u h' => hclean (.inl ⟨u,h'⟩), fun j i h' => hclean (.inr ⟨j,i,h'⟩),
    hexact x hx, Gate17.avg_deficit_le_sum hI _ _ h (hA x) (hexact x hx) hd hc,
    (centered_deficit_le hI d p (A x) (B x) h).trans hsq.le⟩
end Gate59
#print axioms Gate59.choose_sum
