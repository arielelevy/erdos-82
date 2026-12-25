import Conjectures.Erdos.P82.Part036
/-! Gate 19 (24/12/2026). `Update.Trials` y `Pool.PoolLemma` uniformes. `Update.Trials` uniforme en `(b, M)`: la constante de rango no depende de `b` ni de `M`,
y un mismo `N₀` sirve para todo `1 ≤ b ≤ √(log log n)`, `0 ≤ M ≤ √(log log n)`.
Las pruebas `_u` copian las de Part034/Part035 con `τ = f (log n)` y `M = m (log n)` variables. -/
namespace Bounty.Regular82.Residue
open Finset Real Filter DirectScale
open scoped Classical
noncomputable section
variable {A C ρ σ : ℝ}

theorem eventual_binary_test_u (hg : Ent.GGMT 2 C) (hC : 1 ≤ C)
    (hA : 0 < A) (hσ' : σ ≤ 1) :
    ∀ᶠ D : ℝ in atTop, ∃ K : ℝ, 0 < K ∧ ∀ f m : ℝ → ℝ, Tiny (fun L => (f L)⁻¹) →
      (∀ᶠ L in atTop, 0 < f L ∧ f L ≤ σ) → ∀ᶠ n : ℕ in atTop,
      let d := lengthScale D (f (log n)) (Ent.alpha C)
      let B := packetB A d
      let η := exp (-(log (log n) ^ m (log n)))
      let θ := cut 2 (f (log n)) η (rankRate C B)
      0 < θ ∧
      ∀ {V X Y : Type} [Fintype V] [Fintype X] [Fintype Y]
        (G : SimpleGraph V) (W : Set V) (i : X ↪ V) (k : Y ↪ V),
        W.ncard = n → (∀ x, i x ∈ W) → (∀ y, k y ∈ W) →
        (n:ℝ)^(1-f (log n)/128) ≤ (Fintype.card X : ℝ) →
        ¬Pool.RefSplit G W ((n:ℝ)^(1-f (log n)/64)) ((n:ℝ)^(1-f (log n)/16))
          (K * (1 + log (1 / f (log n))) * log n) η →
        ∀ {h : ℕ} (F : Finset (Fin h → X)), d ≤ h →
        (n:ℝ)^(-B) * (Fintype.card X : ℝ)^h ≤ F.card →
        ((univ.filter fun y => ¬TwoPopular (fun y x => incidence G 2 (k y) (i x)) F θ y).card : ℝ)
          < (n:ℝ)^(1-f (log n)/32) := by
  have hlog : Tendsto (fun n : ℕ => log n) atTop atTop :=
    tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [packet_parameters hC hA] with D hD
  obtain ⟨K,hK,hparams⟩ := hD
  refine ⟨K,hK,?_⟩
  intro f m hf ht
  filter_upwards [sample_growth hf ht, eventually_gt_atTop (1:ℕ),
    hlog.eventually (eventually_ge_atTop (1:ℝ))] with n h hn hL
  obtain ⟨hτ₀,hτ',hbig⟩ := h
  have hu := hτ'.trans hσ'
  obtain ⟨_,_,hr,hprefix⟩ := hparams _ hτ₀ hu
  have hB := packetB_nonneg hA (lengthScale D (f (log n)) (Ent.alpha C))
  have hη := exp_pos (-(log (log n) ^ m (log n)))
  have hη' := exp_le_one_iff.mpr (neg_nonpos.mpr (rpow_nonneg (log_nonneg hL) (m (log n))))
  have hR : 0 ≤ rankRate C (packetB A (lengthScale D (f (log n)) (Ent.alpha C))) :=
    (by norm_num : (0:ℝ) ≤ 3).trans (rankRate_ge hC hB)
  refine ⟨cut_pos (by decide : 1 ≤ 2) hτ₀ hη hR,?_⟩
  intro V X Y _ _ _ G W i k hW hi hk hX hno h F hh hF
  exact binary_test G W i k F hg hC hB hτ₀ hu hη hη' hn hbig hW hi hk
    (hprefix h hh) hF hX hr hno

theorem eventual_binary_bound_u (hA : 0 < A) (hσ' : σ ≤ 1) :
    ∀ᶠ D : ℝ in atTop, ∃ K : ℝ, 0 < K ∧ ∀ f m : ℝ → ℝ, Tiny (fun L => (f L)⁻¹) →
      (∀ᶠ L in atTop, 0 < f L ∧ f L ≤ σ) → ∀ᶠ n : ℕ in atTop,
      let d := lengthScale D (f (log n)) (Ent.alpha (entropyConstant 2))
      let B := packetB A d
      let η := exp (-(log (log n) ^ m (log n)))
      let θ := cut 2 (f (log n)) η (rankRate (entropyConstant 2) B)
      0 < θ ∧
      ∀ {V X Y : Type} [Fintype V] [Fintype X] [Fintype Y]
        (G : SimpleGraph V) (W : Set V) (i : X ↪ V) (k : Y ↪ V),
        W.ncard = n → (∀ x, i x ∈ W) → (∀ y, k y ∈ W) →
        (n:ℝ)^(1-f (log n)/256) ≤ (Fintype.card X : ℝ) →
        ¬Pool.RefSplit G W ((n:ℝ)^(1-f (log n)/64)) ((n:ℝ)^(1-f (log n)/16))
          (K * (1 + log (1 / f (log n))) * log n) η →
        ∀ (h Q : ℕ) (γ θ' : ℝ), d ≤ h → 2^h * γ ≤ θ' → θ' ≤ θ →
          Packet.ResidueBound (fun y x => G.Adj (i x) (k y)) h 2 Q γ
            ((n:ℝ)^(-(1/16:ℝ))) ((n:ℝ)^(B-1)) θ' ((n:ℝ)^(1-f (log n)/32)) := by
  have ha := eventual_binary_test_u (σ := σ) (Marton.ggmt (by decide : 2 ≤ 2))
    (entropyConstant_ge le_rfl) hA hσ'
  filter_upwards [ha] with D hD
  obtain ⟨K,hK,hk⟩ := hD
  refine ⟨K,hK,?_⟩
  intro f m hf ht
  filter_upwards [hk f m hf ht, sample_growth hf ht, eventually_gt_atTop (1:ℕ)] with n hh ht' hn
  refine ⟨hh.1,?_⟩
  intro V X Y _ _ _ G W i k hW hi hk hX hno h Q γ θ' hlen hγ hθ
  have hp := (relax_pool hn ht'.1 le_rfl).1
  exact test_packet _ hn hγ hθ le_rfl (fun S hs =>
    hh.2 G W i k hW hi hk (hp.trans hX) hno S hlen hs)

theorem cut_tiny_u {D : ℝ} {f m : ℝ → ℝ} (hA : 0 < A) (hC : 1 ≤ C) (hD : 1 ≤ D)
    (hf : Tiny (fun L => (f L)⁻¹)) (ht : ∀ᶠ L in atTop, 0 < f L ∧ f L ≤ 1)
    (hm : Tiny (fun L => log L ^ m L)) :
    Tiny (fun L => -log (cut 2 (f L) (exp (-(log L ^ m L)))
      (rankRate C (packetB A (lengthScale D (f L) (Ent.alpha C)))))) := by
  have hr := rankRate_tiny hA hC hD hf ht
  have hb := (Tiny.const (by norm_num : (0:ℝ) ≤ 16384)).mul
    (hr.add (Tiny.const (by norm_num : (0:ℝ) ≤ 1)))
  apply ((hf.add hm).add hb).mono
  filter_upwards [ht, eventually_gt_atTop (1:ℝ)] with L hL hl
  exact cut_cost (rpow_pos_of_pos (log_pos hl) (m L)) hL.1 hL.2
    ((by norm_num : (0:ℝ) ≤ 3).trans (rankRate_ge hC (packetB_nonneg hA _)))

/-- Los tests de primos `≥ 3` y el de etiqueta 0 no usan `RefSplit`: valen para todo `M` con el mismo umbral. -/
def FixedTestU (A ρ σ : ℝ) (Q q d : ℕ) (t : ℝ) : Prop :=
  ∀ᶠ n : ℕ in atTop, ∀ M τ K : ℝ, 0 < τ → τ ≤ σ → TestAt A ρ σ M τ K n d q Q t

theorem choose_fixed_u (hA : 0 < A) (hρ : 0 < ρ) (hσ : 0 < σ) (hσ' : σ ≤ 1/4) (d₀ : ℕ) :
    ∃ Q : ℕ, ∃ d : FixedKind Q → ℕ, ∃ t : FixedKind Q → ℝ, (∀ M, FixedOK A ρ σ M d₀ Q d t) ∧
      ∀ᶠ n : ℕ in atTop, ∀ i, ∀ M τ K : ℝ, 0 < τ → τ ≤ σ →
        TestAt A ρ σ M τ K n (d i) (kindTag (some i)) Q (t i) := by
  have prime (Q q : ℕ) (hq : 3 ≤ q) : ∃ d : ℕ, ∃ t : ℝ,
      ScaleOK A (ρ/10) d₀ d ∧ 0 < t ∧ FixedTestU A ρ σ Q q d t := by
    have : NeZero q := ⟨by omega⟩
    obtain ⟨d,hd,ht,htest⟩ := ((scale_ok_eventually hA (show 0 < ρ/10 by positivity) d₀).and
      (eventual_fixed_bound hq hA hρ hσ hσ')).exists
    refine ⟨d,_,hd,ht,?_⟩
    filter_upwards [htest] with n hn
    intro M τ K hτ hτ' V X Y _ _ _ G W i k hW hr hi hk hX _ h γ θ hh hγ hθ
    exact hn G W i k hW hr hi hk τ hτ hτ' hX h Q γ θ hh hγ hθ
  obtain ⟨d₁,hd₁⟩ := (scale_ok_eventually hA (show 0 < ρ/10 by positivity) d₀).exists
  let Q := 2 * radius A d₁ + 1
  let J := {q : Fin (Q+1) // 3 ≤ q.val ∧ q.val.Prime}
  choose a b hab using fun q : J => prime Q q.val.val q.property.1
  let d : FixedKind Q → ℕ := fun i => i.elim d₁ a
  let t : FixedKind Q → ℝ := fun i => i.elim 1 b
  have htest : ∀ᶠ n : ℕ in atTop, ∀ i, ∀ M τ K : ℝ, 0 < τ → τ ≤ σ →
      TestAt A ρ σ M τ K n (d i) (kindTag (some i)) Q (t i) := by
    apply eventually_all.mpr
    rintro (_|i)
    · apply Eventually.of_forall
      intro n M τ K _ _ V X Y _ _ _ G W i k _ _ _ _ _ _ h γ θ _ _ _ hq
      exact (Nat.not_prime_zero hq).elim
    · exact (hab i).2.2
  refine ⟨Q,d,t,fun M => ⟨le_rfl,?_,?_,?_⟩,htest⟩
  · rintro (_|i)
    · exact hd₁
    · exact (hab i).1
  · rintro (_|i)
    · exact one_pos
    · exact (hab i).2.1
  · filter_upwards [htest] with n hn i τ K h h'
    exact hn i M τ K h h'

theorem choose_types_u (hA : 0 < A) (hρ : 0 < ρ) (hρ' : ρ ≤ 1)
    (hσ : 0 < σ) (hσ' : σ ≤ 1/4) (d₀ : ℕ) :
    ∃ K : ℝ, 0 < K ∧ ∀ f m : ℝ → ℝ, Tiny (fun L => (f L)⁻¹) →
      (∀ᶠ L in atTop, 0 < f L ∧ f L ≤ σ) → Tiny (fun L => log L ^ m L) →
    ∃ s : TypeChoice, s.K = K ∧ Small s.H ∧ Tiny s.W ∧
      (∀ᶠ L in atTop, 100 ≤ ρ/100 * s.H L) ∧
      ∀ᶠ n : ℕ in atTop, s.Eligible A ρ σ (m (log n)) (fun n => f (log n)) d₀ n := by
  obtain ⟨Q,d,t,hfix,hftest⟩ := choose_fixed_u hA hρ hσ hσ' d₀
  obtain ⟨d₁,hd₁⟩ := eventually_atTop.1 (large_binary (hfix 1) hA hρ hρ')
  obtain ⟨B,hB,hcommon⟩ := Packet.common_cost t (hfix 1).pos
  have hu : σ ≤ 1 := by linarith
  obtain ⟨D₀,⟨K,hK,hb⟩,hd,hD₀⟩ := ((eventual_binary_bound_u (σ := σ) hA hu).and
    ((eventually_ge_atTop (d₁:ℝ)).and (eventually_ge_atTop (1:ℝ)))).exists
  refine ⟨K,hK,?_⟩
  intro f m hf ht hm
  have hft : ∀ᶠ L in atTop, 0 < f L ∧ f L ≤ 1 := ht.mono fun _ h => ⟨h.1,h.2.trans hu⟩
  let C₂ := entropyConstant 2
  let b := fun L => lengthScale D₀ (f L) (Ent.alpha C₂)
  let u := fun L => cut 2 (f L) (exp (-(log L ^ m L))) (rankRate C₂ (packetB A (b L)))
  have hC₂ : 1 ≤ C₂ := entropyConstant_ge le_rfl
  have hα := Ent.alpha_pos hC₂
  have hbs : Small b := lengthScale_tiny hD₀ hα hf hft
  have hcost : Tiny (fun L => -log (u L)) := cut_tiny_u hA hC₂ hD₀ hf hft hm
  have hsize : ∀ᶠ L in atTop, d₁ ≤ b L := by
    filter_upwards [hft] with L hL
    exact Nat.cast_le.mp (hd.trans (lengthScale_bounds hD₀ hL.1 hL.2 hα).1)
  let C := fun L => B + -log (u L)
  let D := fun L => 2 * (b L : ℝ)
  let W := fun L => loss ρ (C L) (D L)
  let s : TypeChoice := ⟨Q,divisor d,fun L => splice d (b L),W,K⟩
  have hC : Tiny C := (Tiny.const hB).add hcost
  have hD : Tiny D := (Tiny.const (by norm_num : (0:ℝ) ≤ 2)).mul hbs.tiny
  have hW : Tiny W := loss_tiny hρ hρ' hC hD
  have hH : Small s.H := length_tiny hbs.tiny (divisor d) (Fintype.card (FixedKind Q))
  refine ⟨s,rfl,hH,hW,hsize.mono (fun _ h => (hd₁ _ h).2.2),?_⟩
  have hlog : Tendsto (fun n : ℕ => log n) atTop atTop :=
    tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  have hprio := Packet.uniform_priority_cost (σ := fun _ => σ) hρ hρ' hD
    (Tiny.const (inv_pos.mpr hσ).le) (Eventually.of_forall fun _ => hσ)
  filter_upwards [hlog.eventually hsize,hlog.eventually hprio,
    hlog.eventually (hcost 1 one_pos),hftest,hb f m hf ht,sample_growth hf ht]
      with n hs hp hc hfx hbn hg
  have hs := hd₁ _ hs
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
    have hpos : 0 < u (log n) := hbn.1
    rw [neg_neg,exp_log hpos] at hu'
    intro i
    cases i with
    | none =>
      refine ⟨u (log n),fun h hh => (hbase h hh).trans hu',?_⟩
      intro V X Y _ _ _ G W i k hW _ hi hk hX hno h γ θ hl hγ hθ
      exact hbn.2 G W i k hW hi hk hX hno h Q γ θ hl hγ hθ
    | some j =>
      exact ⟨t j,fun h hh => (hbase h hh).trans (ht' j),hfx j _ (f (log n)) K hg.1 hg.2.1⟩
end
end Bounty.Regular82.Residue

namespace Bounty.Regular82.Update
open Control Selection DirectScale Real Filter
open scoped Classical
noncomputable section

/-- `Trials` para familias: `τ = f (log n)`, `M = m (log n)`, con `K` elegido antes que `f` y `m`. -/
theorem trials_family {ρ σ A : ℝ} (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4)
    (hA : 0 < A) :
    ∃ K : ℝ, 0 < K ∧ ∀ f m : ℝ → ℝ, Tiny (fun L => (f L)⁻¹) →
      (∀ᶠ L in atTop, 0 < f L ∧ f L ≤ σ) → (∀ᶠ L in atTop, 0 < m L) →
      Tiny (fun L => log L ^ m L) → ∀ᶠ n : ℕ in atTop,
      ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (W : Set V), W.ncard = n →
      Pool.Rich5 G W ρ σ →
      ¬ Pool.RefSplit G W ((n : ℝ) ^ (1 - f (log n) / 64)) ((n : ℝ) ^ (1 - f (log n) / 16))
          (K * (1 + log (1 / f (log n))) * log n) (exp (-((log (log n)) ^ m (log n)))) →
        Trial G W ⌈A * log n⌉₊ := by
  obtain ⟨d₀,build⟩ : ∃ d₀, SingleLists d₀ := ⟨_,single_lists⟩
  obtain ⟨K,hK,hty⟩ := Residue.choose_types_u hA hρ (by linarith) hσ hσ'.le d₀
  refine ⟨K,hK,?_⟩
  intro f m hf ht hm₀ hm
  obtain ⟨s,rfl,hh,hw,hm100,hel⟩ := hty f m hf ht hm
  let J := fun L => blockCount A (f L) (s.H L) (s.W L)
  let Q := fun L => tagNumber ρ (s.H L) (J L)
  let ε := fun L => tolerance (ρ/100) (J L)
  let D := fun L => 2 * densityCap (s.H L) (ε L) ^ (s.H L)
  have hj : Small J := blockCount_small hA hf hh hw
  have hq : Small Q := tagNumber_small hρ hh hj
  have hε : Tiny (fun L => (ε L)⁻¹) := tolerance_tiny (by positivity) hj.tiny
  have hd : Tiny (fun L => log (D L)) := densityCap_tiny hh hε
  have hD : ∀ᶠ L in atTop, 0 ≤ D L := Eventually.of_forall fun L => by
    unfold D densityCap
    positivity
  have hlog : Tendsto (fun n : ℕ => log n) atTop atTop :=
    tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  have hsel := selection_window hA hh hj hq hε
  have hpre := pretrial_eventually hρ hρ' hσ hσ' hA (by norm_num : (3:ℝ) ≤ 4) ht hf hh hm100 hw hd hD
  filter_upwards [hel,hpre,hlog.eventually hsel,hlog.eventually ht,hlog.eventually hm₀]
    with n h₁ h₂ h₃ h₄ h₅
  obtain ⟨R,T,E,g,p,hp⟩ := h₂
  obtain ⟨hl,hu⟩ := p.tolerance_bounds
  intro V _ G W hW hr hno
  exact trial_of_local (hp G W hW hr)
    (fun a => build (τ := fun n => f (log n)) hσ hσ' hA h₅ h₄.2 h₁ (h₃ hl hu) hr hno
      (hp G W hW hr) a)

/-- `(log L)^√(log L)` sigue siendo `L^{o(1)}`. -/
theorem slow_tiny : Tiny (fun L => log L ^ √(log L)) := by
  intro a ha
  have h := (isLittleO_log_rpow_atTop (show (0:ℝ) < 1/2 by norm_num)).bound ha
  filter_upwards [tendsto_log_atTop.eventually h, tendsto_log_atTop.eventually (eventually_ge_atTop (1:ℝ)),
    eventually_gt_atTop (0:ℝ)] with L h h1 hL
  have hl : 0 < log L := by linarith
  rw [Real.norm_eq_abs, abs_of_nonneg (log_nonneg h1), Real.norm_eq_abs,
    abs_of_nonneg (Real.rpow_nonneg hl.le _), ← Real.sqrt_eq_rpow] at h
  refine ⟨(rpow_pos_of_pos hl _).le,?_⟩
  rw [rpow_def_of_pos hl, rpow_def_of_pos hL, exp_le_exp]
  calc
    _ ≤ (a * √(log L)) * √(log L) := mul_le_mul_of_nonneg_right h (Real.sqrt_nonneg _)
    _ = _ := by rw [mul_assoc, Real.mul_self_sqrt hl.le, mul_comm]

/-- **Punto 1 del gate.** `C` y `N₀` se eligen antes que `b` y `M`. -/
theorem trials_uniform {ρ σ A : ℝ} (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4)
    (hA : 0 < A) :
    ∃ C : ℝ, 0 < C ∧ ∃ N₀ : ℕ, ∀ n : ℕ, N₀ ≤ n → ∀ b M : ℝ,
      1 ≤ b → b ≤ √(log (log n)) → 0 < M → M ≤ √(log (log n)) →
      ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (W : Set V), W.ncard = n →
      Pool.Rich5 G W ρ σ →
      let τ := (log (log n)) ^ (-b)
      ¬ Pool.RefSplit G W ((n : ℝ) ^ (1 - τ / 64)) ((n : ℝ) ^ (1 - τ / 16))
          (C * (1 + log (1 / τ)) * log n) (exp (-((log (log n)) ^ M))) →
        Trial G W ⌈A * log n⌉₊ := by
  obtain ⟨C,hC,hfam⟩ := trials_family hρ hρ' hσ hσ' hA
  refine ⟨C,hC,?_⟩
  let P (n : ℕ) (b M : ℝ) : Prop :=
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (W : Set V), W.ncard = n →
      Pool.Rich5 G W ρ σ →
      ¬ Pool.RefSplit G W ((n : ℝ) ^ (1 - (log (log n)) ^ (-b) / 64))
          ((n : ℝ) ^ (1 - (log (log n)) ^ (-b) / 16))
          (C * (1 + log (1 / (log (log n)) ^ (-b))) * log n) (exp (-((log (log n)) ^ M))) →
        Trial G W ⌈A * log n⌉₊
  let Bad (n : ℕ) (p : ℝ × ℝ) : Prop := 1 ≤ p.1 ∧ p.1 ≤ √(log (log n)) ∧
    0 < p.2 ∧ p.2 ≤ √(log (log n)) ∧ ¬ P n p.1 p.2
  let w (n : ℕ) : ℝ × ℝ := if h : ∃ p, Bad n p then h.choose else (1,1)
  let r (L : ℝ) : ℕ := ⌊exp L + 1/2⌋₊
  have hrn (n : ℕ) (hn : 1 ≤ n) : r (log n) = n := by
    have hn' : (0:ℝ) < n := by exact_mod_cast hn
    change ⌊exp (log (n:ℝ)) + 1/2⌋₊ = n
    rw [exp_log hn', Nat.floor_eq_iff (by positivity)]
    constructor <;> linarith
  let β (L : ℝ) := max 1 (min (w (r L)).1 (√(log L)))
  let m (L : ℝ) := if 0 < (w (r L)).2 then min (w (r L)).2 (√(log L)) else 1
  have hll : ∀ᶠ L : ℝ in atTop, 1 ≤ log L := tendsto_log_atTop.eventually (eventually_ge_atTop 1)
  have hβ : ∀ᶠ L : ℝ in atTop, 1 ≤ β L ∧ β L ≤ √(log L) := by
    filter_upwards [hll] with L h
    exact ⟨le_max_left _ _, max_le (Real.one_le_sqrt.mpr h) (min_le_right _ _)⟩
  have hm : ∀ᶠ L : ℝ in atTop, 0 < m L ∧ m L ≤ √(log L) := by
    filter_upwards [hll] with L h
    have h1 := Real.one_le_sqrt.mpr h
    unfold m
    split
    · next h' => exact ⟨lt_min h' (by linarith), min_le_right _ _⟩
    · exact ⟨one_pos,h1⟩
  have hf : Tiny (fun L => (log L ^ (-(β L)))⁻¹) := by
    apply slow_tiny.mono
    filter_upwards [hll,hβ] with L h h'
    rw [rpow_neg (by linarith), inv_inv]
    exact ⟨rpow_nonneg (by linarith) _, rpow_le_rpow_of_exponent_le h h'.2⟩
  have hfs : ∀ᶠ L in atTop, 0 < log L ^ (-(β L)) ∧ log L ^ (-(β L)) ≤ σ := by
    filter_upwards [hll,hβ,tendsto_log_atTop.eventually (eventually_ge_atTop σ⁻¹)] with L h h' hs
    refine ⟨rpow_pos_of_pos (by linarith) _, ?_⟩
    calc
      _ ≤ log L ^ (-1:ℝ) := rpow_le_rpow_of_exponent_le h (by linarith [h'.1])
      _ = (log L)⁻¹ := rpow_neg_one _
      _ ≤ _ := inv_le_of_inv_le₀ hσ hs
  have hmt : Tiny (fun L => log L ^ m L) := by
    apply slow_tiny.mono
    filter_upwards [hll,hm] with L h h'
    exact ⟨rpow_nonneg (by linarith) _, rpow_le_rpow_of_exponent_le h h'.2⟩
  have hev := hfam (fun L => log L ^ (-(β L))) m hf hfs (hm.mono fun _ h => h.1) hmt
  obtain ⟨N₀,hN₀⟩ := eventually_atTop.1 (hev.and (eventually_ge_atTop 1))
  refine ⟨N₀,?_⟩
  intro n hn b M hb hb' hM hM'
  obtain ⟨hgood,hn1⟩ := hN₀ n hn
  by_contra hbad
  have hex : ∃ p, Bad n p := ⟨(b,M),hb,hb',hM,hM',hbad⟩
  have hw : w n = hex.choose := dite_eq_left hex
  obtain ⟨h1,h2,h3,h4,h5⟩ := hex.choose_spec
  rw [← hw] at h1 h2 h3 h4 h5
  have e1 : β (log n) = (w n).1 := by
    unfold β; rw [hrn n hn1, min_eq_left h2, max_eq_right h1]
  have e2 : m (log n) = (w n).2 := by
    unfold m; rw [hrn n hn1, ite_eq_left h3, min_eq_left h4]
  apply h5
  simp only [e1,e2] at hgood
  exact hgood

#print axioms trials_family
#print axioms trials_uniform
end
end Bounty.Regular82.Update

/-! ## `PoolLemma` con `D, ξ` antes que `M, B` y un mismo umbral para `M, B ≤ √(log log n)/2`, salvo constantes -/
namespace Bounty.Regular82.Update
open Control Selection DirectScale Real Filter
open scoped Classical
noncomputable section

/-- Paso diagonal en `M` solo (para `τ` constante). -/
theorem diag {P : ℕ → ℝ → Prop}
    (h : ∀ m : ℝ → ℝ, (∀ᶠ L in atTop, 0 < m L) → Tiny (fun L => log L ^ m L) →
      ∀ᶠ n : ℕ in atTop, P n (m (log n))) :
    ∃ N₀ : ℕ, ∀ n ≥ N₀, ∀ M : ℝ, 0 < M → M ≤ √(log (log n)) → P n M := by
  let Bad (n : ℕ) (p : ℝ) : Prop := 0 < p ∧ p ≤ √(log (log n)) ∧ ¬ P n p
  let w (n : ℕ) : ℝ := if h : ∃ p, Bad n p then h.choose else 1
  let r (L : ℝ) : ℕ := ⌊exp L + 1/2⌋₊
  have hrn (n : ℕ) (hn : 1 ≤ n) : r (log n) = n := by
    have hn' : (0:ℝ) < n := by exact_mod_cast hn
    change ⌊exp (log (n:ℝ)) + 1/2⌋₊ = n
    rw [exp_log hn', Nat.floor_eq_iff (by positivity)]
    constructor <;> linarith
  let m (L : ℝ) := if 0 < w (r L) then min (w (r L)) (√(log L)) else 1
  have hll : ∀ᶠ L : ℝ in atTop, 1 ≤ log L := tendsto_log_atTop.eventually (eventually_ge_atTop 1)
  have hm : ∀ᶠ L : ℝ in atTop, 0 < m L ∧ m L ≤ √(log L) := by
    filter_upwards [hll] with L h
    have h1 := Real.one_le_sqrt.mpr h
    unfold m
    split
    · next h' => exact ⟨lt_min h' (by linarith), min_le_right _ _⟩
    · exact ⟨one_pos,h1⟩
  have hmt : Tiny (fun L => log L ^ m L) := by
    apply slow_tiny.mono
    filter_upwards [hll,hm] with L h h'
    exact ⟨rpow_nonneg (by linarith) _, rpow_le_rpow_of_exponent_le h h'.2⟩
  obtain ⟨N₀,hN₀⟩ := eventually_atTop.1 ((h m (hm.mono fun _ h => h.1) hmt).and (eventually_ge_atTop 1))
  refine ⟨N₀,?_⟩
  intro n hn M hM hM'
  obtain ⟨hgood,hn1⟩ := hN₀ n hn
  by_contra hbad
  have hex : ∃ p, Bad n p := ⟨M,hM,hM',hbad⟩
  have hw : w n = hex.choose := dite_eq_left hex
  obtain ⟨h3,h4,h5⟩ := hex.choose_spec
  rw [← hw] at h3 h4 h5
  have e2 : m (log n) = w n := by
    unfold m; rw [hrn n hn1, ite_eq_left h3, min_eq_left h4]
  rw [e2] at hgood
  exact h5 hgood

theorem trials_const {ρ σ A t : ℝ} (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4)
    (hA : 0 < A) (ht : 0 < t) (ht' : t ≤ σ) :
    ∃ C : ℝ, 0 < C ∧ ∃ N₀ : ℕ, ∀ n ≥ N₀, ∀ M : ℝ, 0 < M → M ≤ √(log (log n)) →
      ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (W : Set V), W.ncard = n →
      Pool.Rich5 G W ρ σ →
      ¬ Pool.RefSplit G W ((n : ℝ) ^ (1 - t / 64)) ((n : ℝ) ^ (1 - t / 16))
          (C * (1 + log (1 / t)) * log n) (exp (-((log (log n)) ^ M))) →
        Trial G W ⌈A * log n⌉₊ := by
  obtain ⟨C,hC,hfam⟩ := trials_family hρ hρ' hσ hσ' hA
  refine ⟨C,hC,diag fun m hm hmt => ?_⟩
  exact hfam (fun _ => t) m (Tiny.const (inv_pos.mpr ht).le)
    (Eventually.of_forall fun _ => ⟨ht,ht'⟩) hm hmt
end
end Bounty.Regular82.Update

namespace Bounty.Regular82.Pool
open Real Filter
open scoped Classical
noncomputable section
variable {C ρ σ M α D ξ B : ℝ} {n m w : ℕ}

/-- La ventana en que todo es uniforme. -/
structure Win (n : ℕ) (M B : ℝ) : Prop where
  M1 : 1 ≤ M
  B0 : 0 < B
  M2 : M + 2 ≤ √(log (log n)) / 2
  B2 : B + 4 ≤ √(log (log n)) / 2

theorem Win.big (h : Win n M B) : 64 ≤ log (log n) := by
  have h1 : 8 ≤ √(log (log n)) := by linarith [h.B2,h.B0]
  have h2 : 0 < log (log n) := by
    by_contra! hh
    rw [Real.sqrt_eq_zero_of_nonpos hh] at h1
    linarith
  nlinarith [Real.sq_sqrt h2.le]

theorem Win.root (h : Win n M B) : √(log (log n)) ≤ log (log n) := by
  have hx := h.big
  rw [Real.sqrt_le_left (by linarith)]
  nlinarith

theorem half_pow {p x y : ℝ} (hp : 1 ≤ p) (hx : 2*p ≤ x) (hy : x - log 2 ≤ y) :
    x^p/2 ≤ y^p := by
  have hx0 : 0 < x := by linarith
  have hl := Real.log_two_lt_d9
  have hl0 := Real.log_pos (show (1:ℝ) < 2 by norm_num)
  have hs : log 2 / x ≤ 1/2 := by rw [div_le_iff₀ hx0]; linarith
  have hps : p * (log 2 / x) ≤ 1/2 := by
    rw [← mul_div_assoc, div_le_iff₀ hx0]
    nlinarith
  have hb := one_add_mul_self_le_rpow_one_add (show -1 ≤ -(log 2/x) by linarith) hp
  have he : x * (1 + -(log 2/x)) = x - log 2 := by field_simp; ring
  calc
    _ = x^p * (1/2) := by ring
    _ ≤ x^p * (1 + -(log 2/x))^p := mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    _ = (x - log 2)^p := by rw [← Real.mul_rpow hx0.le (by linarith), he]
    _ ≤ _ := Real.rpow_le_rpow (by linarith) hy (by linarith)

/-- Reemplaza a `tau_le_step`: umbral `log log n ≥ 2(B+4)` en vez de `2^((B+4)/2)`. -/
theorem tau_le_step_u (hB : 0 < B) (hx : 2*(B+4) ≤ log (log n))
    (hy : log (log n) - log 2 ≤ log (log w)) : tau B w ≤ step B n := by
  have hl := Real.log_two_lt_d9
  have hx0 : 0 < log (log n) := by linarith
  have hy0 : 0 < log (log w) := by linarith
  unfold tau step
  rw [Real.rpow_neg hy0.le]
  apply (inv_le_inv₀ (by positivity) (by positivity)).mpr
  refine le_trans ?_ (half_pow (by linarith) hx hy)
  rw [show B+4 = (B+2)+2 by ring, Real.rpow_add hx0 (B+2) 2, Real.rpow_two]
  have h := Real.rpow_nonneg hx0.le (B+2)
  nlinarith [mul_nonneg h (show 0 ≤ log (log n)^2 - 2 by nlinarith)]

/-- Reemplaza a `error_window`: umbral `log log n ≥ max(6, 2(M+2))` en vez de `2^(M/2)`. -/
theorem error_window_u (hM : 0 < M) (hx : 2*(M+2) ≤ log (log n)) (hx6 : 6 ≤ log (log n))
    (hy : log (log n) - log 2 ≤ log (log w)) :
    2000 * err w (M+2) ≤ err n M ^ 3 ∧ err n M ≤ 1 ∧
      log (log n) ≤ 2 * log (log w) ∧ 1 ≤ log (log w) := by
  have hl := Real.log_two_lt_d9
  have hx0 : 0 < log (log n) := by linarith
  refine ⟨?_,?_,by linarith,by linarith⟩
  · have h2000 : log 2000 ≤ 8 := by
      calc
        _ ≤ log ((2:ℝ)^11) := Real.log_le_log (by norm_num) (by norm_num)
        _ = 11 * log 2 := by rw [Real.log_pow]; norm_num
        _ ≤ _ := by linarith
    have h1 : 1 ≤ log (log n)^M := Real.one_le_rpow (by linarith) hM.le
    have h := half_pow (by linarith) hx hy
    rw [Real.rpow_add hx0, Real.rpow_two] at h
    have hsq : 36 ≤ log (log n)^2 := by nlinarith
    have h₆ : 3 * log (log n)^M + log 2000 ≤ log (log w)^(M+2) := by
      nlinarith [mul_le_mul_of_nonneg_left hsq (by linarith : 0 ≤ log (log n)^M)]
    unfold err
    nth_rw 1 [← Real.exp_log (show (0:ℝ) < 2000 by norm_num)]
    rw [← exp_add,← Real.exp_nat_mul,Real.exp_le_exp]
    norm_num
    linarith
  · exact Real.exp_le_one_iff.mpr (neg_nonpos.mpr (Real.rpow_nonneg hx0.le M))

theorem slow_pow (κ c : ℝ) :
    ∀ᶠ x : ℝ in atTop, ∀ p : ℝ, p ≤ κ * √x → c * x^p ≤ exp x := by
  let κ' := max κ 1
  let c' := max c 1
  have hκ : 1 ≤ κ' := le_max_right _ _
  have hc : 1 ≤ c' := le_max_right _ _
  have h := (isLittleO_log_rpow_atTop (show (0:ℝ) < 1/2 by norm_num)).bound
    (show 0 < 1/(2*κ') by positivity)
  filter_upwards [h, eventually_ge_atTop (1:ℝ), eventually_ge_atTop (2*log c')] with x h h1 h2 p hp
  have hx : 0 < x := by linarith
  have hl := log_nonneg h1
  rw [Real.norm_eq_abs, abs_of_nonneg hl, Real.norm_eq_abs,
    abs_of_nonneg (Real.rpow_nonneg hx.le _), ← Real.sqrt_eq_rpow] at h
  have hs := Real.mul_self_sqrt hx.le
  have hs0 := Real.sqrt_nonneg x
  have hp' : p ≤ κ' * √x := hp.trans (mul_le_mul_of_nonneg_right (le_max_left _ _) hs0)
  have hmain : log x * p ≤ x/2 := by
    calc
      _ ≤ log x * (κ' * √x) := mul_le_mul_of_nonneg_left hp' hl
      _ ≤ (1/(2*κ') * √x) * (κ' * √x) := mul_le_mul_of_nonneg_right h (by positivity)
      _ = (√x*√x)/2 := by field_simp
      _ = _ := by rw [hs]
  calc
    _ ≤ c' * x^p := mul_le_mul_of_nonneg_right (le_max_left _ _) (Real.rpow_nonneg hx.le _)
    _ = exp (log c' + log x * p) := by
      rw [exp_add, exp_log (by linarith), Real.rpow_def_of_pos hx]
    _ ≤ _ := exp_le_exp.mpr (by linarith)

theorem step_cost_u : ∀ᶠ n : ℕ in atTop, ∀ B : ℝ, B + 4 ≤ √(log (log n)) / 2 →
    6 * power n (step B n) ≤ power n (step B n / 2) := by
  filter_upwards [loglog_lim.eventually (slow_pow 1 (2*log 6)), eventually_gt_atTop (1:ℕ),
    loglog_lim.eventually (eventually_gt_atTop 0)] with n h hn' hx B hB
  have hL := Real.log_pos (show (1:ℝ) < n by exact_mod_cast hn')
  have hn := h (B+2) (by linarith [Real.sqrt_nonneg (log (log n))])
  rw [← le_div_iff₀ (by positivity), exp_log hL,div_eq_mul_inv,mul_comm (log (n : ℝ))] at hn
  unfold power step
  nth_rw 1 [← Real.exp_log (show (0:ℝ) < 6 by norm_num)]
  rw [← exp_add,Real.exp_le_exp]
  linarith

theorem err_le (hx : 1 ≤ log (log n)) (hM : 1 ≤ M) : err n M ≤ err n 1 := by
  unfold err
  exact exp_le_exp.mpr (neg_le_neg (Real.rpow_le_rpow_of_exponent_le hx hM))

/-- El cuerpo de `LocalSplits` a partir de la alternativa en cada `w`. -/
theorem local_point {τ : ℕ → ℝ} (hC : 0 < C) (hσ : 0 < σ) (hσ' : σ < 1/4) (hn' : 1 < n)
    (h : ∀ w : ℕ, (n:ℝ)^(1-σ/16) ≤ w → ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (W : Set V),
      W.ncard = w → Rich5 G W ρ (σ/4) →
      ¬ RefSplit G W ((w : ℝ) ^ (1 - τ w / 64)) ((w : ℝ) ^ (1 - τ w / 16))
        (D * (1 + log (1 / τ w)) * log w) (exp (-((log (log w)) ^ M))) →
      Update.Trial G W ⌈4 * (C+1) * log w⌉₊) : LocalSplits C ρ σ M D τ n := by
  intro V _ G R hR hr hbad W hw hs
  have hr' : 1 < (R.ncard : ℝ) := by rw [hR]; exact_mod_cast hn'
  by_contra hno
  obtain ⟨S,hS,hsreg,hlarge⟩ := (h W.ncard (hR ▸ hs) G W rfl
    (rich_restrict hσ hσ' hr'.le hr hw hs) hno).regular
  have hlarge' := (Nat.le_ceil (4 * (C + 1) * log W.ncard)).trans (Nat.cast_le.mpr hlarge)
  have hw' := log_window hσ' hr' hs
  have hpos := Real.log_pos hr'
  nlinarith [hbad S (hS.trans hw) hsreg,mul_pos hC hpos, mul_le_mul_of_nonneg_left hw' hC.le]

theorem root_window (hx : 4 ≤ log (log n)) (hy : log (log n) - log 2 ≤ log (log w)) :
    √(log (log n))/2 ≤ √(log (log w)) := by
  have hl := Real.log_two_lt_d9
  have h : √(log (log n))/2 = √(log (log n)/4) := by
    rw [Real.sqrt_div (by linarith), show (4:ℝ) = 2^2 by norm_num, Real.sqrt_sq (by norm_num)]
  rw [h]
  exact Real.sqrt_le_sqrt (by linarith)

theorem wide_ge (hσ' : σ < 1/4) (N : ℕ) : ∀ᶠ n : ℕ in atTop, ∀ w : ℕ, wide n σ ≤ w → N ≤ w := by
  filter_upwards [(wide_lim hσ').eventually (eventually_ge_atTop (N:ℝ))] with n h w hw
  exact_mod_cast h.trans hw

theorem local_tau_u (hC : 0 < C) (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ n : ℕ in atTop, ∀ M B : ℝ, Win n M B →
      LocalSplits C ρ σ (M+2) D (tau B) n := by
  obtain ⟨D,hD,N,hN⟩ := Update.trials_uniform hρ hρ' (show 0 < σ/4 by positivity)
    (by linarith) (show 0 < 4*(C+1) by positivity)
  refine ⟨D,hD,?_⟩
  filter_upwards [wide_ge hσ' N, eventually_gt_atTop (1:ℕ)] with n hw hn M B h
  refine local_point hC hσ hσ' hn fun w hw' V _ G W hW hr hno => ?_
  have hr' := root_window (by linarith [h.big]) (loglog_window hσ' hn hw')
  exact hN w (hw w hw') (B+4) (M+2) (by linarith [h.B0]) (h.B2.trans hr')
    (by linarith [h.M1]) (h.M2.trans hr') G W hW hr hno

theorem local_const_u {t : ℝ} (hC : 0 < C) (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ)
    (hσ' : σ < 1/4) (ht : 0 < t) (ht' : t ≤ σ/4) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ n : ℕ in atTop, ∀ M B : ℝ, Win n M B →
      LocalSplits C ρ σ (M+2) D (fun _ => t) n := by
  obtain ⟨D,hD,N,hN⟩ := Update.trials_const hρ hρ' (show 0 < σ/4 by positivity)
    (by linarith) (show 0 < 4*(C+1) by positivity) ht ht'
  refine ⟨D,hD,?_⟩
  filter_upwards [wide_ge hσ' N, eventually_gt_atTop (1:ℕ)] with n hw hn M B h
  have key : ∀ w : ℕ, (n:ℝ)^(1-σ/16) ≤ w → 0 < M+2 ∧ M+2 ≤ √(log (log w)) := by
    intro w hw'
    have hr' := root_window (by linarith [h.big]) (loglog_window hσ' hn hw')
    exact ⟨by linarith [h.M1], h.M2.trans hr'⟩
  apply local_point (τ := fun _ => t) hC hσ hσ' hn
  intro w hw' V _ G W hW hr hno
  exact hN w (hw w hw') (M+2) (key w hw').1 (key w hw').2 G W hW hr hno

theorem extraction_u {H : ℝ} (hg : Ent.GGMT 2 H) (hH : 1 ≤ H) (hρ : 0 < ρ)
    (hσ : 0 < σ) (hσ' : σ < 1/4) (hα : 0 < α) (hα' : α < σ/8) (hD : 0 < D) :
    ∃ ξ : ℝ, 0 < ξ ∧ ∀ᶠ n : ℕ in atTop, ∀ M : ℝ, 1 ≤ M →
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R W S T : Set V) (A : V → V → ZMod 2),
    R.ncard = n → Rich.IsRich G R ρ σ → W ⊆ R → wide n σ ≤ W.ncard →
    S ⊆ W → T ⊆ W → Disjoint S T →
    power n (α/2) * W.ncard ≤ S.ncard → power n (α/2) * W.ncard ≤ T.ncard →
    RankLE S T A (D * log n) → MeanLE G S T A (err n M / 64) →
    ∃ X Y : Set V, X ⊆ S ∧ Y ⊆ T ∧
      2 * (power n α * W.ncard) ≤ X.ncard ∧ 2 * (power n α * W.ncard) ≤ Y.ncard ∧
      NormLE X Y (sign A) (power n ξ) ∧ MeanLE G X Y A (err n M / 16) := by
  obtain ⟨l,hl,hl',hc⟩ := choose_piece_cap hα hD
  let j := ⌈100 * H * log 8 / l⌉₊
  have hj : 100 * H * log 8 ≤ l * j := by
    rw [mul_comm l, ← div_le_iff₀ hl]
    exact Nat.le_ceil _
  obtain ⟨ξ,hξ,hrate⟩ := fixed_piece_rate j
  refine ⟨ξ,hξ,?_⟩
  filter_upwards [affine_tiles hρ hσ hσ' hg hH, hrate, eventually_gt_atTop (1:ℕ),
    (err_vanishes one_pos).eventually (gt_mem_nhds hρ), loglog_lim.eventually (eventually_ge_atTop 1),
    power_cost (show 0 < α/2 by positivity) (show (0:ℝ) < 16 by norm_num)]
    with n htile hrate' hn herr₁ hx hcost
  intro M hM V _ G R W S T A hnR hr hW hw hS hT _ hs ht hA he
  have herr : err n M < ρ := (err_le hx hM).trans_lt herr₁
  have hn' : 0 < n := by omega
  have hw' : 0 < (W.ncard : ℝ) := lt_of_lt_of_le (by unfold wide; positivity) hw
  have hside := mul_pos (power_pos n (α/2)) hw'
  have hbudget : 2 * (1/8) + 4/ρ * (err n M / 64) ≤ 1/2 := by
    field_simp
    linarith
  have hcost' : 16 * power n (α/2) ≤ power n (α/4) := by
    rw [show α/4 = α/2/2 by ring]
    exact hcost
  have htiles := htile hnR hr (hS.trans hW) (hT.trans hW) hA he hl hl' hj
    (by norm_num : (0:ℝ) < 1/8) hbudget (piece_size_wide hn hα' hσ hw)
    (piece_size_scale hn hc hcost' hw'.le hs) (piece_size_scale hn hc hcost' hw'.le ht)
  have he' : MeanLE G S T A (err n M / 16 / 4) := by
    rw [show err n M / 16 / 4 = err n M / 64 by ring]
    exact he
  obtain ⟨X,Y,hX,hY,hx,hy,hN,hE⟩ := htiles.select he'
    (div_pos (err_pos n M) (by norm_num)) (hside.trans_le hs) (hside.trans_le ht)
  exact ⟨X,Y,hX,hY,hx,hy,hN.mono hrate',hE⟩

theorem get_blocks_u {H : ℝ} (hg : Ent.GGMT 2 H) (hH : 1 ≤ H)
    (hC : 0 < C) (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4) (hα : 0 < α) :
    ∃ D ξ : ℝ, 0 < D ∧ 0 < ξ ∧ ∀ᶠ n : ℕ in atTop, ∀ M B : ℝ, Win n M B →
      Blocks C ρ σ M α D ξ n := by
  let α₀ := min α (σ/16)
  have hα₀ : 0 < α₀ := by unfold α₀; positivity
  have hα₀' : α₀ < σ/8 := lt_of_le_of_lt (min_le_right _ _) (by linarith)
  let τ := min α₀ (σ/4)
  have ht : 0 < τ := by unfold τ; positivity
  have ht' : τ ≤ σ/4 := min_le_right _ _
  have ht'' : τ ≤ α₀ := min_le_left _ _
  obtain ⟨D,hD,hsp⟩ := local_const_u hC hρ hρ' hσ hσ' ht ht'
  let d := D * (1 + log (1 / τ))
  have hd : 0 < d := by
    have h := Real.log_nonneg (show 1 ≤ 1 / τ by rw [le_div_iff₀ ht]; linarith)
    unfold d
    positivity
  obtain ⟨ξ,hξ,hex⟩ := extraction_u hg hH hρ hσ hσ' hα₀ hα₀' hd
  refine ⟨d,ξ,hd,hξ,?_⟩
  filter_upwards [hsp,hex,
    power_cost (show 0 < α₀/2 by positivity) (show (0:ℝ) < 3 by norm_num),
    (wide_lim hσ').eventually (eventually_ge_atTop 4),eventually_gt_atTop (1:ℕ)]
    with n h₁ h₂ h₄ h₅ hn
  intro M B win V _ G R hR W hw hW
  have h₃ := error_window_u (w := W.ncard) (by linarith [win.M1] : 0 < M)
    (by linarith [win.M2,win.root]) (by linarith [win.big]) (loglog_window hσ' hn hW)
  have hwn : W.ncard ≤ n := hR.size ▸ Set.ncard_le_ncard hw
  have hw' : 4 ≤ (W.ncard : ℝ) := h₅.trans hW
  have hs := h₁ M B win G R hR.size hR.rich hR.bound W hw (by rw [hR.size]; exact hW)
  have h₆ := side_compare (κ := α₀/2/2) (d := τ/64) hw' hwn (by positivity)
    (by linarith) (by linarith)
  have h₇ := side_compare (κ := α₀/2/2) (d := τ/16) hw' hwn (by positivity)
    (by linarith) (by linarith)
  obtain ⟨S,T,hS,hT,hdis,h₈,h₉,A,hr,he⟩ := hs.disjoint h₆.1 h₇.1 (exp_pos _).le
  have hc := mul_le_mul_of_nonneg_right h₄ (show 0 ≤ (W.ncard : ℝ) by positivity)
  have hS' : power n (α₀/2) * W.ncard ≤ S.ncard := by linarith [h₆.2]
  have hT' : power n (α₀/2) * W.ncard ≤ T.ncard := by linarith [h₇.2]
  have hr' : RankLE S T A (d * log n) := hr.mono
    (mul_le_mul_of_nonneg_left (Real.log_le_log (by linarith) (by exact_mod_cast hwn)) hd.le)
  have he' : MeanLE G S T A (err n M / 64) := by
    obtain ⟨h₁₀,h₁₁,-⟩ := h₃
    have h₁₂ : 9 * err W.ncard (M+2) ≤ err n M / 64 := by
      have hp := pow_le_of_le_one (err_pos n M).le h₁₁ (show (3:ℕ) ≠ 0 by decide)
      linarith [err_pos n M,err_pos W.ncard (M+2)]
    exact le_trans he (mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_right h₁₂ (by positivity)) (by positivity))
  obtain ⟨X,Y,hX,hY,hx,hy,hN,hE⟩ := h₂ M win.M1 G R W S T A hR.size hR.rich hw hW
    hS hT hdis hS' hT' hr' he'
  have hx' : 2 * (power n α * W.ncard) ≤ 2 * (power n α₀ * W.ncard) :=
    mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right
      (power_anti hn (min_le_left _ _)) (by positivity)) (by norm_num)
  exact ⟨X,Y,hX.trans hS,hY.trans hT,hdis.mono hX hY,hx'.trans hx,hx'.trans hy,A,
    hr'.restrict hX hY,hN,hE⟩

theorem get_smalls_u (hs : ∀ α : ℝ, 0 < α →
      ∃ D ξ : ℝ, 0 < D ∧ 0 < ξ ∧ ∀ᶠ n : ℕ in atTop, ∀ M B : ℝ, Win n M B → Blocks C ρ σ M α D ξ n)
    (hm : m ≤ 3) (hα : 0 < α) :
    ∃ D ξ : ℝ, 0 < D ∧ 0 < ξ ∧ ∀ᶠ n : ℕ in atTop, ∀ M B : ℝ, Win n M B →
      Smalls C ρ σ M (m+1) α D ξ n := by
  induction m generalizing α with
  | zero =>
    refine ⟨1,1,by norm_num,by norm_num,?_⟩
    filter_upwards [eventually_gt_atTop (1:ℕ)] with n hn
    intro M B _ V _ G R hR W hw hW
    have h := Family.single W (fun X Y => Crossing G X Y (1 * log n) (power n 1) (err n M))
    exact h.mono (mul_le_of_le_one_left (by positivity) (power_le_one hn hα.le))
      (fun _ _ _ _ _ _ _ h => h)
  | succ m ih =>
    obtain ⟨d,ξ,hd,hξ,hb⟩ := hs (α/2) (by positivity)
    let β := min (α/2) (ξ/4)
    have hβ : 0 < β := by unfold β; positivity
    have hβα : β ≤ α/2 := min_le_left _ _
    have hβξ : β ≤ ξ/4 := min_le_right _ _
    obtain ⟨d',ξ',hd',hξ',ht⟩ := ih (by omega) hβ
    let D := max d d'
    let ζ := min ξ' (ξ/4)
    have hz : 0 < ζ := by unfold ζ; positivity
    have hz' : ζ ≤ ξ/4 := min_le_right _ _
    refine ⟨D,ζ,lt_of_lt_of_le hd (le_max_left _ _),hz,?_⟩
    filter_upwards [hb,ht,power_cost hξ (show (0:ℝ) < 2 by norm_num),
      eventually_gt_atTop (1:ℕ)] with n hb' ht' hc hn
    intro M B win V _ G R hR W hw hW
    have hW' := hW.trans (mul_le_of_le_one_left (by positivity) (power_le_one hn hα.le))
    have hw' := (wide_pos hn σ).trans_le hW'
    have hl := Real.log_nonneg (show 1 ≤ (n : ℝ) by exact_mod_cast hn.le)
    have hblock : Block G W (power n (α/2)) (D * log n) (power n ξ) (err n M) := by
      obtain ⟨S,T,hS,hT,hdis,h₁,h₂,A,hr,he⟩ := hb' M B win G R hR W hw hW'
      exact ⟨S,T,hS,hT,hdis,h₁,h₂,A,hr.mono
        (mul_le_mul_of_nonneg_right (le_max_left _ _) hl),he⟩
    have hloss : power n α ≤ power n β * power n (α/2) := by
      rw [← power_add]
      exact power_anti hn (by linarith)
    have hcost : 2 * power n ξ ≤ power n ζ * power n β := by
      rw [← power_add]
      exact hc.trans (power_anti hn (by linarith))
    refine Small.weaken (hblock.extend hm (power_pos _ _) (power_pos n β)
      (power_le_one hn hβ.le) hw' (err_pos _ _) (power_pos _ _).le (power_pos _ _).le
      hcost ?_) hloss le_rfl le_rfl
    intro U hU hu
    have hu' : wide n σ ≤ power n β * U.ncard := by
      refine hW.trans ((mul_le_mul_of_nonneg_right hloss (by positivity)).trans ?_)
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left hu (power_pos _ _).le
    exact (ht' M B win G R hR U (hU.trans hw) hu').weaken le_rfl
      (mul_le_mul_of_nonneg_right (le_max_right _ _) hl) (power_anti hn (min_le_left _ _))

theorem reassembly_budget_u {H : ℝ} (hρ : 0 < ρ) (hσ : 0 < σ) (hD : 0 < D) (hH : 1 ≤ H) :
    ∀ᶠ n : ℕ in atTop, ∀ M B : ℝ, Win n M B → ∃ (p l : ℝ) (j : ℕ), 0 < p ∧ 0 < l ∧ l ≤ 1 ∧
      100*H*log 8 ≤ l*j ∧
      (n:ℝ)^(1-σ/4) ≤ p * wide n σ * exp (-(l * ((D*(1+(B+4))) * (1 + log (log (log n))) *
        log n * log 2))) ∧
      2*p + (4/ρ) * (err n M ^ 3 / 64) ≤ (err n M / 4)^2 ∧
      Pairing.opRate (log n / 4) j ≤ err n M / 4 := by
  have h₂ := Real.log_pos (show (1:ℝ) < 2 by norm_num)
  have h₈ := Real.log_pos (show (1:ℝ) < 8 by norm_num)
  have hH' : 0 < H := by linarith
  let a := 100 * H * log 8
  have ha : 0 < a := by unfold a; positivity
  let κ := 4 * log 2 * a * (1 + 16 * D * log 2 / σ) + 2 * log 2 + 1
  filter_upwards [eventually_gt_atTop (1:ℕ), loglog_lim.eventually (eventually_ge_atTop (exp 1)),
    loglog_lim.eventually (eventually_ge_atTop (log 12)),
    loglog_lim.eventually (slow_pow 1 (64/σ)), loglog_lim.eventually (slow_pow κ 128),
    (err_vanishes one_pos).eventually (gt_mem_nhds (show 0 < ρ/2 by positivity)),
    (err_vanishes one_pos).eventually (gt_mem_nhds (show (0:ℝ) < 1/16 by norm_num))]
    with n hn hxe h12 hs1 hs2 hδ₁ hδ₂ M B win
  have hbig := win.big
  have hx : 0 < log (log n) := by linarith
  have hx1 : 1 ≤ log (log n) := by linarith
  have ht : 1 ≤ log (log (log n)) := (le_log_iff_exp_le hx).mpr hxe
  have hroot : 1 ≤ √(log (log n)) := Real.one_le_sqrt.mpr hx1
  have hB0 := win.B0
  let D' := D*(1+(B+4))
  have hD' : 0 < D' := by unfold D'; positivity
  let c := min 1 (σ/16 / (D' * log 2))
  have hc : 0 < c := by unfold c; positivity
  have hc' : c ≤ 1 := min_le_left _ _
  have hcost : c * (D' * log 2) ≤ σ/16 :=
    (le_div_iff₀ (by positivity)).mp (min_le_right _ _)
  let K := a / c
  have hK : 0 ≤ K := by unfold K; positivity
  let b := 2 * (2 * K + 1) * log 2
  have hD'' : D' ≤ D * √(log (log n)) := by
    unfold D'
    exact mul_le_mul_of_nonneg_left (by linarith [win.B2]) hD.le
  have hcinv : 1/c ≤ (1 + 16 * D * log 2 / σ) * √(log (log n)) := by
    have hq : 0 ≤ 16 * D * log 2 / σ := by positivity
    have hq' : 16 * D' * log 2 / σ ≤ 16 * D * log 2 / σ * √(log (log n)) := by
      calc
        _ = 16 * log 2 / σ * D' := by ring
        _ ≤ 16 * log 2 / σ * (D * √(log (log n))) := mul_le_mul_of_nonneg_left hD'' (by positivity)
        _ = _ := by ring
    rcases min_choice 1 (σ/16 / (D' * log 2)) with h|h
    · have : c = 1 := h
      rw [this]
      nlinarith
    · have he : 1/c = 16 * D' * log 2 / σ := by
        rw [show c = σ/16 / (D' * log 2) from h]; field_simp
      rw [he]
      linarith
  have hbM : b + M ≤ κ * √(log (log n)) := by
    have hKle : K ≤ a * ((1 + 16 * D * log 2 / σ) * √(log (log n))) := by
      unfold K
      rw [div_eq_mul_one_div]
      exact mul_le_mul_of_nonneg_left hcinv ha.le
    have h3 := mul_le_mul_of_nonneg_left hKle (show 0 ≤ 4*log 2 by positivity)
    have h4 := mul_le_mul_of_nonneg_left hroot (show 0 ≤ 2*log 2 by positivity)
    unfold b κ
    linarith [win.M2]
  have hsize : 64/σ ≤ exp (log (log n)) / log (log n) ^ M := by
    rw [le_div_iff₀ (by positivity)]
    exact hs1 M (by linarith [win.M2])
  have hrate : 128 ≤ exp (log (log n)) / log (log n) ^ (b+M) := by
    rw [le_div_iff₀ (by positivity)]
    exact hs2 _ hbM
  have hlog : log 12 ≤ log (log n)^M := h12.trans (by
    simpa using Real.rpow_le_rpow_of_exponent_le hx1 win.M1)
  have he := err_le hx1 win.M1
  have hδ : exp (-(log (log n)^M)) ≤ ρ/2 := he.trans hδ₁.le
  have hδ' : exp (-(log (log n)^M)) ≤ 1/16 := he.trans hδ₂.le
  obtain ⟨l,j,hl,hl',hj,hlc,hpow⟩ := dynamic_depth ht hx hK hc hc'
  refine ⟨exp (-4 * log (log n)^M), l, j, exp_pos _, hl, hl', ?_,
    dynamic_size hn hσ hcost hsize hx hlc, dynamic_mass hρ hδ hδ', ?_⟩
  · have : c * K = a := by unfold K; field_simp
    rw [this] at hj
    exact hj
  exact dynamic_rate (b := b) hx hlog
    (Real.exp_log (Real.log_pos (show 1 < (n:ℝ) by exact_mod_cast hn))) hrate hpow

theorem get_ordinary_u {H : ℝ} (hg : Ent.GGMT 2 H) (hH : 1 ≤ H)
    (hC : 0 < C) (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4) :
    ∀ᶠ n : ℕ in atTop, ∀ M B : ℝ, Win n M B →
      ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V),
      Context G R n C ρ σ → ∀ S ⊆ R, (n : ℝ) ^ (1 - σ/32) ≤ (S.ncard : ℝ) →
      Ordinary G S ⌈(log (log n))^B⌉₊ (exp (-(log n / log (log n))) * S.ncard)
        (err n M) := by
  obtain ⟨D,hD,hs⟩ := local_tau_u hC hρ hρ' hσ hσ'
  filter_upwards [hs,affine_tiles hρ hσ hσ' hg hH,reassembly_budget_u hρ hσ hD hH,
    step_cost_u,eventually_gt_atTop (1:ℕ),
    (wide_lim hσ').eventually (eventually_ge_atTop 4),
    loglog_lim.eventually (eventually_ge_atTop ((σ/32)⁻¹))] with
    n hs' htl hbd hc₀ hn hw h₁
  intro M B win V _ G R hR S hS hS'
  have hB := win.B0
  have hM : 0 < M := by linarith [win.M1]
  have h : 2 ≤ log (log n) := by linarith [win.big]
  have hc := hc₀ B win.B2
  have he (w : ℕ) (hw : wide n σ ≤ w) := error_window_u (w := w) hM
    (by linarith [win.M2,win.root]) (by linarith [win.big]) (loglog_window hσ' hn hw)
  have hlog : 0 < log (log n) := lt_of_lt_of_le (by norm_num) h
  have hstep : 0 < step B n := by unfold step; positivity
  have hex : (log (log n))⁻¹ ≤ σ/32 := (inv_le_comm₀ hlog (by positivity)).mpr h₁
  have hwide := density_wide hn hB h hex hS'
  have hsplit : ∀ W ⊆ R, wide n σ ≤ (W.ncard:ℝ) →
      HasSplit G W (power n (step B n)) (allowance D B n) (err n M ^ 3 / 2000) := by
    intro W hWR hsize
    have hw' : 4 ≤ (W.ncard:ℝ) := hw.trans hsize
    have hwn : W.ncard ≤ n := (Set.ncard_le_ncard hWR).trans_eq hR.size
    have hh := hs' M B win G R hR.size hR.rich hR.bound W hWR (by rw [hR.size]; exact hsize)
    obtain ⟨g₁,_,g₂,g₃⟩ := he W.ncard hsize
    have ht : tau B W.ncard ≤ step B n := tau_le_step_u hB
      (by linarith [win.B2,win.root]) (loglog_window hσ' hn hsize)
    have ht' : 0 < tau B W.ncard := by
      have : 0 < log (log W.ncard) := by linarith
      unfold tau
      positivity
    have ht'' : tau B W.ncard ≤ 1 := by
      unfold tau
      exact Real.rpow_le_one_of_one_le_of_nonpos g₃ (by linarith)
    have h₆ := side_compare (κ := step B n/2) (d := tau B W.ncard/64) hw' hwn
      (by positivity) (by linarith) (by linarith)
    have h₇ := side_compare (κ := step B n/2) (d := tau B W.ncard/16) hw' hwn
      (by positivity) (by linarith) (by linarith)
    have hc := mul_le_mul_of_nonneg_right hc (show 0 ≤ (W.ncard : ℝ) by positivity)
    rw [mul_assoc] at hc
    refine ⟨_,_,h₆.1,h₇.1,hc.trans h₆.2,hc.trans h₇.2,?_⟩
    obtain ⟨X,Y,hX,hY,hx,hy,A,hr,hE⟩ := hh
    refine ⟨X,Y,hX,hY,hx,hy,A,hr.mono (rank_cost hB hD g₃ hw' hwn),?_⟩
    exact le_trans hE (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
      (show err W.ncard (M+2) ≤ err n M ^ 3 / 2000 by linarith) (by positivity)) (by positivity))
  have hc' := iter_classes (power_pos n (step B n)) (power_le_one hn hstep.le)
    (show 0 < err n M ^ 3 / 2000 by have := err_pos n M; positivity) hsplit hS hwide
  refine Family.mono hc' (mul_le_mul_of_nonneg_right (total_cost hn hB h) (by positivity)) ?_
  rintro X hX Y hY hd hx hy ⟨A,hr,hE⟩
  have hδ := err_pos n M
  have hE' : MeanLE G X Y A (err n M ^ 3 / 64) := by
    exact le_trans hE (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
      (show 18 * (err n M ^ 3 / 2000) ≤ err n M ^ 3 / 64 by linarith [pow_pos hδ 3])
      (by positivity)) (by positivity))
  have hn' : NormLE X Y (sign A) (err n M / 2) := by
    obtain ⟨p,l,j,hp,hl,hl',hj,hsize,hκ,hcost⟩ := hbd M B win
    have htiles := htl hR.size hR.rich (hX.trans hS) (hY.trans hS) hr hE' hl hl' hj hp hκ le_rfl
      (hsize.trans (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (hwide.trans hx) hp.le)
        (exp_pos _).le))
      (hsize.trans (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (hwide.trans hy) hp.le)
        (exp_pos _).le))
    apply (htiles.norm (by unfold Pairing.opRate; positivity) (sq_nonneg _)).mono
    rw [Real.sqrt_sq (by positivity)]
    linarith
  have h₁' := (he n (by
    unfold wide
    exact Real.rpow_le_self_of_one_le (by exact_mod_cast hn.le) (by linarith))).2.1
  have hE'' : MeanLE G X Y A (err n M ^ 2 / 16) := by
    exact le_trans hE' (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
      (show err n M ^ 3 / 64 ≤ err n M ^ 2 / 16 by
        nlinarith [mul_le_mul_of_nonneg_left h₁' (sq_nonneg (err n M))])
      (by positivity)) (by positivity))
  apply (hn'.actual (by positivity) hE'').mono
  rw [Real.sqrt_div (by positivity), Real.sqrt_sq hδ.le,
    (show √(16 : ℝ) = 4 by norm_num)]
  linarith

/-- `PoolLemma` con `D, ξ, N₀` elegidos antes que `M, B`. -/
theorem pool_uniform (hC : 0 < C) (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4) :
    ∃ D ξ : ℝ, 0 < D ∧ 0 < ξ ∧ ∃ N₀ : ℕ, ∀ n ≥ N₀, ∀ M B : ℝ, 1 ≤ M → 0 < B →
      2*(M+2) ≤ √(log (log n)) → 2*(B+4) ≤ √(log (log n)) →
      ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V), R.ncard = n →
      Rich.IsRich G R ρ σ →
      (∀ S ⊆ R, Regular G S → (S.ncard : ℝ) ≤ C * log R.ncard) →
      Conclusion G R σ D ξ M B (exp (-(log n / log (log n)))) := by
  obtain ⟨H,hH,hg⟩ : ∃ H : ℝ, 1 ≤ H ∧ Ent.GGMT 2 H :=
    ⟨Residue.entropyConstant 2, Residue.entropyConstant_ge le_rfl, Marton.ggmt (by decide)⟩
  obtain ⟨D,ξ,hD,hξ,hsm⟩ := get_smalls_u (C := C) (ρ := ρ) (σ := σ)
    (fun a ha => get_blocks_u hg hH hC hρ hρ' hσ hσ' ha)
    (show 3 ≤ (3:ℕ) by rfl) (show 0 < σ/1024 by positivity)
  obtain ⟨N₀,hN₀⟩ := eventually_atTop.1 ((hsm.and (get_ordinary_u hg hH hC hρ hρ' hσ hσ')).and
    (eventually_gt_atTop (1:ℕ)))
  refine ⟨D,ξ,hD,hξ,N₀,?_⟩
  intro n hN M B hM hB hM' hB' V _ G R hR hr hb
  obtain ⟨⟨hsm',hord⟩,hn⟩ := hN₀ n hN
  have win : Win n M B := ⟨hM,hB,by linarith,by linarith⟩
  have hctx : Context G R n C ρ σ := ⟨hR,hr,hb⟩
  constructor
  · have ht : wide n σ ≤ power n (σ/1024) * R.ncard := by
      rw [hR,power_mul_card hn]
      exact Real.rpow_le_rpow_of_exponent_le (by exact_mod_cast hn.le) (by linarith)
    have hfour := hsm' M B win G R hctx R (Set.Subset.refl _) ht
    unfold Small at hfour
    rw [hR,power_mul_card hn] at hfour
    rw [hR]
    exact hfour
  · rw [hR]
    exact hord M B win G R hctx

/-- La forma cualitativa reordenada: `∃ D ξ, ∀ M B, ∀ᶠ n`. `PoolLemma` dice `∀ M B, ∃ D ξ, ∀ᶠ n`. -/
theorem pool_reordered (hC : 0 < C) (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4) :
    ∃ D ξ : ℝ, 0 < D ∧ 0 < ξ ∧ ∀ M B : ℝ, 1 ≤ M → 0 < B → ∀ᶠ n : ℕ in atTop,
      ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V), R.ncard = n →
      Rich.IsRich G R ρ σ →
      (∀ S ⊆ R, Regular G S → (S.ncard : ℝ) ≤ C * log R.ncard) →
      Conclusion G R σ D ξ M B (exp (-(log n / log (log n)))) := by
  obtain ⟨D,ξ,hD,hξ,N₀,h⟩ := pool_uniform hC hρ hρ' hσ hσ'
  refine ⟨D,ξ,hD,hξ,fun M B hM hB => ?_⟩
  have hs : Tendsto (fun n : ℕ => √(log (log n))) atTop atTop :=
    Real.tendsto_sqrt_atTop.comp loglog_lim
  filter_upwards [eventually_ge_atTop N₀, hs.eventually (eventually_ge_atTop (2*(M+2))),
    hs.eventually (eventually_ge_atTop (2*(B+4)))] with n h₀ h₁ h₂
  exact h n h₀ M B hM hB h₁ h₂

#print axioms pool_uniform
#print axioms pool_reordered
end
end Bounty.Regular82.Pool

#print axioms Bounty.Regular82.Update.slow_tiny
#print axioms Bounty.Regular82.Pool.tau_le_step_u
#print axioms Bounty.Regular82.Pool.error_window_u
#print axioms Bounty.Regular82.Update.trials_const
