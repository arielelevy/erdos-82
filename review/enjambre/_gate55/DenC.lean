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

-- ===== Frente 55 =====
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
namespace Bounty.Regular82.Residue
open Finset Real Filter DirectScale
open scoped Classical
noncomputable section
variable {m n h : ℕ} [NeZero m] {A B C ρ σ τ θ : ℝ}
theorem fixed_testE (hm : 3 ≤ m) (hg : Ent.GGMT m C) (hC : 1 ≤ C)
    (hA : 0 < A) (hρ : 0 < ρ) (hσ : 0 < σ) (hσ' : σ ≤ 1/4) {d : ℕ}
    (hd : ∀ h : ℕ, d ≤ h → ∀ τ : ℝ, (d:ℝ)^(-(Ent.alpha C/2)) ≤ τ → PrefixOK C (packetB A d) τ h)
    (hs : (d:ℝ)^(-(Ent.alpha C/2)) ≤ σ) :
      let B := packetB A d
      let θ := cut m σ (tolerance m ρ) (rankRate C B)
      0 < θ ∧ ∀ᶠ n : ℕ in atTop,
      ∀ {V X Y : Type} [Fintype V] [Fintype X] [Fintype Y]
        (G : SimpleGraph V) (W : Set V) (i : X ↪ V) (k : Y ↪ V),
        W.ncard = n → Pool.Rich5 G W ρ σ → (∀ x, i x ∈ W) → (∀ y, k y ∈ W) →
        (n:ℝ)^(1-σ/128) ≤ (Fintype.card X : ℝ) →
        ∀ {h : ℕ} (F : Finset (Fin h → X)), d ≤ h →
        (n:ℝ)^(-B) * (Fintype.card X : ℝ)^h ≤ F.card →
        ((univ.filter fun y => ¬TwoPopular (fun y x => incidence G m (k y) (i x)) F θ y).card : ℝ)
          < (n:ℝ)^(1-σ/32) := by
  have hB := packetB_nonneg hA d
  have hR : 0 ≤ rankRate C (packetB A d) := by linarith only [rankRate_ge hC hB]
  refine ⟨cut_pos (by omega) hσ (tolerance_bounds hm hρ).1 hR,?_⟩
  filter_upwards [nonbinary_test hm hg hC hρ hσ hσ' hB] with n hn
  intro V X Y _ _ _ G W i k hW hr hi hk hX h F hh hF
  exact hn G W i k hW hr hi hk hX F (hd h hh σ hs) hF

theorem fixed_boundE {d₀ : ℕ} (hm : 3 ≤ m) (hA : 0 < A)
    (hρ : 0 < ρ) (hσ : 0 < σ) (hσ' : σ ≤ 1/4) {d : ℕ} (hdd : dq A ρ σ d₀ m ≤ d) :
      let B := packetB A d
      let θ := cut m σ (tolerance m ρ) (rankRate (entropyConstant m) B)
      0 < θ ∧ ∀ᶠ n : ℕ in atTop,
      ∀ {V X Y : Type} [Fintype V] [Fintype X] [Fintype Y]
        (G : SimpleGraph V) (W : Set V) (i : X ↪ V) (k : Y ↪ V),
        W.ncard = n → Pool.Rich5 G W ρ σ → (∀ x, i x ∈ W) → (∀ y, k y ∈ W) →
        ∀ τ : ℝ, 0 < τ → τ ≤ σ → (n:ℝ)^(1-τ/256) ≤ (Fintype.card X : ℝ) →
        ∀ (h M : ℕ) (γ θ' : ℝ), d ≤ h → 2^h * γ ≤ θ' → θ' ≤ θ →
          Packet.ResidueBound (fun y x => G.Adj (i x) (k y)) h m M γ
            ((n:ℝ)^(-(1/16:ℝ))) ((n:ℝ)^(B-1)) θ' ((n:ℝ)^(1-τ/32)) := by
  have hm' : 2 ≤ m := by omega
  have hd := fixed_testE hm (Marton.ggmt hm') (entropyConstant_ge hm') hA hρ hσ hσ' (d := d)
    (prefixE (entropyConstant_ge hm') hA (((dq_ge hA hρ hσ m).2.1 hm').trans (by exact_mod_cast hdd)))
    (small_of_ge (Ent.alpha_pos (entropyConstant_ge hm')) hσ (((dq_ge hA hρ hσ m).2.2 hm').trans (by exact_mod_cast hdd)))
  refine ⟨hd.1,?_⟩
  filter_upwards [hd.2, eventually_gt_atTop (1:ℕ)] with n hh hn
  intro V X Y _ _ _ G W i k hW hr hi hk τ ht hu hX h M γ θ' hlen hγ hθ
  obtain ⟨hp,hU⟩ := relax_pool hn ht hu
  exact test_packet _ hn hγ hθ hU (fun S hs =>
    hh G W i k hW hr hi hk (hp.trans hX) S hlen hs)
end
end Bounty.Regular82.Residue
namespace Bounty.Regular82.Residue
open Finset Real Filter DirectScale
open scoped Classical
noncomputable section
variable {A C ρ σ M : ℝ} {τ : ℕ → ℝ}
theorem binary_testE (hg : Ent.GGMT 2 C) (hC : 1 ≤ C)
    (hA : 0 < A) (hσ : 0 < σ) (hσ' : σ ≤ 1) (M : ℝ)
    (hτ : (∃ t : ℝ, 0 < t ∧ t ≤ σ ∧ ∀ n, τ n = t) ∨
      (∃ b : ℝ, 0 < b ∧ ∀ n, τ n = (log (log n)) ^ (-b)))
    {D : ℝ} (hD : 1 ≤ D) (hD' : prefT C A ≤ D) :
    ∀ᶠ n : ℕ in atTop,
      let d := lengthScale D (τ n) (Ent.alpha C)
      let B := packetB A d
      let η := exp (-(log (log n) ^ M))
      let θ := cut 2 (τ n) η (rankRate C B)
      0 < θ ∧
      ∀ {V X Y : Type} [Fintype V] [Fintype X] [Fintype Y]
        (G : SimpleGraph V) (W : Set V) (i : X ↪ V) (k : Y ↪ V),
        W.ncard = n → (∀ x, i x ∈ W) → (∀ y, k y ∈ W) →
        (n:ℝ)^(1-τ n/128) ≤ (Fintype.card X : ℝ) →
        ¬Pool.RefSplit G W ((n:ℝ)^(1-τ n/64)) ((n:ℝ)^(1-τ n/16))
          (KX C A D * (1 + log (1 / τ n)) * log n) η →
        ∀ {h : ℕ} (F : Finset (Fin h → X)), d ≤ h →
        (n:ℝ)^(-B) * (Fintype.card X : ℝ)^h ≤ F.card →
        ((univ.filter fun y => ¬TwoPopular (fun y x => incidence G 2 (k y) (i x)) F θ y).card : ℝ)
          < (n:ℝ)^(1-τ n/32) := by
  obtain ⟨f,he,hf,ht⟩ := tau_extension hσ hτ
  have hlog : Tendsto (fun n : ℕ => log n) atTop atTop :=
    tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  have hparams := paramsE hC hA hD hD'
  filter_upwards [sample_growth hf ht, eventually_gt_atTop (1:ℕ),
    hlog.eventually (eventually_ge_atTop (1:ℝ))] with n h hn hL
  rw [← he] at h
  obtain ⟨hτ₀,hτ',hbig⟩ := h
  have hu := hτ'.trans hσ'
  obtain ⟨_,_,hr,hprefix⟩ := hparams _ hτ₀ hu
  have hB := packetB_nonneg hA (lengthScale D (τ n) (Ent.alpha C))
  have hη := exp_pos (-(log (log n) ^ M))
  have hη' := exp_le_one_iff.mpr (neg_nonpos.mpr (rpow_nonneg (log_nonneg hL) M))
  have hR : 0 ≤ rankRate C (packetB A (lengthScale D (τ n) (Ent.alpha C))) :=
    (by norm_num : (0:ℝ) ≤ 3).trans (rankRate_ge hC hB)
  refine ⟨cut_pos (by decide : 1 ≤ 2) hτ₀ hη hR,?_⟩
  intro V X Y _ _ _ G W i k hW hi hk hX hno h F hh hF
  exact binary_test G W i k F hg hC hB hτ₀ hu hη hη' hn hbig hW hi hk
    (hprefix h hh) hF hX hr hno
theorem binary_boundE 
    (hA : 0 < A) (hσ : 0 < σ) (hσ' : σ ≤ 1) (M : ℝ)
    (hτ : (∃ t : ℝ, 0 < t ∧ t ≤ σ ∧ ∀ n, τ n = t) ∨
      (∃ b : ℝ, 0 < b ∧ ∀ n, τ n = (log (log n)) ^ (-b)))
    {D : ℝ} (hD : 1 ≤ D) (hD' : prefT (entropyConstant 2) A ≤ D) :
    ∀ᶠ n : ℕ in atTop,
      let d := lengthScale D (τ n) (Ent.alpha (entropyConstant 2))
      let B := packetB A d
      let η := exp (-(log (log n) ^ M))
      let θ := cut 2 (τ n) η (rankRate (entropyConstant 2) B)
      0 < θ ∧
      ∀ {V X Y : Type} [Fintype V] [Fintype X] [Fintype Y]
        (G : SimpleGraph V) (W : Set V) (i : X ↪ V) (k : Y ↪ V),
        W.ncard = n → (∀ x, i x ∈ W) → (∀ y, k y ∈ W) →
        (n:ℝ)^(1-τ n/256) ≤ (Fintype.card X : ℝ) →
        ¬Pool.RefSplit G W ((n:ℝ)^(1-τ n/64)) ((n:ℝ)^(1-τ n/16))
          (KX (entropyConstant 2) A D * (1 + log (1 / τ n)) * log n) η →
        ∀ (h Q : ℕ) (γ θ' : ℝ), d ≤ h → 2^h * γ ≤ θ' → θ' ≤ θ →
          Packet.ResidueBound (fun y x => G.Adj (i x) (k y)) h 2 Q γ
            ((n:ℝ)^(-(1/16:ℝ))) ((n:ℝ)^(B-1)) θ' ((n:ℝ)^(1-τ n/32)) := by
  have hk := binary_testE (Marton.ggmt (by decide : 2 ≤ 2))
    (entropyConstant_ge le_rfl) hA hσ hσ' M hτ hD hD'
  obtain ⟨f,he,hf,ht⟩ := tau_extension hσ hτ
  filter_upwards [hk, sample_growth hf ht, eventually_gt_atTop (1:ℕ)] with n hh ht' hn
  rw [← he] at ht'
  refine ⟨hh.1,?_⟩
  intro V X Y _ _ _ G W i k hW hi hk hX hno h Q γ θ' hlen hγ hθ
  have hp := (relax_pool hn ht'.1 le_rfl).1
  exact test_packet _ hn hγ hθ le_rfl (fun S hs =>
    hh.2 G W i k hW hi hk (hp.trans hX) hno S hlen hs)
end
end Bounty.Regular82.Residue
namespace Bounty.Regular82.Residue
open Real Filter DirectScale
open scoped Classical
noncomputable section
open Finset
variable {A ρ σ M : ℝ} {Q d₀ : ℕ}
theorem prime_scaleE (hA : 0 < A) (hρ : 0 < ρ) (hσ : 0 < σ)
    (hσ' : σ ≤ 1/4) (M : ℝ) (Q d₀ q : ℕ) (hq : 3 ≤ q) :
    ∃ t : ℝ, ScaleOK A (ρ/10) d₀ (dq A ρ σ d₀ q) ∧ 0 < t ∧ FixedTest A ρ σ M Q q (dq A ρ σ d₀ q) t := by
  have : NeZero q := ⟨by omega⟩
  have hd := scaleE hA (show 0 < ρ/10 by positivity) d₀ (dq_ge (d₀ := d₀) hA hρ hσ q).1
  obtain ⟨ht,htest⟩ := fixed_boundE hq hA hρ hσ hσ' (le_refl (dq A ρ σ d₀ q))
  refine ⟨_,hd,ht,?_⟩
  filter_upwards [htest] with n hn
  intro τ K hτ hτ' V X Y _ _ _ G W i k hW hr hi hk hX _ h γ θ hh hγ hθ
  exact hn G W i k hW hr hi hk τ hτ hτ' hX h Q γ θ hh hγ hθ

theorem choose_fixedE (hA : 0 < A) (hρ : 0 < ρ) (hσ : 0 < σ) (hσ' : σ ≤ 1/4)
    (M : ℝ) (d₀ : ℕ) :
    ∃ t : FixedKind (QX A ρ d₀) → ℝ, FixedOK A ρ σ M d₀ (QX A ρ d₀) (dX A ρ σ d₀) t := by
  have hd₁ := scaleE hA (show 0 < ρ/10 by positivity) d₀ (Nat.le_ceil (scaleT A (ρ/10) d₀))
  let Q := QX A ρ d₀
  let J := {q : Fin (Q+1) // 3 ≤ q.val ∧ q.val.Prime}
  choose b hab using fun q : J => prime_scaleE hA hρ hσ hσ' M Q d₀ q.val.val q.property.1
  let t : FixedKind Q → ℝ := fun i => i.elim 1 b
  refine ⟨t,le_rfl,?_,?_,?_⟩
  · rintro (_|i)
    · exact hd₁
    · exact (hab i).1
  · rintro (_|i)
    · exact one_pos
    · exact (hab i).2.1
  · apply eventually_all.mpr
    rintro (_|i)
    · exact untagged_test A ρ σ M Q _ 1
    · exact (hab i).2.2

theorem large_binaryE {t : FixedKind (QX A ρ d₀) → ℝ}
    (h : FixedOK A ρ σ M d₀ (QX A ρ d₀) (dX A ρ σ d₀) t) (hA : 0 < A) (hρ : 0 < ρ) (hρ' : ρ ≤ 1) (hσ : 0 < σ) :
    ∀ b : ℕ, DX A ρ σ d₀ ≤ b →
      let Q := QX A ρ d₀
      let d := dX A ρ σ d₀
      let a := splice d b
      Packet.Parameters a none (divisor d) (priority ∘ a) (radius A ∘ a) kindTag Q (ρ/10) ∧
      (∀ i, ScaleOK A (ρ/10) d₀ (a i)) ∧
      100 ≤ ρ/100 * DirectScale.length (divisor d) (Fintype.card (FixedKind Q)) b := by
  have hβ : 0 < ρ/10 := by positivity
  have hθ : 0 < ρ/100 := by positivity
  intro b hbb Q d
  have hb := scaleE hA hβ d₀ ((DX_ge hA hρ hσ).1.trans hbb)
  have hlarge := reserveE Q hβ hθ ((DX_ge hA hρ hσ).2.1.trans hbb)
  have hmax : ∀ i, d i ≤ b := fun i => by exact_mod_cast ((DX_ge hA hρ hσ).2.2.2 i).trans hbb
  have hall (i) : ScaleOK A (ρ/10) d₀ (splice d b i) := by
    cases i with
    | none => exact hb
    | some i => exact h.scale i
  have hlen := length_bounds (s := Fintype.card (FixedKind Q)) (divisor_pos d) hlarge.1
  refine ⟨?_,hall,hlarge.2.2.2 _ hlen.2.1⟩
  refine ⟨dvd_refl _, fun i => (hall i).priority_bounds.1.trans_le
    (hall i).priority_bounds.2, ?_, hβ, by linarith only [hρ'], hlarge.2.1,
    divisor_pos d,hlarge.2.2.1, fun i => (hall i).priority_bounds,
    fun i => (hall i).small,fun i => (hall i).errors,?_,rfl,kind_primes⟩
  · rintro (_|i)
    · exact le_rfl
    · exact hmax i
  · intro i hi
    rw [kind_zero i hi]
    exact h.first
end
end Bounty.Regular82.Residue
namespace Bounty.Regular82.Residue
open Real Filter DirectScale
open scoped Classical
noncomputable section
variable {A ρ σ M : ℝ} {τ : ℕ → ℝ}
theorem choose_binaryE (hA : 0 < A) (ρ : ℝ)
    (hσ : 0 < σ) (hσ' : σ ≤ 1/4) (hM : 0 < M)
    (hτ : (∃ t : ℝ, 0 < t ∧ t ≤ σ ∧ ∀ n, τ n = t) ∨
      (∃ b : ℝ, 0 < b ∧ ∀ n, τ n = (log (log n)) ^ (-b)))
    (Q : ℕ) {P : ℕ → Prop} {D : ℝ} (hD : 1 ≤ D)
    (hD' : prefT (entropyConstant 2) A ≤ D) (hd₀ : ∀ b : ℕ, D ≤ b → P b) :
    ∃ (b : ℝ → ℕ) (t : ℝ → ℝ), BinaryOK A ρ σ M τ Q b t (KX (entropyConstant 2) A D) ∧
      ∀ᶠ L : ℝ in atTop, P (b L) := by
  obtain ⟨f,he,hf,ht⟩ := tau_extension hσ hτ
  have hu : σ ≤ 1 := by linarith
  have hft : ∀ᶠ L in atTop, 0 < f L ∧ f L ≤ 1 :=
    ht.mono fun _ h => ⟨h.1,h.2.trans hu⟩
  have hb := binary_boundE hA hσ hu M hτ hD hD'
  have hK := KX_pos (entropyConstant_ge le_rfl) hA hD
  let C := entropyConstant 2
  let b := fun L => lengthScale D (f L) (Ent.alpha C)
  let t := fun L => cut 2 (f L) (exp (-(log L ^ M))) (rankRate C (packetB A (b L)))
  have hC : 1 ≤ C := entropyConstant_ge le_rfl
  have hα := Ent.alpha_pos hC
  refine ⟨b,t,⟨hK,lengthScale_tiny hD hα hf hft,cut_tiny hA hC hD hM hf hft,?_⟩,?_⟩
  · filter_upwards [hb,sample_growth hf ht] with n hh hg
    rw [he] at hh ⊢
    refine ⟨hh.1,hg.1,hg.2.1,?_⟩
    intro V X Y _ _ _ G W i k hW _ hi hk hX hno h γ θ hl hγ hθ
    exact hh.2 G W i k hW hi hk hX hno h Q γ θ hl hγ hθ
  · filter_upwards [hft] with L hL
    exact hd₀ _ (lengthScale_bounds hD hL.1 hL.2 hα).1

theorem choose_typesE (hA : 0 < A) (hρ : 0 < ρ) (hρ' : ρ ≤ 1)
    (hσ : 0 < σ) (hσ' : σ ≤ 1/4) (hM : 0 < M)
    (hτ : (∃ t : ℝ, 0 < t ∧ t ≤ σ ∧ ∀ n, τ n = t) ∨
      (∃ b : ℝ, 0 < b ∧ ∀ n, τ n = (log (log n)) ^ (-b))) (d₀ : ℕ) :
    ∃ s : TypeChoice, s.K = Kfin A ρ σ d₀ ∧ 0 < s.K ∧ Small s.H ∧ Small (fun L => s.d L none) ∧ Tiny s.W ∧
      (∀ᶠ L in atTop, 100 ≤ ρ/100 * s.H L) ∧
      ∀ᶠ n : ℕ in atTop, s.Eligible A ρ σ M τ d₀ n := by
  obtain ⟨t,hfix⟩ := choose_fixedE hA hρ hσ hσ' M d₀
  let Q := QX A ρ d₀
  let d := dX A ρ σ d₀
  obtain ⟨b,u,hbin,hsize⟩ := choose_binaryE hA ρ hσ hσ' hM hτ Q (DX_one hA hρ hσ)
    (DX_ge hA hρ hσ).2.2.1 (large_binaryE hfix hA hρ hρ' hσ)
  let K := Kfin A ρ σ d₀
  obtain ⟨B,hB,hcommon⟩ := Packet.common_cost t hfix.pos
  let C := fun L => B + -log (u L)
  let D := fun L => 2 * (b L : ℝ)
  let W := fun L => loss ρ (C L) (D L)
  let s : TypeChoice := ⟨Q,divisor d,fun L => splice d (b L),W,K⟩
  have hC : Tiny C := (Tiny.const hB).add hbin.cost
  have hD : Tiny D := (Tiny.const (by norm_num : (0:ℝ) ≤ 2)).mul hbin.small.tiny
  have hW : Tiny W := loss_tiny hρ hρ' hC hD
  have hH : Small s.H := length_tiny hbin.small.tiny (divisor d) (Fintype.card (FixedKind Q))
  refine ⟨s,rfl,hbin.positive,hH,hbin.small,hW,hsize.mono (fun _ h => h.2.2),?_⟩
  have hlog : Tendsto (fun n : ℕ => log n) atTop atTop :=
    tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  have hprio := Packet.uniform_priority_cost (σ := fun _ => σ) hρ hρ' hD
    (Tiny.const (inv_pos.mpr hσ).le) (Eventually.of_forall fun _ => hσ)
  filter_upwards [hlog.eventually hsize,hlog.eventually hprio,
    hlog.eventually (hbin.cost 1 one_pos),hfix.test,hbin.test] with n hs hp hc hf hb
  have hcn : 0 ≤ C (log n) := add_nonneg hB hc.1
  have hdn : 0 ≤ D (log n) := by unfold D; positivity
  obtain ⟨hw,_,hγ⟩ := loss_bounds hρ hρ' hcn hdn
  have hu (h : ℕ) (hh : h ≤ 2 * s.d (log n) none) : (h : ℝ) ≤ D (log n) := by
    change h ≤ 2 * b (log n) at hh
    unfold D
    exact_mod_cast hh
  refine ⟨hs.1,hs.2.1,hw,?_,?_⟩
  · intro h hh
    exact ⟨(hγ h (hu h hh)).1,hp h (hu h hh)⟩
  · have hbase (h : ℕ) (hh : h ≤ 2 * s.d (log n) none) :
        2^h * s.γ (log n) ≤ exp (-(C (log n))) := (hγ h (hu h hh)).2
    obtain ⟨hu',ht'⟩ := hcommon _ hc.1
    rw [neg_neg,exp_log hb.1] at hu'
    intro i
    cases i with
    | none =>
      exact ⟨u (log n),fun h hh => (hbase h hh).trans hu',hb.2.2.2⟩
    | some j =>
      exact ⟨t j,fun h hh => (hbase h hh).trans (ht' j),hf j (τ n) K hb.2.1 hb.2.2.1⟩
end
end Bounty.Regular82.Residue
namespace Bounty.Regular82.DirectScale
open Real Filter
open scoped Classical
noncomputable section
variable {ρ σ A M C : ℝ} {τ : ℕ → ℝ}
theorem direct_strongE (hρ : 0 < ρ) (hρ' : ρ < 1/4)
    (hσ : 0 < σ) (hσ' : σ < 1/4) (hA : 0 < A) (hM : 0 < M)
    (hτ : (∃ t : ℝ, 0 < t ∧ t ≤ σ ∧ ∀ n, τ n = t) ∨
      (∃ b : ℝ, 0 < b ∧ ∀ n, τ n = (log (log n)) ^ (-b)))
    (hC : 3 ≤ C) (d₀ : ℕ) :
    ∃ s : Residue.TypeChoice, s.K = Residue.Kfin A ρ σ d₀ ∧ 0 < s.K ∧ Small s.H ∧ ∀ᶠ n : ℕ in atTop,
      let L := log n
      let k := original A L
      τ n ≤ σ ∧
      (∀ a : ℕ, a ≤ s.H L →
        ((a:ℝ)+2) * log 2 ≤ 3 * L / 8 ∧ 2*(a:ℝ)*log 2 ≤ σ * L/24 ∧
        (a:ℝ)*(-log ρ) ≤ 5*σ*L/6) ∧
      s.Eligible A ρ σ M τ d₀ n ∧
      ∃ J Q R T E f : ℕ,
        let ε := tolerance (ρ/100) J
        SelectionWindow A L ε (s.H L) J Q ∧
        ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (W : Set V),
          W.ncard = n → Pool.Rich5 G W ρ σ →
          Pretrial G W n k (s.H L) J Q R T E f ρ (τ n) C (s.W L)
            (2 * densityCap (s.H L) ε ^ (s.H L)) := by
  obtain ⟨s,hKe,hK,hh,_,hw,hm,he⟩ :=
    Residue.choose_typesE hA hρ (by linarith) hσ hσ'.le hM hτ d₀
  have hs := direct_for_types hρ hρ' hσ hσ' hA hτ hC hh hw hm he
  have hp := Residue.type_priority_cost (s := s) hρ (by linarith) hσ hh
  obtain ⟨t,het,ht',ht⟩ := Residue.tau_extension hσ hτ
  refine ⟨s,hKe,hK,hh,?_⟩
  filter_upwards [hs,hp,Residue.sample_growth ht' ht] with n hs' hp' ht₁
  exact ⟨(het n).le.trans ht₁.2.1,hp',hs'⟩
end
end Bounty.Regular82.DirectScale
namespace Bounty.Regular82.Update
open Control Selection DirectScale Real Filter
open scoped Classical
noncomputable section
/-- `SplitLemma` con la constante explícita. -/
theorem splitE {ρ σ A M : ℝ} (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4)
    (hA : 0 < A) (hM : 0 < M) (τ : ℕ → ℝ) (hτ : ((∃ t : ℝ, 0 < t ∧ t ≤ σ ∧ ∀ n, τ n = t) ∨
      (∃ b : ℝ, 0 < b ∧ ∀ n, τ n = (log (log n)) ^ (-b)))) :
    ∀ᶠ n : ℕ in atTop, ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (W : Set V), W.ncard = n →
    Pool.Rich5 G W ρ σ →
      (∃ S ⊆ W, Regular G S ∧ ⌈A * log n⌉₊ ≤ S.ncard) ∨
      Pool.RefSplit G W ((n : ℝ) ^ (1 - τ n / 64)) ((n : ℝ) ^ (1 - τ n / 16))
        (Residue.Kfin A ρ σ 2 * (1 + log (1 / τ n)) * log n) (exp (-((log (log n)) ^ M))) := by
  obtain ⟨s,hKe,hK,_,hs⟩ := direct_strongE hρ hρ' hσ hσ' hA hM hτ (by norm_num : (3:ℝ) ≤ 4) 2
  rw [← hKe]
  filter_upwards [hs] with n hn
  obtain ⟨ht,_,helig,J,Q,R,T,E,f,hsel,hpre⟩ := hn
  intro V _ G W hW hr
  apply or_iff_not_imp_left.mpr
  intro hno
  by_contra hfree
  exact hno (trial_of_local (hpre G W hW hr)
    (fun a => single_lists hσ hσ' hA hM ht helig hsel hr hfree (hpre G W hW hr) a)).regular
end
end Bounty.Regular82.Update
namespace Bounty.Regular82.Pool
open Real Filter
open scoped Classical
noncomputable section
variable {C ρ σ M H : ℝ} {τ : ℕ → ℝ}
theorem local_splitsE (hC : 0 < C)
    (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4) (hM : 0 < M)
    (hτ : ((∃ t : ℝ, 0 < t ∧ t ≤ σ/4 ∧ ∀ n, τ n = t) ∨
      (∃ b : ℝ, 0 < b ∧ ∀ n, τ n = (log (log n)) ^ (-b)))) :
    ∀ᶠ n : ℕ in atTop, LocalSplits C ρ σ M (Residue.Kfin (4*(C+1)) ρ (σ/4) 2) τ n := by
  have h := Update.splitE hρ hρ' (show 0 < σ/4 by positivity)
    (by linarith) (show 0 < 4*(C+1) by positivity) hM τ hτ
  obtain ⟨N,hN⟩ := eventually_atTop.1 h
  have hlim : Tendsto (fun n : ℕ => (n : ℝ) ^ (1 - σ/16)) atTop atTop :=
    (tendsto_rpow_atTop (by linarith : 0 < 1 - σ/16)).comp tendsto_natCast_atTop_atTop
  filter_upwards [hlim.eventually (eventually_ge_atTop (N : ℝ)),eventually_gt_atTop (1:ℕ)]
    with n hn hn'
  intro V _ G R hR hr hbad W hw hs
  have hr' : 1 < (R.ncard : ℝ) := by rw [hR]; exact_mod_cast hn'
  have hW : N ≤ W.ncard := by
    have hn'' : (N : ℝ) ≤ (R.ncard : ℝ) ^ (1 - σ/16) := by rw [hR]; exact hn
    exact_mod_cast hn''.trans hs
  rcases hN W.ncard hW G W rfl (rich_restrict hσ hσ' hr'.le hr hw hs) with hreg|hsp
  · obtain ⟨S,hS,hsreg,hlarge⟩ := hreg
    have hlarge' := (Nat.le_ceil (4 * (C + 1) * log W.ncard)).trans
      (Nat.cast_le.mpr hlarge)
    have hw' := log_window hσ' hr' hs
    have hpos := Real.log_pos hr'
    exfalso
    nlinarith [hbad S (hS.trans hw) hsreg,mul_pos hC hpos,
      mul_le_mul_of_nonneg_left hw' hC.le]
  · exact hsp

/-- El `D` de `Flat03`, en forma cerrada. -/
def Dflat (C ρ σ : ℝ) : ℝ := Residue.Kfin (4*(C+1)) ρ (σ/4) 2 * (1 + log (1 / (σ/2048)))

theorem Dflat_pos (hC : 0 < C) (hρ : 0 < ρ) (hσ : 0 < σ) (hσ' : σ < 1/4) : 0 < Dflat C ρ σ := by
  have hD := Residue.Kfin_pos (d₀ := 2) (show 0 < 4*(C+1) by positivity) hρ (show 0 < σ/4 by positivity)
  have h := Real.log_nonneg (show 1 ≤ 1 / (σ/2048) by rw [le_div_iff₀ (by positivity)]; linarith)
  unfold Dflat; positivity

theorem const_splitE (hC : 0 < C) (hρ : 0 < ρ) (hρ' : ρ < 1/4)
    (hσ : 0 < σ) (hσ' : σ < 1/4) (hM : 0 < M) :
    ∀ᶠ n : ℕ in atTop, ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V),
      Context G R n C ρ σ → ∀ W ⊆ R, wide n σ ≤ W.ncard →
        HasSplit G W (power n (σ/16384)) (Dflat C ρ σ * log n) (err n M ^ 3 / 2000) := by
  have ht : 0 < σ/2048 := by positivity
  have hD := Residue.Kfin_pos (d₀ := 2) (show 0 < 4*(C+1) by positivity) hρ (show 0 < σ/4 by positivity)
  have hsp := local_splitsE (τ := fun _ => σ/2048) hC hρ hρ' hσ hσ'
    (show 0 < M+2 by positivity) (Or.inl ⟨σ/2048, ht, by linarith, fun _ => rfl⟩)
  have hd : 0 < Dflat C ρ σ := by
    unfold Dflat
    have h := Real.log_nonneg (show 1 ≤ 1 / (σ/2048) by rw [le_div_iff₀ ht]; linarith)
    positivity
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


theorem four_at_onceE (hg : Ent.GGMT 2 H) (hH : 1 ≤ H)
    (hC : 0 < C) (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4) (hM : 0 < M) :
    ∀ᶠ n : ℕ in atTop, ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V),
      Context G R n C ρ σ →
      Four G R ((n:ℝ)^(1 - σ/1024)) (Dflat C ρ σ * log n) (power n (xi H σ (Dflat C ρ σ))) (err n M) := by
  have hsplit := const_splitE hC hρ hρ' hσ hσ' hM
  have hD := Dflat_pos hC hρ hσ hσ'
  generalize Dflat C ρ σ = D at hsplit hD ⊢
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


end
end Bounty.Regular82.Pool
#print axioms Bounty.Regular82.Pool.four_at_onceE
#print axioms Bounty.Regular82.Rich.scalesE
#print axioms Bounty.Regular82.Rich.rhoC_inv_le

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
theorem reservoirE (C : ℝ) (hC : 0 < C) :
    ∀ᶠ N : ℕ in atTop, ∀ G : SimpleGraph (Fin N), Bad C G →
        ∃ R : Set (Fin N), Real.sqrt N ≤ R.ncard ∧ IsRich G R (rhoC C) (sigC C) ∧
          ∀ S ⊆ R, Regular G S → (S.ncard : ℝ) ≤ 2 * C * Real.log R.ncard := by
  obtain ⟨hr, hr', hs, hs', h⟩ := scalesE C hC
  filter_upwards [eventually_gt_atTop (0 : ℕ), h] with N hN hscale
  intro G hG
  obtain ⟨s⟩ := hscale
  obtain ⟨R, hm, hrich⟩ := s.rich hG
  refine ⟨R, hm, hrich, ?_⟩
  intro S _ hS
  have hn : (0 : ℝ) < N := by exact_mod_cast hN
  have hl := Real.log_le_log (Real.sqrt_pos.2 hn) hm
  rw [Real.log_sqrt hn.le] at hl
  apply (hG S hS).trans
  linarith only [mul_le_mul_of_nonneg_left hl hC.le]

end Bounty.Regular82.Rich
namespace Bounty.Regular82
open Real Filter
open scoped Classical
noncomputable section
theorem excludeE (hs : SampleConstruction) : Exclusion := by
  intro C hC
  obtain ⟨hρ,hρ',hσ,hσ',-⟩ := Rich.scalesE C hC
  have hr := Rich.reservoirE C hC
  have hm := Size.pool_closed C hC (show (0:ℝ) < 1100 by norm_num) (show (0:ℝ) < 83 by norm_num)
  have hD := Pool.Dflat_pos (show 0 < 2*C by positivity) hρ hσ hσ'
  have hξ := Pool.xi_pos 512 (Rich.sigC C) (Pool.Dflat (2*C) (Rich.rhoC C) (Rich.sigC C))
  let A := 4 * (C+1)
  have hA : 1 ≤ A := by unfold A; linarith
  obtain ⟨n₀,h₀⟩ := eventually_atTop.mp
    (hm.and (hs A _ _ _ _ hA hρ hρ' hσ hσ' hD hξ))
  filter_upwards [hr, eventually_ge_atTop (n₀ ^ 2), eventually_gt_atTop (1:ℕ)]
    with N hN hmin h1
  rintro ⟨G,hG⟩
  obtain ⟨R,hsize,hrich,hbound⟩ := hN G hG
  have hroot : (n₀:ℝ) ≤ Real.sqrt N := by
    apply Real.le_sqrt (by positivity) (by positivity) |>.mpr
    exact_mod_cast hmin
  have hlo : n₀ ≤ R.ncard := by exact_mod_cast hroot.trans hsize
  obtain ⟨hpool,hselect⟩ := h₀ R.ncard hlo
  have he := hselect G R rfl hrich (hpool G R rfl hrich hbound)
  obtain ⟨T,ht,hl⟩ := he.extract
  have hn : (1:ℝ) < N := by exact_mod_cast h1
  have hx := Real.log_le_log (Real.sqrt_pos.mpr (by linarith : (0:ℝ) < N)) hsize
  rw [Real.log_sqrt (by positivity : (0:ℝ) ≤ N)] at hx
  have hm' := mul_le_mul_of_nonneg_left hx (show 0 ≤ A / 2 by linarith)
  have hc := (hG T ht)
  unfold A at *
  linarith only [hm', hl, hc, Real.log_pos hn]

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
