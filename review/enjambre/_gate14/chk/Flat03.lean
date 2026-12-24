import Conjectures.Erdos.P82.Part036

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
def depth (H σ D : ℝ) : ℕ := ⌈100 * H * log 8 / capL σ D⌉₊
/-- El `ξ` explícito: una exponencial en `D/σ`. -/
def xi (H σ D : ℝ) : ℝ := 1 / (128 * (2:ℝ) ^ (2 * depth H σ D))

theorem xi_pos (H σ D : ℝ) : 0 < xi H σ D := by unfold xi; positivity

variable {C ρ σ M H : ℝ}

/-- `1/ξ` es una sola exponencial en `D/σ`. -/
theorem xi_inv_le (hH : 1 ≤ H) (hσ : 0 < σ) {D : ℝ} (hD : 0 < D) :
    (xi H σ D)⁻¹ ≤ 128 * exp (2 * log 2 *
      (100 * H * log 8 * (1 + 16384 * log 2 * (D / σ)) + 1)) := by
  have h2 := Real.log_pos (show (1:ℝ) < 2 by norm_num)
  have h8 := Real.log_pos (show (1:ℝ) < 8 by norm_num)
  have hq : 0 < σ/4096 / (4 * D * log 2) := by positivity
  have hl : 0 < capL σ D := by unfold capL; positivity
  have hi : 1 / capL σ D ≤ 1 + 16384 * log 2 * (D / σ) := by
    have e : 1 / (σ/4096 / (4 * D * log 2)) = 16384 * log 2 * (D / σ) := by
      field_simp
      ring
    have hp : 0 < 16384 * log 2 * (D / σ) := by positivity
    unfold capL
    rcases min_cases (1:ℝ) (σ/4096 / (4 * D * log 2)) with ⟨h, -⟩ | ⟨h, -⟩
    · rw [h]; linarith
    · rw [h, e]; linarith
  have hd : (depth H σ D : ℝ) ≤ 100 * H * log 8 * (1 + 16384 * log 2 * (D / σ)) + 1 := by
    have h := (Nat.ceil_lt_add_one (show 0 ≤ 100 * H * log 8 / capL σ D by positivity)).le
    refine h.trans ?_
    rw [div_eq_mul_one_div]
    gcongr
  unfold xi
  rw [one_div, inv_inv]
  have e : (2:ℝ) ^ (2 * depth H σ D) = exp (2 * log 2 * depth H σ D) := by
    nth_rw 1 [← Real.exp_log (show (0:ℝ) < 2 by norm_num)]
    rw [← Real.exp_nat_mul]
    congr 1
    push_cast
    ring
  rw [e]
  gcongr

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
  have hj : 100 * H * log 8 ≤ capL σ D * (depth H σ D : ℝ) := by
    rw [mul_comm (capL σ D), ← div_le_iff₀ hl]
    exact Nat.le_ceil _
  have hr : 0 < 2 * xi H σ D := by have := xi_pos H σ D; positivity
  filter_upwards [hsplit, piece_dichotomy hρ hσ hσ' hg hH, eventually_gt_atTop (1:ℕ),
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
theorem target_flat : Filter.Tendsto (fun n : ℕ => (Erdos82.F n : ℝ) / Real.log n)
    Filter.atTop Filter.atTop := by
  open Bounty.Regular82 in
  obtain ⟨H, hH, hg⟩ := Marton.exists_ggmt (m := 2) le_rfl
  exact conditional_limit
    (Pool.pool_lemma_flat (Update.split_of_trials Update.direct_trials) hg hH)
    (construct_sample hg hH)
#print axioms Bounty.Regular82.Pool.pool_explicit
#print axioms Bounty.Regular82.Pool.xi_inv_le
#print axioms target_flat

-- ===== controles del gate 14 =====
example : target_flat = Bounty.target := rfl
example (split : Bounty.Regular82.Pool.SplitLemma) {H : ℝ} (hg : Bounty.Regular82.Ent.GGMT 2 H) (hH : 1 ≤ H) :
    Bounty.Regular82.Pool.pool_lemma_flat split hg hH
      = Bounty.Regular82.Pool.pool_of_ggmt hg hH split := rfl
set_option pp.fullNames true
#check @Bounty.Regular82.Pool.pool_lemma_flat
#check @Bounty.Regular82.Pool.pool_explicit
#check @Bounty.Regular82.Pool.four_at_once
#check @Bounty.Regular82.Pool.const_split
#check @Bounty.Regular82.Pool.xi_inv_le
#check @target_flat
#check @Bounty.target
#print Bounty.Regular82.Pool.xi
#print Bounty.Regular82.Pool.depth
#print Bounty.Regular82.Pool.capL
#print axioms Bounty.Regular82.Pool.four_at_once
#print axioms Bounty.Regular82.Pool.pool_lemma_flat
#print axioms Bounty.Regular82.Pool.const_split
