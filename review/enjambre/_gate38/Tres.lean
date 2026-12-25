import Conjectures.Erdos.P82.Part036
/-! Encargo 38 (24/12/2026). Los tres recortes en un solo archivo, hasta el teorema final. Sin gate.
* 03, extracción simultánea: `Pool.four_at_once` (de `Flat03`), con `D, ξ, N₀` elegidos antes que `M, B`.
* 02, testigo logarítmico: `Gate15.choose_sparse_log` y su cadena (de `Cadena15`).
* 01, `b = b(C)`: `Gate19.tilt_window_b` (de `TiltB`). El espacio `Tres` repite los lemas de la fuente que dependen de
  `tol`, con el exponente 80 cambiado por `Par.b`: 72 = b-8, 56 = b-24, 32 = b-48, 82 = b+2, 83 = b+3, 325 = 4b+5,
  820 = 10b+20, 840 = 10b+40, 1098..1100 = 10b+298..10b+300. `b` se elige en `Tres.exclude`. -/
set_option linter.all false
set_option linter.constructorNameAsVariable false
set_option maxRecDepth 8000
set_option maxHeartbeats 1000000
-- ===== RECORTE 03 (y Trials uniforme en los exponentes) =====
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
theorem const_split (hC : 0 < C) (hρ : 0 < ρ) (hρ' : ρ < 1/4)
    (hσ : 0 < σ) (hσ' : σ < 1/4) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ n : ℕ in atTop, ∀ M B : ℝ, Win n M B → ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V),
      Context G R n C ρ σ → ∀ W ⊆ R, wide n σ ≤ W.ncard →
        HasSplit G W (power n (σ/16384)) (D * log n) (err n M ^ 3 / 2000) := by
  have ht : 0 < σ/2048 := by positivity
  obtain ⟨D, hD, hsp⟩ := local_const_u hC hρ hρ' hσ hσ' ht (show σ/2048 ≤ σ/4 by linarith)
  have hd : 0 < D * (1 + log (1 / (σ/2048))) := by
    have h := Real.log_nonneg (show 1 ≤ 1 / (σ/2048) by rw [le_div_iff₀ ht]; linarith)
    positivity
  refine ⟨_, hd, ?_⟩
  filter_upwards [hsp, eventually_gt_atTop (1:ℕ),
    power_cost (show 0 < σ/16384 by positivity) (show (0:ℝ) < 6 by norm_num),
    (wide_lim hσ').eventually (eventually_ge_atTop 4)] with n h₁ hn1 h₄ h₅
  intro M B hwin
  have h₃ : ∀ w : ℕ, wide n σ ≤ w → _ := fun w hw => error_window_u (w := w)
    (show 0 < M by linarith [hwin.M1]) (by linarith [hwin.M2,hwin.root])
    (by linarith [hwin.big]) (loglog_window hσ' hn1 hw)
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
    h₁ M B hwin G R hR.size hR.rich hR.bound W hw (by rw [hR.size]; exact hW)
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
theorem four_at_once (hg : Ent.GGMT 2 H) (hH : 1 ≤ H)
    (hC : 0 < C) (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ n : ℕ in atTop, ∀ M B : ℝ, Win n M B → ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V),
      Context G R n C ρ σ →
      Four G R ((n:ℝ)^(1 - σ/1024)) (D * log n) (power n (xi H σ D)) (err n M) := by
  obtain ⟨D, hD, hsplit⟩ := const_split hC hρ hρ' hσ hσ'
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
    (err_vanishes (M := 1) one_pos).eventually (gt_mem_nhds hρ),
    (err_vanishes (M := 1) one_pos).eventually (gt_mem_nhds (show (0:ℝ) < 1/1000 by norm_num))]
    with n hsp₀ hdich hn hcost hrate he₁₀ he₂₀
  intro M B hwin
  have hsp := fun {V : Type} [Fintype V] => @hsp₀ M B hwin V _
  have hle := err_le (n := n) (by linarith [hwin.big]) hwin.M1
  have he₁ := hle.trans_lt he₁₀
  have he₂ := hle.trans_lt he₂₀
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


/-- `PoolLemma` con `D`, `ξ = xi H σ D` y `N₀` elegidos antes que `M, B`. -/
theorem pool_flat_uniform (hg : Ent.GGMT 2 H) (hH : 1 ≤ H) :
    ∀ C ρ σ : ℝ, 0 < C → 0 < ρ → ρ < 1/4 → 0 < σ → σ < 1/4 →
    ∃ D : ℝ, 0 < D ∧ ∃ N₀ : ℕ, ∀ n ≥ N₀, ∀ M B : ℝ, Win n M B →
      ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V), R.ncard = n →
      Rich.IsRich G R ρ σ →
      (∀ S ⊆ R, Regular G S → (S.ncard : ℝ) ≤ C * log R.ncard) →
      Conclusion G R σ D (xi H σ D) M B (exp (-(log n / log (log n)))) := by
  intro C ρ σ hC hρ hρ' hσ hσ'
  obtain ⟨D, hD, h4⟩ := four_at_once hg hH hC hρ hρ' hσ hσ'
  obtain ⟨N₀, hN₀⟩ := eventually_atTop.1 (h4.and (get_ordinary_u hg hH hC hρ hρ' hσ hσ'))
  refine ⟨D, hD, N₀, ?_⟩
  intro n hn M B hwin V _ G R hR hr hb
  obtain ⟨hfour, hord⟩ := hN₀ n hn
  have hctx : Context G R n C ρ σ := ⟨hR, hr, hb⟩
  constructor
  · rw [hR]
    exact hfour M B hwin G R hctx
  · rw [hR]
    exact hord M B hwin G R hctx
theorem win_eventually {M B : ℝ} (hM : 1 ≤ M) (hB : 0 < B) : ∀ᶠ n : ℕ in atTop, Win n M B := by
  have hs : Tendsto (fun n : ℕ => √(log (log n))) atTop atTop :=
    Real.tendsto_sqrt_atTop.comp loglog_lim
  filter_upwards [hs.eventually (eventually_ge_atTop (2*(M+2))),
    hs.eventually (eventually_ge_atTop (2*(B+4)))] with n h₁ h₂
  exact ⟨hM, hB, by linarith, by linarith⟩
end
end Bounty.Regular82.Pool
-- ===== RECORTE 02 =====
namespace Bounty.Regular82.Gate15
noncomputable section
def peso (A δ : ℝ) : ℝ := (1 + 4000*A/δ)^(40000:ℕ)
section
open Real
open scoped Classical
theorem choose_sparse_log {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) :
    ∃ α : ℝ, 0 < α ∧ exp (2*δ/α) = peso A δ ∧ ∀ L : ℝ, 0 ≤ L →
      ∃ d : ℝ, 0 ≤ d ∧ 2 * A * L * exp (-d) + 10 * (⌊α * L⌋₊ : ℝ) * d ≤ δ * L / 1000 := by
  have hx : 0 < 4000*A/δ := by positivity
  have hx1 : 0 < 1 + 4000*A/δ := by linarith
  let d := log (1 + 4000*A/δ)
  have hd : 0 < d := log_pos (by linarith)
  let α := δ / (20000 * d)
  have hα : 0 < α := by unfold α; positivity
  refine ⟨α, hα, ?_, fun L hL => ⟨d, hd.le, ?_⟩⟩
  · have h : 2*δ/α = (40000:ℕ) * d := by unfold α; push_cast; field_simp; ring
    rw [h, exp_nat_mul, exp_log hx1, peso]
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
section
open Finset Filter Real Spectrum Support82
open scoped Classical
theorem choose_delta_exp {ξ : ℝ} (g : ℕ) (hξ : 0 < ξ) :
    ∃ δ : ℝ, δ = ξ/100/(g+1) ∧ 0 < δ ∧ δ ≤ ξ / 100 ∧ g * δ ≤ ξ / 100 := by
  refine ⟨ξ / 100 / (g + 1), rfl, by positivity, ?_, ?_⟩
  · exact div_le_self (by positivity) (by simp)
  · rw [← mul_div_assoc, div_le_iff₀ (by positivity)]
    linarith only [hξ]

theorem choose_budget_log {A ξ δ : ℝ} {g : ℕ} (hA : 0 < A) (hξ : 0 < ξ) (hδ : 0 < δ) (hd : δ ≤ ξ / 100)
    (hg : g * δ ≤ ξ / 100) :
    ∃ (α : ℝ) (u : ℕ), 0 < α ∧ exp (2*δ/α) = peso A δ ∧ ∀ᶠ L : ℝ in atTop, Budget A ξ δ L g u ⌊α * L⌋₊ := by
  obtain ⟨α, hα, he, hs⟩ := choose_sparse_log hA hδ
  obtain ⟨u, hu⟩ := exists_nat_ge ((12 * A + 2 * ξ) / ξ)
  refine ⟨α, u, hα, he, ?_⟩
  filter_upwards [eventually_ge_atTop (1 : ℝ), eventually_ge_atTop (2 / α),
    linear_exp hξ (2 * A + 1), eventually_poly hA u] with L hL hαL hl hp
  refine ⟨hA, hξ, hδ, hd, hg, (div_le_iff₀ hξ).mp hu, hL,
    Nat.le_floor ?_, hs L (zero_le_one.trans hL), ?_, hp⟩
  · push_cast
    rw [mul_comm]
    exact (div_le_iff₀ hα).mp hαL
  · linarith only [hl]
end
section
open Real Filter Scale CBS Arc
open scoped Classical
theorem choose_width_log {A δ α : ℝ} (hA : 0 < A) (hδ : 0 < δ) (hα : 0 < α) (g : ℕ)
    (hw₀ : exp (2*δ/α) = peso A δ) :
    ∃ T σ η : ℝ, 0 ≤ T ∧ 0 < σ ∧ 0 < η ∧ exp T = peso A δ ∧ σ = δ^2 / (320000 * A * (peso A δ + g)^2) ∧
      η = δ / (800 * A * (peso A δ + g)) ∧
      ∀ L k R w : ℝ, 0 ≤ L → 0 ≤ k → k ≤ 2*A*L → R ≤ σ*L → w ≤ k*η →
        2*(δ*L) ≤ ((⌊α * L⌋₊ + 1 : ℕ):ℝ)*T ∧
        exp T * (w + √(k * (σ * L))) ≤ δ*L/4 ∧
        (g:ℝ) * (w + √(k * R)) ≤ δ*L/200 := by
  let T := 2*δ/α
  let y := δ / (200 * (exp T + g))
  let σ := y^2 / (8*A)
  let η := y / (4*A)
  have hy : 0 < y := by unfold y; positivity
  have hσ : 0 < σ := by unfold σ; positivity
  have hη : 0 < η := by unfold η; positivity
  have hT : 0 ≤ T := by unfold T; positivity
  refine ⟨T,σ,η,hT,hσ,hη,hw₀,?_,?_,?_⟩
  · rw [← hw₀]; unfold σ y T; field_simp; ring
  · rw [← hw₀]; unfold η y T; field_simp; ring
  intro L k R w hL hk hk' hr hw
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

end
end
end Bounty.Regular82.Gate15
-- ===== RECORTE 01 =====
namespace Gate19
open Real Filter Bounty.Regular82 Bounty.Regular82.Scale
noncomputable section

/-- `tol` con `b` en lugar de 80. -/
def tolB (b : ℕ) (A L : ℝ) := A * L / (log (A * L)) ^ b

theorem tolB_eighty (A L : ℝ) : tolB 80 A L = tol A L := rfl

theorem tolB_le {A L : ℝ} (b : ℕ) (hA : 1 ≤ A) (hL : 0 < L) (he : 0 < log L) :
    tolB b A L ≤ A * raw L b := by
  have ha := lt_of_lt_of_le zero_lt_one hA
  have he' := Real.log_le_log hL (le_mul_of_one_le_left hL.le hA)
  unfold tolB raw
  rw [← mul_div_assoc]
  exact div_le_div_of_nonneg_left (by positivity) (by positivity) (pow_le_pow_left₀ he.le he' _)

/-- Umbral absoluto `L ≥ exp (exp 1)`: ni `A` ni `η` entran en él, sólo en `b`. -/
theorem tilt_window_b {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) (p : ℕ) (hp : log (6*A/η) ≤ p)
    {L : ℝ} (hL : exp (exp 1) ≤ L) (h : ℝ)
    (hh : |h - (senders L : ℝ)/2| ≤ 3 * tolB (24+p) A L) :
    |2 * (h / (senders L : ℝ)) - 1| ≤ η := by
  have hA' := zero_lt_one.trans_le hA
  have hL0 : 0 < L := (exp_pos _).trans_le hL
  have hl : exp 1 ≤ log L := (le_log_iff_exp_le hL0).mpr hL
  have he : 0 < log L := (exp_pos _).trans_le hl
  have hη' : 6*A/η ≤ log L ^ p := by
    calc
      _ = exp (log (6*A/η)) := (exp_log (by positivity)).symm
      _ ≤ exp ((p:ℝ) * 1) := exp_le_exp.mpr (by linarith)
      _ = exp 1 ^ p := exp_nat_mul 1 p
      _ ≤ _ := pow_le_pow_left₀ (exp_pos _).le hl _
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by unfold raw; positivity) (senders_low L)
  refine (CBS.tilt_angle ht hh).trans ((div_le_iff₀ ht).mpr ?_)
  calc
    _ ≤ (6*A) * raw L (24+p) := by linarith only [tolB_le (24+p) hA hL0 he]
    _ ≤ (log L ^ p * η) * raw L (24+p) :=
      mul_le_mul_of_nonneg_right ((div_le_iff₀ hη).mp hη') (by unfold raw; positivity)
    _ = η * raw L 24 := by unfold raw; rw [pow_add]; field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (senders_low L) hη.le

end
end Gate19
-- ===== CADENA CON EXPONENTE b =====
namespace Tres
open Bounty.Regular82.Gate15 (peso choose_delta_exp choose_budget_log choose_width_log)
/-- El exponente de `tol`, 80 en la fuente. -/
class Par where
  b : ℕ
  hb : 80 ≤ b
macro "dec" : tactic => `(tactic| first | decide | (have := Par.hb; omega))
/-- El exponente que pide una ventana de inclinación de razón `x = 6A/η`. -/
noncomputable def bexp (x : ℝ) : ℕ := 24 + ⌈max 0 (Real.log x)⌉₊
namespace Arc
end Arc
namespace CBS
end CBS
namespace Condition
end Condition
namespace Condition.Caps
end Condition.Caps
namespace Ent
end Ent
namespace MarkedQC
end MarkedQC
namespace Post
end Post
namespace Post.Envelope
end Post.Envelope
namespace Post.Parameters
end Post.Parameters
namespace Scale
end Scale
namespace ScaleCB
end ScaleCB
namespace ScaleCB.Ready
end ScaleCB.Ready
namespace Support82
end Support82
namespace Tilt
end Tilt
namespace Tilt.SuiteScale
end Tilt.SuiteScale
namespace Trace
end Trace
namespace Trace.Slack
end Trace.Slack
variable [Par]
-- Part003

section SourceScaleDefs
namespace Scale
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Real Filter
noncomputable section
def tol (A L : ℝ) := A * L / (log (A * L)) ^ Par.b
end
end Scale
end SourceScaleDefs
section SourceScaleRatios
namespace Scale
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Real Filter
variable {A L k c : ℝ}
omit [Par] in
theorem raw_shift {L : ℝ} (he : 0 < log L) {k p : ℕ} (h : k ≤ p) :
    log L ^ (p-k) * raw L p = raw L k := by
  have e : log L ^ p = log L ^ (p-k) * log L ^ k := by rw [← pow_add, Nat.sub_add_cancel h]
  have h1 : 0 < log L ^ (p-k) := by positivity
  have h2 : 0 < log L ^ k := by positivity
  unfold raw
  rw [e]
  field_simp
theorem tol_le (hA : 1 ≤ A) (hL : 0 < L) (he : 0 < log L) :
    tol A L ≤ A * raw L Par.b := by
  have ha := lt_of_lt_of_le zero_lt_one hA
  have he' := Real.log_le_log hL (le_mul_of_one_le_left hL.le hA)
  unfold tol raw
  rw [← mul_div_assoc]
  exact div_le_div_of_nonneg_left (by positivity) (by positivity) (pow_le_pow_left₀ he.le he' _)
theorem window (hA : 1 ≤ A) (hL : 0 < L) (he : 0 < log L) (he' : 4 ≤ log L ^ Par.b)
    (hk : |k - A * L| ≤ tol A L) : A / 2 * L < k ∧ k ≤ 2 * A * L := by
  have ha := lt_of_lt_of_le zero_lt_one hA
  have h1 : tol A L ≤ A * L / 4 := by
    apply le_trans (tol_le hA hL he)
    rw [raw, ← mul_div_assoc]
    exact div_le_div_of_nonneg_left (by positivity) (by norm_num) he'
  have hp : 0 < A * L := by positivity
  obtain ⟨hm, hp'⟩ := abs_le.mp hk
  constructor <;> linarith only [hm, hp', h1, hp]
theorem count_tolerance (hA : 1 ≤ A) (hL : 0 < L) (he : 0 < log L)
    (hraw : 1 ≤ raw L Par.b) (he' : 4 * A ^ 2 ≤ log L ^ (Par.b-48))
    (hk : k ≤ 2 * A * L) :
    k * (1 + tol A L) ≤ (senders L : ℝ) ^ 2 := by
  have ha := lt_of_lt_of_le zero_lt_one hA
  have hAL : 0 < log (A * L) := he.trans_le (Real.log_le_log hL (le_mul_of_one_le_left hL.le hA))
  have ht : 0 ≤ tol A L := by unfold tol; positivity
  have h1 : 1 + tol A L ≤ 2 * A * raw L Par.b := by
    have ham := (one_le_mul_of_one_le_of_one_le hA hraw)
    linarith only [tol_le hA hL he, ham]
  calc
    _ ≤ 2 * A * L * (2 * A * raw L Par.b) := mul_le_mul hk h1 (by positivity) (by positivity)
    _ = (4 * A ^ 2) * (L * raw L Par.b) := by ring
    _ ≤ log L ^ (Par.b-48) * (L * raw L Par.b) :=
      mul_le_mul_of_nonneg_right he' (by unfold raw; positivity)
    _ = L * (log L ^ (Par.b-48) * raw L Par.b) := by ring
    _ = raw L 24 ^ 2 := by rw [raw_shift he (by dec)]; unfold raw; field_simp
    _ ≤ _ := pow_le_pow_left₀ (by unfold raw; positivity) (senders_low L) _
end Scale
end SourceScaleRatios
section SourceScaleBudget
namespace Scale
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Real Filter
theorem half_tolerance {L k A : ℝ} (hA : 1 ≤ A) (hL : 0 < L)
    (ht : 0 < (senders L : ℝ)) (ht' : 4 * (senders L : ℝ) ≤ L)
    (hk : A / 2 * L < k) (hs : k * (1 + tol A L) ≤ (senders L : ℝ)^2) :
    1 + tol A L < (senders L : ℝ)/2 := by
  have hk' : 2 * (senders L : ℝ) < k := by
    linarith only [ht', hk, le_mul_of_one_le_left hL.le hA]
  have hδ : 0 < 1 + tol A L := by
    have ha := zero_lt_one.trans_le hA
    have h1 : (1:ℝ) ≤ senders L := by exact_mod_cast (show 0 < senders L by exact_mod_cast ht)
    have hAL : 0 < log (A * L) := log_pos (by linarith [le_mul_of_one_le_left hL.le hA])
    unfold tol
    positivity
  apply lt_of_mul_lt_mul_left _ ht.le
  linarith only [hs, mul_lt_mul_of_pos_right hk' hδ]
theorem budget_strict (A c : ℝ) (hA : 1 ≤ A) (hc : 0 < c) :
    ∀ᶠ L : ℝ in atTop, ∀ (k u : ℕ) (α β D ε : ℝ),
      |(k : ℝ) - A * L| ≤ tol A L → (u : ℝ) ≤ L ^ 3 →
      α ≤ 1 / 8 → β ≤ 1 / L ^ 2 → D ≤ (c * width L) ^ 2 / 128 →
      0 ≤ ε → ε ≤ 1 / L ^ 6 →
      0 < senders L ∧ 0 < c * width L ∧ (A / 2) * L < k ∧
      1 + tol A L < (senders L : ℝ) / 2 ∧
      (k : ℝ) * (1 + tol A L) ≤ (senders L : ℝ)^2 ∧
      4 * (senders L : ℝ) ≤ (c * width L)^2 ∧
      Moment.cost (senders L) k u α β D ε (c * width L / 2) < 1 := by
  filter_upwards [eventually_ge_atTop (16 : ℝ), eventually_ge_atTop (32 * A),
    tendsto_log_atTop.eventually (eventually_gt_atTop 0),
    log_power_large Par.b (by dec) 4, log_power_large 24 (by dec) 8,
    log_power_large (Par.b-48) (by dec) (4 * A ^ 2),
    log_power_large 8 (by dec) (512 * A / c ^ 2),
    (raw_tendsto 24).eventually (eventually_ge_atTop 2),
    (raw_tendsto Par.b).eventually (eventually_ge_atTop 1),
    width_tendsto.eventually (eventually_gt_atTop 0)] with
      L hL hLA he he80 he24 he32 he8 hr24 hr80 hq
  intro k u α β D ε hk hu hα hβ hD hε hε'
  have hp : 0 < L := by linarith only [hL]
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by linarith only [hr24]) (senders_low L)
  have ht' := t_small hp hr24 he24
  have htL : (senders L : ℝ) ≤ L := by linarith only [ht, ht']
  have hR : 0 < c * width L := by positivity
  obtain ⟨hk1, hk2⟩ := window hA hp he he80 hk
  have hk' : (k : ℝ) ≤ L ^ 2 / 16 := by
    linarith only [hk2, mul_le_mul_of_nonneg_right hLA hp.le]
  have hk0 : 1 ≤ (k : ℝ) := by
    linarith only [hk1, hL, le_mul_of_one_le_left hp.le hA]
  have hs := count_tolerance hA hp he hr80 he32 hk2
  have hkt := ratio_small hA hc hp he hr24 hk2 (Nat.cast_nonneg k) he8
  have hkt' := le_mul_of_one_le_left ht.le hk0
  have hR' : 128 ≤ (c * width L)^2 := by
    linarith only [hkt, hkt', hr24, senders_low L]
  exact ⟨by exact_mod_cast ht, hR, hk1, half_tolerance hA hp ht ht' hk1 hs, hs,
    by linarith only [hkt, hkt', ht],
    cost_lt hL ht.le htL (Nat.cast_nonneg k) hk' hu hR hR' hkt hα hβ hD hε hε'⟩
theorem budget (A c : ℝ) (hA : 1 ≤ A) (hc : 0 < c) :
    ∀ᶠ L : ℝ in atTop, ∀ (k u : ℕ) (α β D ε : ℝ),
      |(k : ℝ) - A * L| ≤ tol A L → (u : ℝ) ≤ L ^ 3 →
      α ≤ 1 / 8 → β ≤ 1 / L ^ 2 → D ≤ (c * width L) ^ 2 / 128 →
      0 ≤ ε → ε ≤ 1 / L ^ 6 →
      0 < senders L ∧ 0 < c * width L ∧ (A / 2) * L < k ∧
      1 + tol A L ≤ (senders L : ℝ) / 2 ∧
      (k : ℝ) * (1 + tol A L) ≤ (senders L : ℝ)^2 ∧
      4 * (senders L : ℝ) ≤ (c * width L)^2 ∧
      Moment.cost (senders L) k u α β D ε (c * width L / 2) < 1 := by
  filter_upwards [budget_strict A c hA hc] with L hw
  intro k u α β D ε hk hu hα hβ hD hε hε'
  obtain ⟨ht, hR, hk', hd, hs⟩ := hw k u α β D ε hk hu hα hβ hD hε hε'
  exact ⟨ht, hR, hk', hd.le, hs⟩
end Scale
end SourceScaleBudget
section SourceScaleError
namespace Scale
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Real Filter
variable {L : ℝ}
theorem exp_edit (hL : 0 < L) (he : 4 ≤ log L) :
    exp (-(log L)^(10*Par.b+298) / 2) ≤ 1 / L ^ 2 := by
  have h1 := he.trans (le_self_pow₀ (show 1 ≤ log L by linarith only [he])
    (by dec : (10*Par.b+297) ≠ (0 : ℕ)))
  calc
    _ ≤ exp (-(2 * log L)) := by
      apply exp_le_exp.mpr
      rw [pow_succ]
      linarith only [mul_le_mul_of_nonneg_right h1 (show 0 ≤ log L by linarith only [he])]
    _ = _ := by rw [exp_neg, two_mul, exp_add, exp_log hL, sq, one_div]
theorem edit_scales :
    ∀ᶠ L : ℝ in atTop, exp (-(log L)^(10*Par.b+298)) ≤ 1 / 8 ∧
      exp (-(log L)^(10*Par.b+298) / 2) ≤ 1 / L ^ 2 := by
  filter_upwards [eventually_ge_atTop (8 : ℝ),
    tendsto_log_atTop.eventually (eventually_ge_atTop 4)] with L hL he
  have he' := exp_edit (show 0 < L by linarith only [hL]) he
  refine ⟨?_, he'⟩
  calc
    _ ≤ exp (-(log L)^(10*Par.b+298) / 2) := by
      apply exp_le_exp.mpr
      have hs : 0 ≤ log L ^ (10*Par.b+298) := by positivity
      linarith only [hs]
    _ ≤ _ := he'.trans (one_div_le_one_div_of_le (by norm_num)
      (hL.trans (le_self_pow₀ (by linarith only [hL]) (by dec))))
end Scale
end SourceScaleError
section SourceScaleFinish
namespace Scale
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Real Filter
theorem finish_budget (A c : ℝ) (hA : 1 ≤ A) (hc : 0 < c) :
    ∀ᶠ L : ℝ in atTop, ∀ (k : ℕ) (α β D η ε σ : ℝ),
      |(k : ℝ) - A * L| ≤ tol A L →
      α ≤ exp (-(log L)^(10*Par.b+298)) → β ≤ exp (-(log L)^(10*Par.b+298) / 2) →
      D ≤ (c * width L)^2 / 128 →
      0 ≤ η → η ≤ 1 / L^7 → 0 ≤ ε → ε ≤ 1 / L^7 → 0 ≤ σ → σ ≤ 1 / L^7 →
      0 < senders L ∧ 0 < c * width L ∧ (A / 2) * L < k ∧
      1 + tol A L < (senders L : ℝ) / 2 ∧
      (k : ℝ) * (1 + tol A L) ≤ (senders L : ℝ)^2 ∧
      4 * (senders L : ℝ) ≤ (c * width L)^2 ∧ η < 1 ∧
      Moment.cost (senders L) k (senders L * senders L + senders L : ℕ)
        α β D (η + ε + 3 * σ) (c * width L / 2) < 1 := by
  filter_upwards [budget_strict A c hA hc, edit_scales, test_bound, eventually_ge_atTop (5 : ℝ)]
    with L hbudget hedge hu hl
  intro k α β D η ε σ hk hα hβ hD hη hη' hε hε' hσ hσ'
  obtain ⟨hm, ht⟩ := errors hl hη' hε' hσ'
  obtain ⟨hp, hR, hk', hd, hs, hR', hcost⟩ := hbudget k _ α β D (η + ε + 3 * σ)
    hk hu (hα.trans hedge.1) (hβ.trans hedge.2) hD (by positivity) ht
  exact ⟨hp, hR, hk', hd, hs, hR', hm, hcost⟩
theorem ordinary_balance (A M : ℝ) (hA : 1 ≤ A) (hM : 0 ≤ M) :
    ∀ᶠ L : ℝ in atTop, ∀ (k : ℕ) (p : ℤ), |(p : ℝ) - (k : ℝ)/2| ≤ M * tol A L →
      |2 * p - (k : ℤ)| ≤ 2 * ((mult L * width L : ℕ) : ℤ) := by
  filter_upwards [eventually_gt_atTop (0 : ℝ),
    tendsto_log_atTop.eventually (eventually_gt_atTop 0),
    log_power_large (Par.b-8) (by dec) (M * A),
    mult_tendsto.eventually (eventually_ge_atTop 1)] with L hL he hm hm'
  intro k p h
  have h1 : M * tol A L ≤ (mult L : ℝ) * width L := by
    calc
      _ ≤ M * (A * raw L Par.b) := mul_le_mul_of_nonneg_left (tol_le hA hL he) hM
      _ = M * A * raw L Par.b := (mul_assoc _ _ _).symm
      _ ≤ (log L)^(Par.b-8) * raw L Par.b :=
        mul_le_mul_of_nonneg_right hm (by unfold raw; positivity)
      _ = raw L 8 := raw_shift he (by dec)
      _ ≤ _ := (width_low L).trans
        (le_mul_of_one_le_left (Nat.cast_nonneg _) (by exact_mod_cast hm'))
  have h2 : |2 * (p : ℝ) - (k : ℝ)| ≤ 2 * ((mult L : ℝ) * width L) := by
    obtain ⟨hn, hp⟩ := abs_le.mp (h.trans h1)
    apply abs_le.mpr
    constructor <;> linarith only [hn, hp]
  exact_mod_cast h2
end Scale
end SourceScaleFinish
section SourcePostScaled
namespace Post
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Post hiding at_scale envelope eventually_numeric finish_trial numeric parameters prior_scale window
open Filter Real
open Bounty.Regular82.Bank
open Bounty.Regular82.Selection
open Bounty.Regular82.Assembly
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open scoped Classical
noncomputable section
def numeric (A L : ℝ) : Prop :=
  ∀ (k : ℕ) (α β H η ε σ : ℝ),
    |(k : ℝ) - A * L| ≤ tol A L →
    α ≤ exp (-(log L)^(10*Par.b+298)) → β ≤ exp (-(log L)^(10*Par.b+298) / 2) →
    H ≤ ((1/5000 : ℝ) * width L)^2 / 128 →
    0 ≤ η → η ≤ 1 / L^7 → 0 ≤ ε → ε ≤ 1 / L^7 → 0 ≤ σ → σ ≤ 1 / L^7 →
    0 < senders L ∧ 0 < (1/5000 : ℝ) * (width L : ℝ) ∧ (A / 2) * L < k ∧
    1 + tol A L < (senders L : ℝ) / 2 ∧
    (k : ℝ) * (1 + tol A L) ≤ (senders L : ℝ)^2 ∧
    4 * (senders L : ℝ) ≤ ((1/5000 : ℝ) * width L)^2 ∧ η < 1 ∧
    Moment.cost (senders L) k (senders L * senders L + senders L : ℕ)
      α β H (η + ε + 3 * σ) ((1/5000 : ℝ) * width L / 2) < 1
theorem eventually_numeric {A : ℝ} (hA : 1 ≤ A) : ∀ᶠ L : ℝ in atTop, numeric A L :=
  Scale.finish_budget A (1/5000) hA (by norm_num)
variable {V S X I : Type} [Fintype I] [Fintype V] [Fintype S] [Fintype X]
  {A L : ℝ} {G : SimpleGraph V} {D : Design (width L) S}
  {Q : Bool → Finset V} {P W : Finset V} {a : Vertex S → V} {word : V → Word (width L)}
  {ordEdit : Bool → V → Prop} {sendEdit : V → Prop}
  {x : X → V} {o : X → Bool} {w : I → Word (width L)}
theorem at_scale {B : Bool → V → V → ZMod 2} {μ : Law (I → V)} {p α β H : ℝ}
    (hu : numeric A L) (hcY : Fintype.card I = senders L)
    (ht : Trace.Sites G D Q P W a word ordEdit sendEdit)
    (hQP : ∀ u, Disjoint (Q u) P) (hQW : ∀ u, Disjoint (Q u) W) (hPW : Disjoint P W)
    (hk : |(Fintype.card X : ℝ) - A*L| ≤ tol A L)
    (hx : ∀ j, x j ∈ Q (o j)) (hxi : Function.Injective x)
    (hclean : ∀ j, ¬ordEdit (o j) (x j)) (hxe : Parity.ok G x)
    (hnear : ∀ j, |(Parity.deg G x j : ℝ) - (Fintype.card X : ℝ)/2| ≤ tol A L)
    (hequi : |2 * Bank.count o true - Fintype.card X| ≤ 2 * ((mult L * width L : ℕ) : ℤ))
    (hsupp : ∀ y, 0 < μ.wt y → ∀ i, y i ∈ P ∧ word (y i) = w i)
    (hrare : ∑ u, μ.prob (Moment.fault (I := I) sendEdit u) ≤ α)
    (hedit : ∀ j, ∑ i, μ.prob (edit G B o x j i) ≤ β)
    (hinit : μ.mean (fun y => Moment.intErr (yAdj G id y) p) ≤ H)
    (hp : p ∈ Set.Icc 0 1) (hw : wordOK L w)
    (hsmall : 32 * (Shift.bitThreshold (senders L) (width L)+1) ≤ ((mult L * width L : ℕ) : ℤ))
    (hc : CanCorrect D (mult L) (senders L))
    (hα : α ≤ exp (-(log L)^(10*Par.b+298))) (hβ : β ≤ exp (-(log L)^(10*Par.b+298) / 2))
    (hH : H ≤ ((1/5000 : ℝ) * width L)^2 / 128)
    (han : Accurate L G B o x μ sendEdit) : HasSample G (A / 2 * L) := by
  obtain ⟨η,ε,σ,hη,hη',hε,hε',hσ,hσ',hes⟩ := han
  obtain ⟨htp,hR,hb,hδ,hrow,hr,hh,hcost⟩ :=
    hu (Fintype.card X) α β H η ε σ hk hα hβ hH hη hη' hε hε' hσ hσ'
  have hround : Rounded w (mult L) ((1/5000 : ℝ) * width L) := by
    rw [show (1/5000 : ℝ) * width L = 4 * ((width L:ℝ)/20000) by ring]
    exact hw.1
  refine realize ht hQP hQW hPW hx hxi hclean hxe hnear hequi hsupp hrare hedit hinit hp
    hround hw.2 hsmall ?_ hes hb ?_ ?_ ?_ ?_ hR hε hh hσ ?_
  · rwa [hcY]
  · rwa [hcY]
  · rw [hcY]; exact hδ.le
  · rwa [hcY]
  · rwa [hcY]
  · rwa [hcY]
end
end Post
end SourcePostScaled

-- Part007

section SourceTiltCounts
namespace Tilt
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Tilt hiding MaySelect SamplingScale Selected eventual_suite eventually_class_count eventually_op eventually_ordinary_counts eventually_sampling eventually_select ordinary_counts select_for_moments selected_of_sample suite_count suite_trials tol_exact tolerance_width
open Real Filter
open Bounty.Regular82.Parity
open scoped Classical
noncomputable section
variable {I : Type} [Fintype I] {N : ℕ} {K M A L : ℝ}
theorem tol_exact (h : 0 < log (A * L)) :
    (log (A * L)) ^ (-((Par.b:ℕ):ℝ)) * (A * L) = Scale.tol A L := by
  rw [Real.rpow_neg h.le, mul_comm, Scale.tol, div_eq_mul_inv]
  rw [show ((Par.b:ℕ):ℝ) = ((Par.b : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
theorem tolerance_width (hA : 1 ≤ A) (hL : 0 < L) (hl : 0 < log L)
    (hbound : A ≤ log L ^ (Par.b-8)) : Scale.tol A L ≤ Scale.width L := by
  refine (Scale.tol_le hA hL hl).trans (le_trans ?_ (Scale.width_low L))
  refine (mul_le_mul_of_nonneg_right hbound
    (show 0 ≤ Scale.raw L Par.b by unfold Scale.raw; positivity)).trans ?_
  exact (Scale.raw_shift hl (by dec)).le
theorem ordinary_counts {n : Bool × Fin N → ℕ} (hA : 1 ≤ A) (hL : 0 < L)
    (hl : 0 < log L) (hbound : A ≤ log L ^ (Par.b-8))
    (hm : M * Fintype.card (Bool × Fin N) = A * L)
    (hn : distance M n ≤ (log (A*L)) ^ (-((Par.b:ℕ):ℝ)) * (A*L)) :
    |(Fintype.card (Pos n) : ℝ) - A * L| ≤ Scale.tol A L ∧
    |2 * Bank.count (ordinarySide (n := n)) true - (Fintype.card (Pos n) : ℤ)| ≤
      2 * (Scale.mult L : ℤ) * (Scale.width L : ℤ) := by
  have he : 0 < log (A * L) := hl.trans_le
    (Real.log_le_log hL (le_mul_of_one_le_left hL.le hA))
  rw [tol_exact he] at hn
  refine ⟨(total_distance n hm).trans hn, ?_⟩
  have ht := (signed_distance n M).trans (hn.trans (tolerance_width hA hL hl hbound))
  have h1 : (1 : ℝ) ≤ 2 * (Scale.mult L : ℝ) := by
    have hu : 1 ≤ Scale.mult L := one_le_pow₀ (by dec : (1 : ℕ) ≤ 2)
    have hv : (1 : ℝ) ≤ Scale.mult L := by exact_mod_cast hu
    linarith
  exact_mod_cast ht.trans (le_mul_of_one_le_left (Nat.cast_nonneg _) h1)
theorem eventually_ordinary_counts (hA : 1 ≤ A) :
    ∀ᶠ L : ℝ in atTop, ∀ (N : ℕ) (n : Bool × Fin N → ℕ) (M : ℝ),
    M * Fintype.card (Bool × Fin N) = A * L →
    distance M n ≤ (log (A*L)) ^ (-((Par.b:ℕ):ℝ)) * (A*L) →
    |(Fintype.card (Pos n) : ℝ) - A * L| ≤ Scale.tol A L ∧
    |2 * Bank.count (ordinarySide (n := n)) true - (Fintype.card (Pos n) : ℤ)| ≤
      2 * (Scale.mult L : ℤ) * (Scale.width L : ℤ) := by
  filter_upwards [eventually_gt_atTop (0 : ℝ),
    tendsto_log_atTop.eventually (eventually_gt_atTop 0),
    Scale.log_power_large (Par.b-8) (by dec) A] with L hL hl hbound
  exact fun _ _ _ hm hn => ordinary_counts hA hL hl hbound hm hn
end
end Tilt
end SourceTiltCounts
section SourceTiltOrdinary
namespace Tilt
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Tilt hiding MaySelect SamplingScale Selected eventual_suite eventually_class_count eventually_op eventually_ordinary_counts eventually_sampling eventually_select ordinary_counts select_for_moments selected_of_sample suite_count suite_trials tol_exact tolerance_width
open Real
open Bounty.Regular82.Parity
open Bounty.Regular82.MarkedQC hiding suite_estimate suite_far
open Tres.MarkedQC
open scoped Classical
noncomputable section
variable {I V : Type} [Fintype I] [Fintype V] {N : ℕ}
  {G : SimpleGraph V} {base : I → V → ℝ} {a : Trial I V}
  {K M δ J e A L : ℝ}
def Selected (G : SimpleGraph V) (Q : Bool × Fin N → Set V)
    (a : Trial (Bool × Fin N) V) (A L : ℝ) : Prop :=
  ∃ (n : Bool × Fin N → ℕ) (X : Pos n → V),
    distance (A*L / Fintype.card (Bool × Fin N)) n ≤ Scale.tol A L ∧
    |(Fintype.card (Pos n) : ℝ) - A*L| ≤ Scale.tol A L ∧
    |2 * Bank.count (ordinarySide (n := n)) true - (Fintype.card (Pos n) : ℤ)| ≤
      2 * ((Scale.mult L * Scale.width L : ℕ) : ℤ) ∧
    (∀ j, X j ∈ Q j.1) ∧ Function.Injective X ∧ ok G X ∧
    (∀ j, |(deg G X j : ℝ) - (Fintype.card (Pos n) : ℝ) / 2| ≤ Scale.tol A L) ∧
    (a n).good X
end
end Tilt
end SourceTiltOrdinary
section SourcePostTrial
namespace Post
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Post hiding at_scale envelope eventually_numeric finish_trial numeric parameters prior_scale window
open Real
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open Bounty.Regular82.Bank
open Bounty.Regular82.Parity
open Bounty.Regular82.Selection
open scoped Classical
noncomputable section
variable {V S X I F : Type} [Fintype V] [Fintype S] [Fintype X] [Fintype I]
    [Fintype F] [AddCommGroup F] {N : ℕ}
    {A L : ℝ} {G : SimpleGraph V} {D : Design (width L) S}
    {Q : Bool → Finset V} {P W T : Finset V} {a : Vertex S → V} {word : V → Word (width L)}
    {ordEdit : Bool → V → Prop} {sendEdit : V → Prop}
    {x : X → V} {o : X → Bool} {w : I → Word (width L)}
    {B : Bool → V → V → ZMod 2} {μ : Law (I → V)}
omit [Fintype V] in
theorem window (hL : 0 < L) (hu : numeric A L) (hk : |(Fintype.card X : ℝ) - A * L| ≤ tol A L)
    (hx : Function.Injective x) (he : Parity.ok G x)
    (hn : ∀ j, |(Parity.deg G x j : ℝ) - (Fintype.card X : ℝ)/2| ≤ tol A L) :
    Window G x (senders L) (tol A L) := by
  have hδ : 1 + tol A L < (senders L : ℝ)/2 := by
    exact (hu _ 0 0 0 0 0 0 hk (by positivity) (by positivity) (by positivity)
      le_rfl (by positivity) le_rfl (by positivity) le_rfl (by positivity)).2.2.2.1
  intro j
  have hh := Moment.demand_window (senders L) (Parity.deg G x) he hn hδ j
  unfold req
  rw [degree G hx]
  exact ⟨hh.1,hh.2.1,hh.2.2.1,hh.2.2.2.2⟩
variable {R : Set V} {Apm : V → V → ZMod 2} {p : V → F}
    {b : Bool → V → ℝ} {χ : Bool → V → F → ℝ} {s : F}
    {Q' : Bool × Fin N → Set V} {c center size rank l K ε δ η γ r H α β m E E' : ℝ}
theorem finish_trial (hL : 0 < L) (hu : numeric A L)
    (hscale : Bank.AtScale c L S D) (hi : Fintype.card I = senders L)
    (hp : Trace.Prepared G R D Q P W T B Apm a word ordEdit sendEdit p b χ
      center size rank l K ε δ η γ)
    (hsel : Condition.Selected G Q P B sendEdit word p χ w s μ center r H α)
    (hord : Condition.OrdinaryData G Q P B ordEdit word χ s μ Q' m β E E')
    (hw : wordOK L w)
    (hα : α ≤ exp (-(log L)^(10*Par.b+298))) (hβ : β ≤ exp (-(log L)^(10*Par.b+298) / 2))
    (hH : H ≤ ((1/5000 : ℝ) * width L)^2 / 128)
    {tr : MarkedQC.Trial (Bool × Fin N) V}
    (htrial : Tilt.Selected G Q' tr A L)
    (hpass : ∀ (n : Bool × Fin N → ℕ) (z : Pos n → V),
      |(Fintype.card (Pos n) : ℝ) - A*L| ≤ tol A L →
      (∀ j, z j ∈ Q' j.1) → (tr n).good z →
      Window G z (Fintype.card I) (tol A L) →
      Accurate L G B (Tilt.ordinarySide (n := n)) z μ sendEdit) :
    HasSample G (A / 2 * L) := by
  obtain ⟨n,z,_,hk,hequi,hmem,hzi,he,hn,hgood⟩ := htrial
  have ha := hpass n z hk hmem hgood (by rw [hi]; exact window hL hu hk hzi he hn)
  refine at_scale (o := Tilt.ordinarySide (n := n)) (x := z) hu hi hp.sites hp.disQP
    hp.disQW hp.disPW hk ?_ hzi ?_ he hn hequi ?_ hsel.rare ?_ hsel.init hp.range hw
    hscale.small hscale.correct hα hβ hH ha
  · exact fun j => hord.sub j.1 (hmem j)
  · exact fun j => hord.clean j.1 _ (hmem j)
  · exact fun y hy => (hsel.pre.support y hy).1
  · exact fun j => hord.edits j.1 _ (hmem j)
end
end Post
end SourcePostTrial

-- Part008

section SourceCBSBase
namespace CBS
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.CBS hiding M_pos_uniform cutoff cutoff_large moment_window prior_cost prior_scalar prior_scalar_pow support_decay tail_uniform tilt_window
open Filter Real
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
noncomputable section
def cutoff (A L : ℝ) : ℕ := ⌊A * L / (10 * log (A * L) ^ (4*Par.b+5))⌋₊
theorem cutoff_large {A : ℝ} (hA : 1 ≤ A) (p : ℕ) (X : ℝ) :
    ∀ᶠ L : ℝ in atTop, X * (log L) ^ p ≤ cutoff A L := by
  let Y := max X 1
  have hY : 1 ≤ Y := le_max_right _ _
  have ha : 0 < A := zero_lt_one.trans_le hA
  filter_upwards [(tendsto_id.const_mul_atTop ha).eventually (log_power (p+(4*Par.b+5)) (20 * Y)),
    eventually_gt_atTop (0:ℝ), tendsto_log_atTop.eventually (eventually_ge_atTop (1:ℝ))]
    with L h hL he
  change 20 * Y * log (A * L) ^ (p+(4*Par.b+5)) ≤ A * L at h
  have he' := Real.log_le_log hL (le_mul_of_one_le_left hL.le hA)
  have hp : 0 < log (A * L) := zero_lt_one.trans_le (he.trans he')
  have hz : X * log L ^ p ≤ Y * log (A * L) ^ p :=
    mul_le_mul (le_max_left _ _) (pow_le_pow_left₀ (zero_le_one.trans he) he' _)
      (pow_nonneg (zero_le_one.trans he) _) (zero_le_one.trans hY)
  have h1 := one_le_mul_of_one_le_of_one_le hY (one_le_pow₀ (n := p) (he.trans he'))
  have h2 : 2 * (Y * log (A * L) ^ p) ≤ A * L / (10 * log (A * L) ^ (4*Par.b+5)) := by
    rw [le_div_iff₀ (by positivity)]
    rw [pow_add _ p] at h
    linarith only [h]
  have h3 : A * L / (10 * log (A * L) ^ (4*Par.b+5)) < (cutoff A L : ℝ) + 1 :=
    Nat.lt_floor_add_one _
  linarith only [hz,h1,h2,h3]
end
end CBS
end SourceCBSBase
section SourceCBSDecay
namespace CBS
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.CBS hiding M_pos_uniform cutoff cutoff_large moment_window prior_cost prior_scalar prior_scalar_pow support_decay tail_uniform tilt_window
open Filter Real
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
noncomputable section
theorem tilt_window {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) :
    ∀ᶠ L : ℝ in atTop, ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ η := by
  have hA' := zero_lt_one.trans_le hA
  filter_upwards [eventually_gt_atTop (0:ℝ), tendsto_log_atTop.eventually (eventually_gt_atTop (0:ℝ)),
    log_power_large (Par.b-24) (by dec) (6*A/η)] with L hL he hη' h hh
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by unfold raw; positivity) (senders_low L)
  refine (tilt_angle ht hh).trans ((div_le_iff₀ ht).mpr ?_)
  calc
    _ ≤ (6*A) * raw L Par.b := by linarith only [tol_le hA hL he]
    _ ≤ (log L ^ (Par.b-24) * η) * raw L Par.b :=
      mul_le_mul_of_nonneg_right ((div_le_iff₀ hη).mp hη') (by unfold raw; positivity)
    _ = η * raw L 24 := by rw [← raw_shift he (show 24 ≤ Par.b by dec)]; ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (senders_low L) hη.le
/-- La ventana por el recorte 01: umbral absoluto; `A` y `η` sólo entran en `b`. -/
theorem tilt_window_abs {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) (hb : bexp (6*A/η) ≤ Par.b)
    {L : ℝ} (hL : exp (exp 1) ≤ L) : ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ η := by
  intro h hh
  unfold bexp at hb
  have hp : log (6*A/η) ≤ ((Par.b-24 : ℕ):ℝ) := (le_max_right 0 _).trans
    ((Nat.le_ceil _).trans (by exact_mod_cast (by omega : ⌈max 0 (log (6*A/η))⌉₊ ≤ Par.b-24)))
  apply Gate19.tilt_window_b hA hη (Par.b-24) hp hL h
  rw [show 24 + (Par.b-24) = Par.b by omega]
  exact hh
theorem moment_window {A : ℝ} (hA : 1 ≤ A) (R : ℝ) :
    ∀ᶠ L : ℝ in atTop, ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      1/4 ≤ h / (senders L : ℝ) ∧ h / (senders L : ℝ) ≤ 3/4 ∧
      240 * (|2 * (h / (senders L : ℝ)) - 1| + 32 / √(senders L : ℝ)) ≤ exp (-R) := by
  let η := exp (-R) / 480
  have hη : 0 < η := by unfold η; positivity
  filter_upwards [tilt_window hA hη, tilt_window hA (by norm_num : (0:ℝ) < 1/2),
    (tendsto_natCast_atTop_atTop.comp senders_tendsto).eventually
      (eventually_ge_atTop ((32/η)^2))] with L h1 h2 h3 h hh
  obtain ⟨hl, hu⟩ := abs_le.mp (h2 h hh)
  change (32/η)^2 ≤ (senders L : ℝ) at h3
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by positivity) h3
  have h4 : 32/η ≤ √(senders L : ℝ) := by
    apply le_of_sq_le_sq _ (by positivity)
    rw [Real.sq_sqrt ht.le]
    exact h3
  have h5 : 32 / √(senders L : ℝ) ≤ η := by
    rw [div_le_iff₀ (by positivity), mul_comm]
    exact (div_le_iff₀ hη).mp h4
  have h6 := h1 h hh
  unfold η at h5 h6
  exact ⟨by linarith only [hl], by linarith only [hu], by linarith only [h5,h6]⟩
theorem M_pos_uniform {A : ℝ} (hA : 1 ≤ A) :
    ∀ᶠ L : ℝ in atTop, ∀ h l : ℕ, |(h:ℝ) - (senders L : ℝ)/2| ≤ 3 * tol A L →
      0 < l → l ≤ senders L →
      ‖Angle.M (h / (senders L : ℝ)) (senders L) h l‖ ≤ ((97/100:ℝ) ^ 3) ^ l * (1/16) := by
  filter_upwards [moment_window hA (log 16), senders_tendsto.eventually (eventually_ge_atTop 2)]
    with L hs ht h l hh hl hu
  obtain ⟨h1,h2,h3⟩ := hs _ hh
  have ht' : 0 < (senders L : ℝ) := by exact_mod_cast (show 0 < senders L by omega)
  apply (Angle.M_geometric ht h1 h2 (div_mul_cancel₀ _ ht'.ne') hl hu h3).trans
  rw [exp_neg,exp_log (by norm_num : (0:ℝ)<16),one_div]
  exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by norm_num) (by norm_num) _) (by norm_num)
end
end CBS
end SourceCBSDecay
section SourceScaleCBRows
namespace ScaleCB
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.ScaleCB hiding Total choose counts demand_range total_uniform uniform
open Real Filter
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open Bounty.Regular82.CBS hiding M_pos_uniform cutoff cutoff_large moment_window prior_cost prior_scalar prior_scalar_pow support_decay tail_uniform tilt_window
open Tres.CBS
open Bounty.Regular82.Fourier
noncomputable section
variable {A δ L : ℝ} {J : Type*}
theorem counts (hA : 1 ≤ A) :
    ∀ᶠ L : ℝ in atTop, ∀ h : ℕ, |(h:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L →
      1/4 ≤ h / (senders L:ℝ) ∧ h / (senders L:ℝ) ≤ 3/4 ∧
      h / (senders L:ℝ) * senders L = h ∧
      240 * (|2 * (h / (senders L:ℝ)) - 1| + 32 / √(senders L:ℝ)) ≤ 1/16 := by
  filter_upwards [moment_window hA (log 16),
    senders_tendsto.eventually (eventually_gt_atTop 0)] with L hw ht h hh
  obtain ⟨h1,h2,h3⟩ := hw _ hh
  rw [exp_neg, exp_log (by norm_num : (0:ℝ) < 16), ← one_div] at h3
  exact ⟨h1, h2, div_mul_cancel₀ _ (by positivity), h3⟩
theorem demand_range (hA : 1 ≤ A) :
    ∀ᶠ L : ℝ in atTop, ∀ h : ℕ, |(h:ℝ) - (senders L:ℝ)/2| ≤ 1 + tol A L →
      |(h:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L := by
  have ha := zero_lt_one.trans_le hA
  have ht : Tendsto (fun L : ℝ => tol A L) atTop atTop :=
    (raw_tendsto Par.b).comp (tendsto_id.const_mul_atTop ha)
  filter_upwards [ht.eventually (eventually_ge_atTop 1)] with L h1 h hh
  change 1 ≤ tol A L at h1
  linarith only [h1, hh]
end
end ScaleCB
end SourceScaleCBRows
section SourceCBSTail
namespace CBS
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.CBS hiding M_pos_uniform cutoff cutoff_large moment_window prior_cost prior_scalar prior_scalar_pow support_decay tail_uniform tilt_window
open Filter Real
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
noncomputable section
theorem support_decay {A : ℝ} (hA : 1 ≤ A) (C N : ℕ) :
    ∀ᶠ L : ℝ in atTop, ∀ d : ℕ, (d:ℝ) ≤ L ^ C → ∀ x : ℝ, 0 ≤ x → x ≤ 97/100 →
      d * x ^ cutoff A L ≤ 1 / L ^ N := by
  filter_upwards [cutoff_large hA 1 (((C+N:ℕ):ℝ)/(1-97/100)), eventually_gt_atTop (0:ℝ)]
    with L h hL d hd x hx hx'
  rw [pow_one] at h
  exact pay_poly (m:=C) (n:=N) hL hd
    ((pow_le_pow_left₀ hx hx' _).trans (geom_poly hL (by norm_num) (by norm_num) h)) (by positivity)
theorem tail_uniform {A : ℝ} (hA : 1 ≤ A) (N C : ℕ) :
    ∀ᶠ L : ℝ in atTop, ∀ k n s u d e : ℕ,
      (k:ℝ) ≤ 2*A*L → n+s = senders L → s ≤ 3 → u ≤ 2 → (d:ℝ) ≤ L ^ C → (e:ℝ) ≤ L ^ C →
      (1 + Angle.loss (senders L)) ^ k * (((2 : ℝ) ^ s) ^ u *
        ((1 + (97/100:ℝ) ^ n) ^ k *
        ((1 + d * (97/100:ℝ) ^ cutoff A L) ^ n *
          (1 + e * ((2 : ℝ) ^ s * (1/16)) ^ cutoff A L)) - 1)) ≤ 1 / L ^ N := by
  filter_upwards [eventually_ge_atTop (768:ℝ), log_count hA, norm_power hA N,
    senders_upper, senders_large 1 (((2+(N+1):ℕ):ℝ)/(1-97/100)),
    support_decay hA C (2+(N+1)), support_decay hA C (N+1)]
    with L hL hl hc ht hn hd' he' k n s u d e hk hns hs hu hd he
  have hL' : 0 < L := by linarith only [hL]
  have h0 : 1 ≤ L := by linarith only [hL]
  have heps : 1/L^(N+1) ≤ 1/6 := (unit_scale h0 N).trans
    (one_div_le_one_div_of_le (by norm_num) (by linarith only [hL]))
  have hC := (hc k (Angle.loss (senders L)) hk (Angle.loss_nonneg _) le_rfl).1
  have hit : (n:ℝ) ≤ L ^ 2 := (show (n:ℝ) ≤ senders L by
    exact_mod_cast (show n ≤ senders L by omega)).trans
      (ht.trans (le_self_pow₀ h0 (by dec)))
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
end
end CBS
end SourceCBSTail

-- Part009

section SourceScaleCBTotal
namespace ScaleCB
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.ScaleCB hiding Total choose counts demand_range total_uniform uniform
open Real Filter
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open Bounty.Regular82.CBS hiding M_pos_uniform cutoff cutoff_large moment_window prior_cost prior_scalar prior_scalar_pow support_decay tail_uniform tilt_window
open Tres.CBS
open Bounty.Regular82.Fourier
noncomputable section
def Total (A δ B L R : ℝ) (g v N : ℕ) : Prop :=
  ∀ (k n b j z d e w : ℕ) (P : ℝ), (k:ℝ) ≤ 2*A*L → n+b = senders L → b ≤ 3 → j ≤ 2 →
    (z:ℝ) ≤ exp (B*L) → (d:ℝ) ≤ L^v → (e:ℝ) ≤ L^v →
    (w:ℝ) ≤ exp (δ*L/1000) → exp (-√L) ≤ P →
    (radiusX n (exp (δ*L/50)) (exp (-(δ*L)/2)) (exp (δ*L/50)) (exp (-R)) R *
      exp ((k:ℝ) * Arc.loss (senders L) (b + 1 + g)) +
      radiusY n z (exp (δ*L/50)) (exp (-R)) (exp (-(log L)^27)) R *
      (5 * √(senders L:ℝ))^k) / P +
      assignmentError (exp (-(δ*L))) (exp (δ*L/100)) P
        (senders L) k n b j d e (cutoff A L) w ≤ 1 / L^N
theorem total_uniform {A δ B : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) (hB : 0 ≤ B)
    (g v N : ℕ) :
    ∀ᶠ L : ℝ in atTop, ∀ R : ℝ, 64*(log L)^27 ≤ R → Total A δ B L R g v N := by
  filter_upwards [eventually_ge_atTop (4:ℝ), prior_window hδ,
    integrated_uniform hA hδ hB g (N+1), restoration_uniform hA hδ (N+1) v,
    tail_uniform hA (N+1) v, row_uniform hA (N+1)] with L hL hp hi hr ht hw
  intro R hR k n b j z d e w P hk hn hb hj hz hd he hv hP
  obtain ⟨hpos, hinv⟩ := hp _ hP
  have hn' : n ≤ senders L := by omega
  unfold assignmentError
  exact add_errors hL
    (hi k n z (b + 1 + g) R P hk hn' (by omega) hz (by omega) hR hpos hinv)
    (hr w d n b k (exp (δ*L/100)) P hv hd hn' hb hk (exp_pos _).le le_rfl hpos hinv)
    (ht k n b j d e hk hn hb hj hd he) (hw k j hk hj)
end
end ScaleCB
end SourceScaleCBTotal
section SourceSupport82
namespace Support82
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Support82 hiding Window eventually_window
open Finset Real
open Bounty.Regular82.Spectrum
open scoped Classical
noncomputable section
namespace Budget
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Support82 hiding Window eventually_window
open Bounty.Regular82.Support82.Budget
variable {I J H Z : Type*} [Fintype I] [Fintype J] [DecidableEq J]
  [Fintype H] [DecidableEq H] [Fintype Z]
  {A ξ δ L R d : ℝ} {g u r : ℕ}
  (b : Budget A ξ δ L g u r)
include b
end Budget
end
end Support82
end SourceSupport82
section SourceArcWindow
namespace Arc
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Arc hiding gap_window half_cutoff parameter_window
noncomputable section
open Real Filter
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open Bounty.Regular82.CBS hiding M_pos_uniform cutoff cutoff_large moment_window prior_cost prior_scalar prior_scalar_pow support_decay tail_uniform tilt_window
open Tres.CBS
open scoped Classical
theorem half_cutoff {A : ℝ} (hA : 1 ≤ A) (C : ℝ) (p : ℕ) :
    ∀ᶠ L : ℝ in atTop, C * (log L)^p ≤ ((cutoff A L / 2 : ℕ):ℝ) := by
  filter_upwards [cutoff_large hA p (2*C + 2),
    tendsto_log_atTop.eventually (eventually_ge_atTop (1:ℝ))] with L h he
  have h' : (cutoff A L:ℝ) ≤ 2*((cutoff A L / 2 : ℕ):ℝ) + 1 := by
    exact_mod_cast (show cutoff A L ≤ 2 * (cutoff A L / 2) + 1 by omega)
  linarith only [h,h',one_le_pow₀ (n := p) he]
theorem gap_window {A δ σ : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) (hσ : 0 < σ) (u : ℕ) :
    ∀ᶠ L : ℝ in atTop,
      20 ≤ δ*L ∧ 2 * (innerRadius L + 1) ≤ δ*L ∧ innerRadius L ≤ σ*L ∧
      20 * (innerRadius L + 1) ≤ ((cutoff A L / 2 : ℕ):ℝ) ∧
      L^u ≤ exp (((cutoff A L / 2 : ℕ):ℝ) / 10) := by
  filter_upwards [dominates_log hδ 130 27, dominates_log hσ 64 27,
    half_cutoff hA 1300 27, half_cutoff hA (10*u) 1,
    tendsto_log_atTop.eventually (eventually_ge_atTop (1:ℝ)), eventually_gt_atTop (0:ℝ)]
    with L h1 h2 h3 h4 he hL
  have hv := one_le_pow₀ (n := 27) he
  unfold innerRadius
  refine ⟨by linarith only [hv,h1], by linarith only [hv,h1], h2, by linarith only [hv,h3], ?_⟩
  rw [pow_one] at h4
  apply le_trans (show L^u = exp ((u:ℝ)*log L) by rw [exp_nat_mul, exp_log hL]).le
  rw [Real.exp_le_exp]
  linarith only [h4]
omit [Par] in
theorem parameter_window {A δ α : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) (hα : 0 < α)
    {g : ℕ} (hg : 1 ≤ g) (v : ℕ)
    (hw₀ : exp (2*δ/α) = peso A δ) :
    ∃ T σ : ℝ, 0 < σ ∧ exp T = peso A δ ∧ σ = δ^2 / (320000 * A * (peso A δ + g)^2) ∧
      ∀ [Par], bexp (4800 * A^2 * (peso A δ + g) / δ) ≤ Par.b → ∀ᶠ L : ℝ in atTop, ∀ {J : Type*} [Fintype J]
      {ξ : ℝ} {m u d b : ℕ} (h : J → ℕ),
      Support82.Budget A ξ δ L m u ⌊α*L⌋₊ →
      (Fintype.card J:ℝ) ≤ 2*A*L → (d:ℝ) ≤ L^v → b ≤ 3 →
      (∀ j, |(h j:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L) →
      innerRadius L ≤ σ*L ∧
      Parameters (fun j => h j / (senders L:ℝ)) ⌊α*L⌋₊ (cutoff A L / 2) g b d
        (exp T) (exp (-(δ*L))) (exp (δ*L/50)) (exp (-(δ*L)/2))
        (exp (δ*L/100)) (exp (δ*L/50)) (exp (-(innerRadius L))) (innerRadius L) (σ*L) := by
  obtain ⟨T,σ,η,hT,hσ,hη,e₁,e₂,e₃,hwidth⟩ := choose_width_log (zero_lt_one.trans_le hA) hδ hα g hw₀
  refine ⟨T,σ,hσ,e₁,e₂,?_⟩
  intro _ hb₀
  have hA' := zero_lt_one.trans_le hA
  have hpe : 0 < peso A δ := by rw [← e₁]; exact exp_pos _
  have e₄ : 6*A/η = 4800 * A^2 * (peso A δ + g) / δ := by
    rw [e₃]; field_simp; ring
  rw [← e₄] at hb₀
  filter_upwards [gap_window hA hδ hσ v, eventually_ge_atTop (exp (exp 1))] with L hgap hL₀
  have htilt := tilt_window_abs hA hη hb₀ hL₀
  intro J inst ξ m u d b h budget hk hd hb hh
  obtain ⟨hx,hxr,hrs,hs,hpoly⟩ := hgap
  have hw : ∑ j, |2 * (h j / (senders L:ℝ)) - 1| ≤ (Fintype.card J:ℝ) * η := by
    apply (Finset.sum_le_sum (fun j _ => htilt _ (hh j))).trans
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  obtain ⟨hr,hS,hR⟩ := hwidth L _ _ _ budget.Lpos.le (Nat.cast_nonneg _) hk hrs hw
  have hcard : (countShort J ⌊α*L⌋₊:ℝ) ≤ exp (δ * L / 1000) :=
    budget.short_count hk (show ⌊α*L⌋₊ ≤ 10*⌊α*L⌋₊ by omega)
  exact ⟨hrs, tune _ hx hT hr hb hS hR hg hxr hs (hd.trans hpoly) hcard le_rfl⟩
end
end Arc
end SourceArcWindow
section SourceScaleCB
namespace ScaleCB
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.ScaleCB hiding Total choose counts demand_range total_uniform uniform
open Real Filter
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open Bounty.Regular82.CBS hiding M_pos_uniform cutoff cutoff_large moment_window prior_cost prior_scalar prior_scalar_pow support_decay tail_uniform tilt_window
open Tres.CBS
open scoped Classical
noncomputable section
structure Ready (A δ α B W η₀ L : ℝ) (g v N : ℕ) : Prop where
  gpos : 0 < g
  times : 12 ≤ senders L
  many : ∀ n b : ℕ, n+b = senders L → b ≤ 3 →
    g < n ∧ 2 * (b + 1 + g) ≤ senders L
  demand : ∀ h : ℕ, |(h:ℝ) - (senders L:ℝ)/2| ≤ 1 + tol A L →
    |(h:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L
  rows : ∀ h : ℕ, |(h:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L →
    1/4 ≤ h / (senders L:ℝ) ∧ h / (senders L:ℝ) ≤ 3/4 ∧
    h / (senders L:ℝ) * senders L = h ∧
    240 * (|2 * (h / (senders L:ℝ)) - 1| + 32 / √(senders L:ℝ)) ≤ 1/16
  params : ∀ {J : Type} [Fintype J] {ξ : ℝ} {m u d b : ℕ} (h : J → ℕ),
    Support82.Budget A ξ δ L m u ⌊α*L⌋₊ →
    (Fintype.card J:ℝ) ≤ 2*A*L → (d:ℝ) ≤ L^v → b ≤ 3 →
    (∀ j, |(h j:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L) →
    Arc.innerRadius L ≤ η₀*L ∧
    Arc.Parameters (tilt L h) ⌊α*L⌋₊ (cutoff A L / 2) g b d
      (exp W) (exp (-(δ*L))) (exp (δ*L/50)) (exp (-(δ*L)/2))
      (exp (δ*L/100)) (exp (δ*L/50)) (exp (-(Arc.innerRadius L)))
      (Arc.innerRadius L) (η₀*L)
  total : Total A δ B L (Arc.innerRadius L) g v N
omit [Par] in
theorem uniform {A δ α B : ℝ} {g : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ)
    (hα : 0 < α) (hB : 0 ≤ B) (hg : 0 < g) (v N : ℕ)
    (hw₀ : exp (2*δ/α) = peso A δ) :
    ∃ W η₀ : ℝ, 0 < η₀ ∧ exp W = peso A δ ∧ η₀ = δ^2 / (320000 * A * (peso A δ + g)^2) ∧
      ∀ [Par], bexp (4800 * A^2 * (peso A δ + g) / δ) ≤ Par.b → ∀ᶠ L : ℝ in atTop, Ready A δ α B W η₀ L g v N := by
  obtain ⟨W, η₀, houter, e₁, e₂, hp₀⟩ := Arc.parameter_window hA hδ hα hg v hw₀
  refine ⟨W, η₀, houter, e₁, e₂, ?_⟩
  intro _ hb₀
  have hp := hp₀ hb₀
  filter_upwards [sender_range g, demand_range hA, counts hA, hp,
    total_uniform hA hδ hB g v N] with L ht hd hc hpar herr
  refine ⟨hg, ht.1, ht.2, hd, hc, ?_, herr _ le_rfl⟩
  intro J inst ξ m u d b h hb hk hD hh hw
  exact hpar h hb hk hD hh hw
omit [Par] in
theorem choose {A ξ B : ℝ} (hA : 1 ≤ A) (hξ : 0 < ξ) (hB : 0 ≤ B) (m N : ℕ) :
    ∃ (δ α : ℝ) (u : ℕ), 0 < δ ∧ δ = ξ/100/(m+1) ∧ 0 < α ∧
      (∀ᶠ L : ℝ in atTop, Support82.Budget A ξ δ L m u ⌊α*L⌋₊) ∧
      ∀ g : ℕ, 0 < g → ∃ W η₀ : ℝ, 0 < η₀ ∧ exp W = peso A δ ∧ η₀ = δ^2 / (320000 * A * (peso A δ + g)^2) ∧
        ∀ [Par], bexp (4800 * A^2 * (peso A δ + g) / δ) ≤ Par.b → ∀ᶠ L : ℝ in atTop, Ready A δ α B W η₀ L g (u+1) N := by
  obtain ⟨δ, e₀, hδ, hd, hm⟩ := choose_delta_exp m hξ
  obtain ⟨α, u, hα, he, hb⟩ := choose_budget_log (zero_lt_one.trans_le hA) hξ hδ hd hm
  exact ⟨δ, α, u, hδ, e₀, hα, hb, fun _ hg => uniform hA hδ hα hB hg (u+1) N he⟩
end
end ScaleCB
end SourceScaleCB

-- Part010

section SourceScaleCBFinal
namespace ScaleCB
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.ScaleCB hiding Total choose counts demand_range total_uniform uniform
open Finset Real
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open Bounty.Regular82.CBS hiding M_pos_uniform cutoff cutoff_large moment_window prior_cost prior_scalar prior_scalar_pow support_decay tail_uniform tilt_window
open Tres.CBS
open Bounty.Regular82.Fourier
open scoped Classical
noncomputable section
variable {I H J Y F Z : Type} [Fintype I] [Fintype H] [Fintype J] [Fintype Y] [Fintype Z]
  [AddCommMonoid F] [AddCommGroup Z]
  {A δ α B W η₀ L ξ : ℝ} {g v N m u : ℕ}
theorem Ready.numerator
    (hw : Ready A δ α B W η₀ L g v N)
    (hb : Support82.Budget A ξ δ L m u ⌊α * L⌋₊)
    (μ : I → Y → ℝ) (ν : H → Y → ℝ) (p : Y → F) (χ : Z → F → ℝ)
    (e : J → Y → ℝ) (f : (H → Y) → ℝ) (a : J → Z) (σ : J → ℝ)
    (h : J → ℕ) (s : F) (Q : ℝ) (hQ : 0 < Q)
    (hP : exp (-√L) ≤ Q * mass (Spectrum.joint (Sum.elim μ ν)) (Transform.total p) s)
    (horth : ∀ y, ∑ z, χ z s * χ z y = if y = s then Q else 0)
    (hμ : ∀ i y, 0 ≤ μ i y) (hn : ∀ i, ∑ y, μ i y = 1)
    (hν : ∀ i y, 0 ≤ ν i y) (hn' : ∀ i, ∑ y, ν i y = 1)
    (hχ : ∀ z y, |χ z y| = 1)
    (hz : ∀ z, χ z 0 = 1) (hadd : ∀ z x y, χ z (x+y) = χ z x * χ z y)
    (hz' : ∀ y, χ 0 y = 1) (hadd' : ∀ z w y, χ (z+w) y = χ z y * χ w y)
    (hbin : ∀ z : Z, z + z = 0)
    (he : ∀ j y, e j y = σ j * χ (a j) (p y)) (hσ : ∀ j, |σ j| = 1)
    (hvs : ∀ j, χ (a j) s = 1) (hf : ∀ x, |f x| ≤ 1)
    (hsp : ∀ i, ∑ z, |Transform.spectrum μ p χ i z| ^ g ≤ exp (δ*L/100))
    (T : Finset J) (hT : T.card ≤ 2)
    (D E : Finset (Finset J)) (hD : ∅ ∈ D) (hE : ∅ ∈ E)
    (hd : Relations (Transform.spectrum μ p χ) (exp (-(δ*L))) ⌊α*L⌋₊ (Transform.shift a) D)
    (hm : MarkedRelations (Transform.spectrum μ p χ) (exp (-(δ*L))) ⌊α*L⌋₊
      (Transform.mcoeff ν p χ e f) T E)
    (hgd : ∀ V ∈ D, V ≠ ∅ → cutoff A L ≤ V.card)
    (hge : ∀ V ∈ E, V ≠ ∅ → cutoff A L ≤ V.card)
    (hd' : (D.card:ℝ) ≤ L^v) (he' : (E.card:ℝ) ≤ L^v)
    (hk : (Fintype.card J:ℝ) ≤ 2*A*L) (hzs : (Fintype.card Z:ℝ) ≤ exp (B*L))
    (htot : senders L = Fintype.card (I ⊕ H)) (hr : Fintype.card H ≤ 3)
    (hh : ∀ j, Even (h j)) (hwnd : ∀ j, |(h j:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L)
    (hfar : ∀ θ : J → ℝ, (∀ j, |θ j| ≤ π/2) → η₀*L ≤ (∑ j, θ j ^ 2) →
      ∀ i z, ‖Transform.regular μ p χ e i z (Arc.bf (tilt L h) θ) (Arc.cf (tilt L h) θ)‖ ≤
        exp (-(log L)^27)) :
    |(∑ x, eventWeight (prior (Spectrum.joint (Sum.elim μ ν)) (Transform.total p) s)
        (fun x => Transform.count e x = h) x * Transform.restrictTest f x) /
        fairScale (senders L) h -
      ∑ x, prior (Spectrum.joint (Sum.elim μ ν)) (Transform.total p) s x *
        Transform.restrictTest f x * ratioProd (senders L) h T (Transform.signs e) x| ≤
      1 / L^N := by
  have hs : 0 < mass (Spectrum.joint (Sum.elim μ ν)) (Transform.total p) s :=
    pos_of_mul_pos_right ((exp_pos _).trans_le hP) hQ.le
  have hnadd : Fintype.card I + Fintype.card H = senders L := by
    rw [htot, Fintype.card_sum]
  have ht := hw.times
  obtain ⟨hgi, hhalf⟩ := hw.many _ _ hnadd hr
  have hq := fun j => hw.rows (h j) (hwnd j)
  obtain ⟨hRS, hpar⟩ := hw.params h hb hk hd' hr hwnd
  have hv : ((smallSets J ⌊α*L⌋₊).card : ℝ) ≤ exp (δ*L/1000) :=
    hb.short_count hk (by omega)
  refine le_trans (final_numerator μ ν p χ e f a σ (tilt L h) h s Q hQ hs horth hμ hn
    hν hn' hχ hz hadd hz' hadd' hbin he hσ hvs hf _ (exp_pos _).le _ (exp_pos _).le
    g hw.gpos hgi hsp T _ (hT.trans hb.cutoff) D E hD hE hd hm _ hgd hge _ ht htot hr
    (fun j => (hq j).1) (fun j => (hq j).2.1) (fun j => (hq j).2.2.1)
    (fun j => (hq j).2.2.2) (senders_even _) hh
    (exp_pos _).le (exp_pos _).le (exp_pos _).le (exp_pos _).le (exp_pos _).le
    hRS hhalf hpar hfar) ?_
  exact hw.total _ _ _ _ _ _ _ _ _ hk hnadd hr hT hzs hd' he' hv hP
end
end ScaleCB
end SourceScaleCBFinal
section SourceSeriesScale
namespace Series
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Series
open Real Filter
noncomputable section
namespace Room
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Series
open Bounty.Regular82.Series.Room
variable {K M α δ W : ℝ} {m : ℕ} (H : Room K M α δ W m)
include H
end Room
end
end Series
end SourceSeriesScale
section SourceSeriesBounds
namespace Series
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Series
open Real
noncomputable section
namespace Bounds
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Series
open Bounty.Regular82.Series.Bounds
variable {K M α δ W R J c e : ℝ} {m : ℕ} (H : Bounds K M α δ W m R J c e)
include H
end Bounds
end
end Series
end SourceSeriesBounds

-- Part012

section SourceTiltChoice
namespace Tilt
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Tilt hiding MaySelect SamplingScale Selected eventual_suite eventually_class_count eventually_op eventually_ordinary_counts eventually_sampling eventually_select ordinary_counts select_for_moments selected_of_sample suite_count suite_trials tol_exact tolerance_width
open Real Filter
noncomputable section
variable {A : ℝ}
omit [Par] in
/-- Reemplaza a `eventually_power`: umbral `log L ≥ max(e, a·log A)` en vez de `2^a`. -/
theorem power_b (hA : 1 ≤ A) {a b : ℕ} (hab : a < b) {L : ℝ} (hL : 0 < L)
    (h1 : exp 1 ≤ log L) (h2 : a * log A ≤ log L) :
    1 ≤ (log (A * L))^(a:ℝ) ∧ (log (A * L))^(a:ℝ) ≤ (log L)^(b:ℝ) := by
  have hA' := zero_lt_one.trans_le hA
  have hx1 : 1 ≤ log L := (one_le_exp (by norm_num)).trans h1
  have hx : 0 < log L := by linarith
  have hx2 : 1 ≤ log (A * L) := hx1.trans (log_le_log hL (le_mul_of_one_le_left hL.le hA))
  have h3 : log (A * L) ≤ log L * exp (log A / log L) := by
    rw [log_mul hA'.ne' hL.ne']
    calc
      _ = log L * (log A / log L + 1) := by field_simp
      _ ≤ _ := mul_le_mul_of_nonneg_left (add_one_le_exp _) hx.le
  rw [Real.rpow_natCast, Real.rpow_natCast]
  refine ⟨one_le_pow₀ hx2, ?_⟩
  calc
    _ ≤ (log L * exp (log A / log L))^a := pow_le_pow_left₀ (by linarith) h3 _
    _ = log L^a * exp (a * log A / log L) := by
      rw [mul_pow, ← exp_nat_mul, mul_div_assoc]
    _ ≤ log L^a * exp 1 := by
      gcongr
      exact (div_le_one hx).mpr h2
    _ ≤ log L^a * log L := by gcongr
    _ = log L^(a+1) := (pow_succ _ _).symm
    _ ≤ _ := pow_le_pow_right₀ hx1 hab
theorem eventually_class_count (hA : 1 ≤ A) :
    ∀ᶠ L : ℝ in atTop, ∃ N : ℕ, N ≤ ⌈(log L)^((Par.b+3:ℕ):ℝ)⌉₊ ∧
      (log (A*L))^(((Par.b:ℕ):ℝ)+2) ≤ Fintype.card (Bool × Fin N) ∧
      (Fintype.card (Bool × Fin N):ℝ) ≤ 3 * (log (A*L))^(((Par.b:ℕ):ℝ)+2) := by
  filter_upwards [eventually_gt_atTop 0, tendsto_log_atTop.eventually
    (eventually_ge_atTop (max (exp 1) ((Par.b+2 : ℕ) * log A)))] with L hL0 hL1
  have hL := power_b hA (show Par.b+2 < Par.b+3 by dec) hL0 ((le_max_left _ _).trans hL1)
    ((le_max_right _ _).trans hL1)
  have ht : 1 ≤ (log (A*L))^(((Par.b:ℕ):ℝ)+2) ∧
      (log (A*L))^(((Par.b:ℕ):ℝ)+2) ≤ (log L)^((Par.b+3:ℕ):ℝ) := by
    rw [show ((Par.b:ℕ):ℝ)+2 = ((Par.b+2:ℕ):ℝ) by push_cast; ring]; exact hL
  exact choose_count ht.1 (ht.2.trans (Nat.le_ceil _))
theorem eventually_op (hA : 1 ≤ A) :
    ∀ᶠ L : ℝ in atTop, exp (-((log L)^((10*Par.b+40:ℕ):ℝ))) ≤
      exp (-((log (A*L))^(10*((Par.b:ℕ):ℝ)+20))) := by
  filter_upwards [eventually_gt_atTop 0, tendsto_log_atTop.eventually
    (eventually_ge_atTop (max (exp 1) ((10*Par.b+20 : ℕ) * log A)))] with L hL0 hL1
  have hL := power_b hA (show 10*Par.b+20 < 10*Par.b+40 by dec) hL0
    ((le_max_left _ _).trans hL1) ((le_max_right _ _).trans hL1)
  rw [exp_le_exp, neg_le_neg_iff]
  rw [show 10*((Par.b:ℕ):ℝ)+20 = ((10*Par.b+20:ℕ):ℝ) by push_cast; ring]
  exact hL.2
end
end Tilt
end SourceTiltChoice
section SourceTiltApplication
namespace Tilt
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Tilt hiding MaySelect SamplingScale Selected eventual_suite eventually_class_count eventually_op eventually_ordinary_counts eventually_sampling eventually_select ordinary_counts select_for_moments selected_of_sample suite_count suite_trials tol_exact tolerance_width
open Real Filter
open Bounty.Regular82.Parity
open Bounty.Regular82.MarkedQC hiding suite_estimate suite_far
open Tres.MarkedQC
open Bounty.Regular82.Series
open scoped Classical
noncomputable section
section Selection
variable {V : Type} [Fintype V] {N : ℕ} {G : SimpleGraph V} {M δ J e A L : ℝ}
theorem selected_of_sample {Q : Bool × Fin N → Set V} {a : Trial (Bool × Fin N) V}
    (hA : 1 ≤ A) (hL : 0 < L) (hl : 0 < log L) (hbound : A ≤ log L ^ (Par.b-8))
    (hN : 0 < (Fintype.card (Bool × Fin N) : ℝ))
    (hM : M = A*L / Fintype.card (Bool × Fin N)) (hd : δ = (log (A*L))^(-((Par.b:ℕ):ℝ)))
    (hb : Law (fun i => Condition.unif (Q i)))
    (hs : Trials (fun i => Condition.unif (Q i)) a (A * L) M δ J e)
    (s : Sampled (fun i => Condition.unif (Q i)) G (fun _ => 0) (A*L) M δ J
      (localTest a) (globalTest a)) :
    Selected G Q a A L := by
  obtain ⟨μ,n,X,_,hn,hx,hok,hinj,hdeg,_,hlocal,hglobal⟩ := s.witness hb
  have hg := good_of_pass (a := a) (hs n hn) hlocal hglobal
  have he : 0 < log (A*L) := hl.trans_le
    (log_le_log hL (le_mul_of_one_le_left hL.le hA))
  have hm : M * Fintype.card (Bool × Fin N) = A * L := by
    rw [hM, div_mul_cancel₀ _ hN.ne']
  rw [hd] at hn
  obtain ⟨ht,hc⟩ := ordinary_counts hA hL hl hbound hm hn
  rw [tol_exact he, hM] at hn
  refine ⟨n,X,hn,ht,?_,?_,hinj,hok,?_,hg⟩
  · rw [Int.natCast_mul, ← mul_assoc]
    exact hc
  · intro j
    have hp := hx j
    by_contra h
    simp [Condition.unif, Trace.uniform, h] at hp
  · rw [hd, tol_exact he] at hdeg
    exact hdeg
end Selection
def MaySelect (A L c e : ℝ) (N : ℕ) : Prop :=
  let K := A * L
  let M := K / Fintype.card (Bool × Fin N)
  let δ := (log K)^(-((Par.b:ℕ):ℝ))
  let J := (log K)^(4*((Par.b:ℕ):ℝ)+5)
  let R := (log K)^(10*((Par.b:ℕ):ℝ)+20)
  ∀ (V : Type) [Fintype V] (G : SimpleGraph V) (Q : Bool × Fin N → Set V)
    (a : Trial (Bool × Fin N) V),
    (∀ i, exp (c*K) ≤ ((Q i).ncard : ℝ)) →
    (∀ i j, i ≠ j → Pool.NormLE (Q i) (Q j) (Pool.actualSign G) (exp (-R))) →
    Trials (fun i => Condition.unif (Q i)) a K M δ J e →
    Selected G Q a A L
theorem eventually_select {A c e : ℝ} (hA : 1 ≤ A) (hc : 0 < c) (he : 0 < e) :
    ∀ᶠ L : ℝ in atTop, ∃ N : ℕ, N ≤ ⌈(log L)^((Par.b+3:ℕ):ℝ)⌉₊ ∧
      (log (A*L))^(((Par.b:ℕ):ℝ)+2) ≤ Fintype.card (Bool × Fin N) ∧
      (Fintype.card (Bool × Fin N):ℝ) ≤ 3 * (log (A*L))^(((Par.b:ℕ):ℝ)+2) ∧
      MaySelect A L c e N := by
  have ha := zero_lt_one.trans_le hA
  filter_upwards [(tendsto_id.const_mul_atTop ha).eventually
    (eventually_scales (by exact_mod_cast (by dec : 1 < Par.b) : (1:ℝ) < Par.b) hc he),
    eventually_class_count hA, eventually_gt_atTop (0 : ℝ),
    tendsto_log_atTop.eventually (eventually_gt_atTop 0),
    Scale.log_power_large (Par.b-8) (by dec) A] with L hb hchoice hL hl hbound
  obtain ⟨N,hN,hlo,hhi⟩ := hchoice
  refine ⟨N,hN,hlo,hhi,?_⟩
  have b := hb (Fintype.card (Bool × Fin N)) hlo hhi
  unfold MaySelect
  intro K M δ J R V _ G Q a hs hop ht
  obtain ⟨hbase,hatom,hcross,hext⟩ := Condition.tilt_inputs Q hs hop
  have hpositive := zero_lt_one.trans_le b.mpos
  have hsample := qe (p := fun _ => 0) (F := globalTest a) (T := localTest a) b rfl hbase hatom
    (fun _ => le_rfl) (by simp) hcross hext
    (fun h _ => ht.local_bound hbase b.toRoom.Kpos.le b.δpos.le h) ht.global_bound
  exact selected_of_sample hA hL hl hbound hpositive rfl rfl hbase ht hsample
end
end Tilt
end SourceTiltApplication
section SourceSupport82Window
namespace Support82
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Support82 hiding Window eventually_window
open Filter Real
open Bounty.Regular82.CBS hiding M_pos_uniform cutoff cutoff_large moment_window prior_cost prior_scalar prior_scalar_pow support_decay tail_uniform tilt_window
open Tres.CBS
noncomputable section
variable {A ξ L : ℝ}
structure Window (A ξ L : ℝ) : Prop where
  large : 1 ≤ A * L
  many : 3 ≤ cutoff A L
  marks : cutoff A L + 1 ≤ ⌊A * L / (log (A * L)) ^ ((4:ℝ) * Par.b + 5)⌋₊
  density : 2 / ((log (A * L)) ^ (-((Par.b:ℕ):ℝ)) / 10000) ≤ ξ * L
theorem eventually_window (hA : 1 ≤ A) (hξ : 0 < ξ) :
    ∀ᶠ L : ℝ in atTop, Window A ξ L := by
  have ha := zero_lt_one.trans_le hA
  have ht : Tendsto (fun L : ℝ => A * L) atTop atTop := tendsto_id.const_mul_atTop ha
  filter_upwards [ht.eventually (eventually_gt_atTop 1), cutoff_large hA 0 3,
    ht.eventually (log_power Par.b (20000 * A / ξ))] with L hk hc he
  have hl := log_pos hk
  simp only [pow_zero, mul_one] at hc
  refine ⟨hk.le, by exact_mod_cast hc, ?_, ?_⟩
  · rw [show (4:ℝ) * Par.b + 5 = (((4*Par.b+5):ℕ):ℝ) by norm_num, rpow_natCast]
    apply Nat.le_floor
    rw [Nat.cast_add, Nat.cast_one]
    have hh : (cutoff A L : ℝ) ≤ A * L / (10 * log (A * L)^(4*Par.b+5)) :=
      Nat.floor_le (div_nonneg (zero_le_one.trans hk.le) (by positivity))
    rw [mul_comm (10:ℝ), ← div_div] at hh
    linarith only [hh, hc]
  · rw [rpow_neg hl.le, show ((Par.b:ℕ):ℝ) = ((Par.b:ℕ):ℝ) by norm_num, rpow_natCast]
    change 20000 * A / ξ * log (A * L) ^ Par.b ≤ A * L at he
    rw [div_mul_eq_mul_div, div_le_iff₀ hξ] at he
    have hd : 20000 * log (A * L) ^ Par.b ≤ ξ * L := by
      apply le_of_mul_le_mul_left _ ha
      linarith only [he]
    refine le_trans (le_of_eq ?_) hd
    rw [div_div_eq_mul_div, div_inv_eq_mul]
    ring
end
end Support82
end SourceSupport82Window
section SourceTiltScale
namespace Tilt
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Tilt hiding MaySelect SamplingScale Selected eventual_suite eventually_class_count eventually_op eventually_ordinary_counts eventually_sampling eventually_select ordinary_counts select_for_moments selected_of_sample suite_count suite_trials tol_exact tolerance_width
open Real Filter
open Bounty.Regular82.Parity
open Bounty.Regular82.MarkedQC hiding suite_estimate suite_far
open Tres.MarkedQC
open Bounty.Regular82.Support82 hiding Window eventually_window
open Tres.Support82
open scoped Classical
noncomputable section
structure SuiteScale (A ξ η ρ D L : ℝ) : Prop extends Window A ξ L where
  log_large : 1 ≤ log (A * L)
  tilt_le : ρ ≤ 1/2
  far : ∀ k z p : ℕ, (k:ℝ) ≤ 2*A*L → (z:ℝ) ≤ exp (D*L) →
    p ≤ (Scale.senders L + 1)^k → FarCost A ξ η ρ L (Scale.senders L) k z p
omit [Par] in
theorem eventual_suite {A ξ η D : ℝ} (hA : 1 ≤ A) (hξ : 0 < ξ)
    (hη : 0 < η) (hD : 0 ≤ D) :
    ∃ ρ : ℝ, 0 < ρ ∧ ∀ [Par], ∀ᶠ L : ℝ in atTop, SuiteScale A ξ η ρ D L := by
  obtain ⟨ρ,hρ,hle,hfar⟩ := CBS.far_global_cost hA hξ hη hD
  refine ⟨ρ,hρ,?_⟩
  intro _
  have ha := zero_lt_one.trans_le hA
  filter_upwards [eventually_window hA hξ, hfar, (tendsto_log_atTop.comp
    (tendsto_id.const_mul_atTop ha)).eventually (eventually_ge_atTop 1)] with L hw hf hl
  exact ⟨hw,hl,hle,hf⟩
variable {A ξ η ρ D L : ℝ} {C : Type} [Fintype C]
theorem suite_count (s : SuiteScale A ξ η ρ D L)
    (hC : 0 < (Fintype.card C : ℝ)) {n : C → ℕ}
    (hn : distance (A*L / Fintype.card C) n ≤ (log (A*L))^(-((Par.b:ℕ):ℝ)) * (A*L)) :
    (Fintype.card (Pos n) : ℝ) ≤ 2 * A * L := by
  have ht := (total_distance n (div_mul_cancel₀ (A*L) hC.ne')).trans hn
  have hp : (log (A*L))^(-((Par.b:ℕ):ℝ)) ≤ 1 :=
    Real.rpow_le_one_of_one_le_of_nonpos s.log_large (by norm_num)
  linarith [mul_le_of_le_one_left (zero_le_one.trans s.large) hp, (abs_le.mp ht).2]
structure SamplingScale (A c ξ η ρ D L : ℝ) (N : ℕ) : Prop
    extends SuiteScale A ξ η ρ D L where
  enough : 0 < (Fintype.card (Bool × Fin N) : ℝ)
  crop : N ≤ ⌈(log L)^((Par.b+3:ℕ):ℝ)⌉₊
  upper : (Fintype.card (Bool × Fin N):ℝ) ≤ 3 * (log (A*L))^(((Par.b:ℕ):ℝ)+2)
  sender : (Scale.senders L : ℝ) ≤ L
  tests : ∀ t k : ℕ, (t : ℝ) ≤ L → (k : ℝ) ≤ 2 * A * L →
    ((1 + t + 2*t^2 + t^3 + 2*t*k + t*k^2 : ℕ) : ℝ) + 1 ≤ exp (ξ * L / 4)
  applyQE : MaySelect A L c (ξ/(4*A)) N
omit [Par] in
theorem eventually_sampling {A c ξ η D : ℝ} (hA : 1 ≤ A) (hc : 0 < c) (hξ : 0 < ξ)
    (hη : 0 < η) (hD : 0 ≤ D) :
    ∃ ρ : ℝ, 0 < ρ ∧ ∀ [Par], ∀ᶠ L : ℝ in atTop, ∃ N : ℕ, SamplingScale A c ξ η ρ D L N := by
  have ha := zero_lt_one.trans_le hA
  obtain ⟨ρ,hρ,hs⟩ := eventual_suite hA hξ hη hD
  refine ⟨ρ,hρ,?_⟩
  intro _
  filter_upwards [hs, eventually_select hA hc (show 0 < ξ/(4*A) by positivity),
    eventually_tests hA hξ, CBS.senders_upper] with L hL hselect ht hsend
  obtain ⟨N,hN,hlo,hhi,hqe⟩ := hselect
  exact ⟨N,hL,lt_of_lt_of_le (Real.rpow_pos_of_pos (zero_lt_one.trans_le hL.log_large)
    _) hlo,hN,hhi,hsend,ht,hqe⟩
end
end Tilt
end SourceTiltScale
section SourceSupport82Safe
namespace Support82.Budget
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Support82 hiding Window eventually_window
open Bounty.Regular82.Support82.Budget
open Finset Real Function
open Bounty.Regular82.Spectrum
open Bounty.Regular82.MarkedQC hiding suite_estimate suite_far
open Tres.MarkedQC
open scoped Classical
noncomputable section
variable {I J Z H Y X F : Type} [Fintype I] [Fintype J] [Fintype Z] [AddCommGroup Z]
  [Fintype H] [Fintype Y] [Fintype X]
  {A ξ δ L R d : ℝ} {g u r h z : ℕ} {μ : J → X → ℝ}
  (b : Budget A ξ δ L g u r)
include b
end
end Support82.Budget
end SourceSupport82Safe
section SourceTiltSuite
namespace Tilt
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Tilt hiding MaySelect SamplingScale Selected eventual_suite eventually_class_count eventually_op eventually_ordinary_counts eventually_sampling eventually_select ordinary_counts select_for_moments selected_of_sample suite_count suite_trials tol_exact tolerance_width
open Real Filter
open Bounty.Regular82.Parity
open Bounty.Regular82.MarkedQC hiding suite_estimate suite_far
open Tres.MarkedQC
open Bounty.Regular82.Support82 hiding Window eventually_window
open Tres.Support82
open scoped Classical
noncomputable section
variable {A ξ η ρ D L δ R : ℝ} {g u r : ℕ}
  {C I V Y Z F : Type} [Fintype C] [Fintype I] [Fintype V] [Fintype Y]
  [Fintype Z] [AddCommGroup Z] {base : C → V → ℝ}
  {Λ : (C → ℕ) → Type} [∀ n, Fintype (Λ n)]
theorem suite_trials (b : Budget A ξ δ L g u r) (s : SuiteScale A ξ η ρ D L)
    (a : I → Z → ℝ) (χ : Z → F → ℝ) (p : Y → F) (ν : I → Y → ℝ)
    (U : V → Y → ℝ) (i₀ : I) (tests : ∀ n, Λ n → Query (Pos n) I V Y)
    (hC : 0 < (Fintype.card C : ℝ)) (ht : Fintype.card I = Scale.senders L)
    (ht' : (Fintype.card I : ℝ) ≤ L) (hz : (Fintype.card Z : ℝ) ≤ exp (D*L))
    (hm : ∀ i, ∑ w, |a i w|^g ≤ exp (ξ * L / 100))
    (hR : 0 ≤ R) (hr : R ≤ exp (-(2 * ξ * L)))
    (hχ : ∀ w x, |χ w x| = 1) (hν : Law ν) (hu : ∀ x y, |U x y| = 1)
    (hb : Law base) (hop : ∀ j i, Spectrum.op (base j) (ν i) U R)
    (hc : ∀ n, (Fintype.card (Pos n) : ℝ) ≤ 2 * A * L →
      (Fintype.card (Λ n) : ℝ) + 1 ≤ exp (ξ * L / 4)) :
    Trials base (fun n => suite a χ p ν U i₀ (tests n) (exp (-(δ*L))) r (CBS.cutoff A L)
      u η ρ L) (A*L) (A*L / Fintype.card C) ((log (A*L))^(-((Par.b:ℕ):ℝ)))
      ((log (A*L))^(4*((Par.b:ℕ):ℝ)+5)) (ξ/(4*A)) := by
  intro n hn
  have hk := suite_count s hC hn
  have hf (J : Type) [Fintype J] (hk' : (Fintype.card J : ℝ) ≤ 2 * A * L) :
      FarCost A ξ η ρ L (Fintype.card I) (Fintype.card J) (Fintype.card Z)
      (Spectrum.tiltChoices J (Fintype.card I) ρ).card := by
    rw [ht]
    exact s.far _ _ _ hk' hz (Spectrum.tilt_card _ _)
  have hv := suite_safe b a χ p ν U i₀ (tests n) ht' hm hk hR hr s.density hχ hν hu
    (lawAt_law hb n) (fun j i => hop j.1 i) s.marks (hc n hk) s.large s.tilt_le (hf (Pos n) hk)
  convert! hv using 1
end
end Tilt
end SourceTiltSuite
section SourceTiltFinal
namespace Tilt
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Tilt hiding MaySelect SamplingScale Selected eventual_suite eventually_class_count eventually_op eventually_ordinary_counts eventually_sampling eventually_select ordinary_counts select_for_moments selected_of_sample suite_count suite_trials tol_exact tolerance_width
open Real Filter
open Bounty.Regular82.Parity
open Bounty.Regular82.MarkedQC hiding suite_estimate suite_far
open Tres.MarkedQC
open Bounty.Regular82.Support82 hiding Window eventually_window
open Tres.Support82
open scoped Classical
noncomputable section
variable {A c ξ η ρ D L δ R : ℝ} {g u r N : ℕ}
  {I V Z F : Type} [Fintype I] [Fintype V] [Fintype Z] [AddCommGroup Z]
  {G : SimpleGraph V} {Q : Bool × Fin N → Set V}
theorem select_for_moments (b : Budget A ξ δ L g u r) (s : SamplingScale A c ξ η ρ D L N)
    (a : I → Z → ℝ) (χ : Z → F → ℝ) (p : V → F) (ν : I → V → ℝ)
    (U : V → V → ℝ) (i₀ : I)
    (ref : Bool → V → V → ZMod 2) (bank : V → Prop)
    (ht : Fintype.card I = Scale.senders L) (hz : (Fintype.card Z : ℝ) ≤ exp (D*L))
    (hm : ∀ i, ∑ w, |a i w|^g ≤ exp (ξ * L / 100))
    (hR : 0 ≤ R) (hr : R ≤ exp (-(2 * ξ * L)))
    (hχ : ∀ w x, |χ w x| = 1) (hν : Law ν) (hu : ∀ x y, |U x y| = 1)
    (hop : ∀ j i, Spectrum.op (Condition.unif (Q j)) (ν i) U R)
    (hs : ∀ i, exp (c*(A*L)) ≤ ((Q i).ncard : ℝ))
    (hact : ∀ i j, i ≠ j → Pool.NormLE (Q i) (Q j) (Pool.actualSign G)
      (exp (-((log (A*L))^(10*((Par.b:ℕ):ℝ)+20))))) :
    Selected G Q (fun n => suite a χ p ν U i₀
      (Moment.query (I := I) G ref (ordinarySide (n := n)) bank)
      (exp (-(δ*L))) r (CBS.cutoff A L) u η ρ L) A L := by
  have hb := (Condition.tilt_inputs Q hs hact).1
  have ht' : (Fintype.card I : ℝ) ≤ L := by rw [ht]; exact s.sender
  apply s.applyQE V G Q _ hs hact
  refine suite_trials (Λ := fun n => Moment.Test I (Pos n)) b s.toSuiteScale a χ p ν U i₀
    (fun n => Moment.query G ref (ordinarySide (n := n)) bank) s.enough ht ht' hz hm hR hr
    hχ hν hu hb hop ?_
  intro n hk
  rw [Moment.test_card]
  exact s.tests _ _ ht' hk
end
end Tilt
end SourceTiltFinal
section SourceConditionSizes
namespace Condition
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Condition hiding Allowed allowed_gp alpha caps_of_growth column data_factor eventually_allowed eventually_caps eventually_condition eventually_matrix from_prepared gp_comparison nClass_bound prior prior_small qeBound small_tiny sqrt_column theta theta_eq tiny
open Real Filter
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
noncomputable section
def qeBound (A L : ℝ) := exp (-((log (A*L))^(10*((Par.b:ℕ):ℝ)+20)))
theorem nClass_bound :
    ∀ᶠ L : ℝ in atTop, ∀ N : ℕ, N ≤ ⌈(log L)^((Par.b+3:ℕ):ℝ)⌉₊ → (N : ℝ) ≤ L := by
  filter_upwards [(raw_tendsto (Par.b+3)).eventually (eventually_ge_atTop 2),
    tendsto_log_atTop.eventually (eventually_ge_atTop 1)] with L h he
  intro N hN
  have he' : 0 < log L := by linarith
  unfold raw at h
  have hm := (le_div_iff₀ (by positivity)).mp h
  have hc : (N : ℝ) ≤ (⌈(log L)^((Par.b+3:ℕ):ℝ)⌉₊ : ℝ) := by exact_mod_cast hN
  rw [show ((Par.b+3:ℕ):ℝ) = (↑(Par.b+3:ℕ):ℝ) by norm_num, Real.rpow_natCast] at hc
  linarith only [hc,hm,one_le_pow₀ he (n := (Par.b+3)),
    Nat.ceil_lt_add_one (by positivity : 0 ≤ (log L)^(Par.b+3))]
theorem gp_comparison {A : ℝ} (hA : 1 ≤ A) :
    ∀ᶠ L : ℝ in atTop,
      exp (-((log L)^((10*Par.b+300:ℕ):ℝ))) ≤ qeBound A L ∧
      3 * exp (-(log L)^(10*Par.b+298) / 8) ≤ qeBound A L := by
  filter_upwards [Tilt.eventually_op hA,
    tendsto_log_atTop.eventually (eventually_ge_atTop 64)] with L ht he
  have h1 : 1 ≤ log L := by linarith
  have h2 : 1 ≤ (log L) ^ (10*Par.b+40) := one_le_pow₀ h1
  have h3 : (log L) ^ (10*Par.b+40) * 64 ≤ (log L)^(10*Par.b+298) :=
    (mul_le_mul_of_nonneg_left he (by linarith : 0 ≤ (log L)^(10*Par.b+40))).trans
      ((pow_succ _ _).symm.le.trans (pow_le_pow_right₀ h1 (by dec)))
  have hr : exp (-((log L)^(10*Par.b+40))) ≤ qeBound A L := by
    rw [Real.rpow_natCast] at ht
    exact ht
  constructor
  · refine le_trans ?_ hr
    rw [exp_le_exp, neg_le_neg_iff,
      show ((10*Par.b+300:ℕ):ℝ) = (↑(10*Par.b+300:ℕ):ℝ) by norm_num, Real.rpow_natCast]
    exact pow_le_pow_right₀ h1 (by dec)
  · have h4 : 3 ≤ exp 2 := by linarith [add_one_le_exp (2:ℝ)]
    refine (mul_le_mul_of_nonneg_right h4 (exp_pos _).le).trans (le_trans ?_ hr)
    rw [← exp_add, exp_le_exp]
    linarith only [h2,h3]
end
end Condition
end SourceConditionSizes
section SourceConditionSmall
namespace Condition
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Condition hiding Allowed allowed_gp alpha caps_of_growth column data_factor eventually_allowed eventually_caps eventually_condition eventually_matrix from_prepared gp_comparison nClass_bound prior prior_small qeBound small_tiny sqrt_column theta theta_eq tiny
open Real Filter
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
noncomputable section
def alpha (L : ℝ) := exp (-(log L)^(10*Par.b+298))
def theta (L : ℝ) := exp (-(log L)^(10*Par.b+298) / 2)
def column (L : ℝ) := exp (-(log L)^(10*Par.b+298) / 4)
def tiny (L : ℝ) := exp (-(log L)^(10*Par.b+298) / 8)
def prior (L : ℝ) := exp (-(log L)^(10*Par.b+299))
theorem small_tiny : ∀ᶠ L : ℝ in atTop, tiny L ≤ 1 / (64 * L^2) := by
  filter_upwards [eventually_ge_atTop (8:ℝ),
    tendsto_log_atTop.eventually (eventually_ge_atTop 32)] with L hL he
  have hp : 0 < L := by linarith
  have hp' : 1 ≤ log L := by linarith
  have hh : 32 * log L ≤ log L ^ (10*Par.b+298) := by
    rw [pow_succ]
    exact mul_le_mul_of_nonneg_right (he.trans (le_self_pow₀ hp' (by dec))) (by linarith)
  calc
    _ ≤ exp (-(4 * log L)) := exp_le_exp.mpr (by linarith)
    _ = 1 / L^4 := by
      rw [exp_neg, one_div, show (4:ℝ) = (↑(4:ℕ) : ℝ) by norm_num, exp_nat_mul, exp_log hp]
    _ ≤ _ := by
      apply one_div_le_one_div_of_le (by positivity)
      calc
        _ ≤ L^2 * L^2 := mul_le_mul_of_nonneg_right (by nlinarith) (sq_nonneg _)
        _ = _ := by ring
theorem prior_small {L : ℝ} (h : 4 ≤ log L) :
    prior L ≤ alpha L * tiny L ∧ prior L ≤ theta L / 32 := by
  have h1 : 1 ≤ log L := by linarith
  have hp : 4 ≤ log L ^ (10*Par.b+298) := h.trans (le_self_pow₀ h1 (by dec))
  have h2 : 4 * log L ^ (10*Par.b+298) ≤ log L ^ (10*Par.b+299) := by
    rw [pow_succ' (log L) (10*Par.b+298)]
    exact mul_le_mul_of_nonneg_right h (by linarith)
  constructor
  · unfold prior alpha tiny
    rw [← exp_add, exp_le_exp]
    linarith
  · rw [le_div_iff₀ (by norm_num : (0:ℝ) < 32)]
    have hl : (32:ℝ) ≤ exp 10 := by
      have hx := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 2)
        (show 2 ≤ exp 1 by linarith [add_one_le_exp (1:ℝ)]) 10
      rw [← exp_nat_mul] at hx
      norm_num at hx
      linarith
    unfold prior theta
    calc
      _ ≤ exp (-(log L)^(10*Par.b+299)) * exp 10 := by gcongr
      _ ≤ _ := by rw [← exp_add, exp_le_exp]; linarith
theorem data_factor {t : ℕ} {L δ ξ η H D x f r : ℝ}
    (hL : 1 ≤ L) (ht : (t:ℝ) ≤ L) (hδ : 0 ≤ δ) (hd : δ ≤ 1 / (64 * L^2))
    (hf : f ≤ 1/16) (hξ : 0 ≤ ξ) (he : ξ ≤ 1/32)
    (hr : r ≤ 1/16) (hH : 0 < H) (hD : D ≤ H/8)
    (hx : x ≤ η) (hη : 0 ≤ η) (hc : η ≤ alpha L * (1 / (64 * L ^ 2))) :
    (1 + δ)^t * f + 16 * ξ ^ 2 + 16 * ξ ^ 2 + r + D / H +
      ((t:ℝ)^2 * x + 3 * t * η) / alpha L < 1 := by
  have hp : 0 < L := by linarith
  have hfac : (t:ℝ) * δ ≤ 1/2 := by
    calc
      _ ≤ L * (1 / (64 * L ^ 2)) := by gcongr
      _ = 1 / (64 * L) := by field_simp
      _ ≤ _ := one_div_le_one_div_of_le (by norm_num) (by linarith)
  have h1 := mul_le_mul_of_nonneg_left hf (pow_nonneg (by positivity : 0 ≤ 1+δ) t)
  have h2 := word_factor hδ hfac
  have h3 := pow_le_pow_left₀ hξ he 2
  have h4 : D / H ≤ 1/8 := (div_le_iff₀ hH).mpr (by linarith)
  have h5 := risk_factor hL (Nat.cast_nonneg t) ht hx hη (exp_pos _) hc
  unfold alpha at *
  linarith only [h1,h2,h3,h4,h5,hr]
end
end Condition
end SourceConditionSmall
section SourceConditionCaps
namespace Condition
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Condition hiding Allowed allowed_gp alpha caps_of_growth column data_factor eventually_allowed eventually_caps eventually_condition eventually_matrix from_prepared gp_comparison nClass_bound prior prior_small qeBound small_tiny sqrt_column theta theta_eq tiny
open Real Filter
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
noncomputable section
structure Caps (ξ L : ℝ) : Prop where
  large : 1 ≤ L
  tiny_bound : tiny L ≤ 1 / (64 * L^2)
  flat : wordCost ξ L ≤ 1 / (64 * L^2)
  op : opCost ξ L ≤ 1 / 32
  negligible : wordCost ξ L ≤ tiny L
  edits : prior L ≤ alpha L * (1 / (64 * L^2))
  atoms : (exp (L / 2))⁻¹ ≤ prior L
  trim : 2 * (16 * prior L) ≤ theta L
  trim_again : ∀ n : ℕ, (n:ℝ) ≤ L → 2 * n * theta L ≤ column L
  retained : prior L + alpha L / theta L ≤ 1/8
theorem theta_eq (L : ℝ) : theta L = column L * column L := by
  unfold theta column
  rw [← exp_add]
  apply congrArg Real.exp
  ring
theorem sqrt_column (L : ℝ) : √(column L) = tiny L := by
  unfold column tiny
  rw [show -(log L)^(10*Par.b+298) / 4 = -(log L)^(10*Par.b+298) / 8 + -(log L)^(10*Par.b+298) / 8 by ring,
    Real.exp_add, Real.sqrt_mul_self (Real.exp_pos _).le]
theorem caps_of_growth {ξ L : ℝ} (hL : 1 ≤ L) (he : 4 ≤ log L)
    (hm : (log L)^(10*Par.b+299) ≤ (1/2) * L) (hn : (log L)^(10*Par.b+299) ≤ ξ / 8 * L)
    (ht : tiny L ≤ 1 / (64 * L^2)) : Caps ξ L := by
  have he' : 1 ≤ log L := by linarith
  have hp : 1 ≤ (log L)^(10*Par.b+299) := one_le_pow₀ he'
  have h := prior_small he
  have h₁ : wordCost ξ L ≤ prior L := exp_le_exp.mpr (by linarith only [hn])
  have h₂ : opCost ξ L ≤ wordCost ξ L := exp_le_exp.mpr (by linarith only [hp,hn])
  have h₃ : prior L ≤ alpha L * (1 / (64 * L^2)) :=
    h.1.trans (mul_le_mul_of_nonneg_left ht (exp_pos _).le)
  have hα : alpha L ≤ 1 := exp_le_one_iff.mpr (by
    have : 0 ≤ (log L)^(10*Par.b+298) := by positivity
    exact neg_nonpos.mpr this)
  have h₄ : prior L ≤ tiny L :=
    h.1.trans (mul_le_of_le_one_left (exp_pos _).le hα)
  have hθ : theta L ≤ column L := exp_le_exp.mpr (by
    have : 0 ≤ (log L)^(10*Par.b+298) := by positivity
    linarith only [this])
  have hc : column L ≤ tiny L := exp_le_exp.mpr (by
    have : 0 ≤ (log L)^(10*Par.b+298) := by positivity
    linarith only [this])
  have hf := h₁.trans h₄
  have hs := inv_bound hL
  refine ⟨hL, ht, hf.trans ht, ?_, hf, h₃, ?_, ?_, ?_, ?_⟩
  · linarith only [h₂,hf,ht,hs]
  · rw [← exp_neg]; exact exp_le_exp.mpr (by linarith only [hm])
  · linarith only [h.2]
  · intro n hn'
    have hl : 0 < L := by linarith only [hL]
    have hx : 2 * n * column L ≤ 1 := by
      calc
        _ ≤ 2 * L * (1 / (64 * L^2)) := by
          exact mul_le_mul (by gcongr) (hc.trans ht) (exp_pos _).le (by positivity)
        _ = 1 / (32 * L) := by field_simp; norm_num
        _ ≤ 1 := (div_le_one (by positivity)).mpr (by linarith)
    rw [theta_eq, ← mul_assoc]
    exact mul_le_of_le_one_left (exp_pos _).le hx
  · have hαθ : alpha L / theta L = theta L := by
      unfold alpha theta
      rw [← exp_sub]
      apply congrArg Real.exp
      ring
    rw [hαθ]
    linarith only [h₄,ht,hs,hθ,hc]
theorem eventually_caps {ξ : ℝ} (hξ : 0 < ξ) : ∀ᶠ L : ℝ in atTop, Caps ξ L := by
  filter_upwards [eventually_ge_atTop (1:ℝ), tendsto_log_atTop.eventually (eventually_ge_atTop 4),
    log_power_le (1/2) (by norm_num) (10*Par.b+299), log_power_le (ξ/8) (by positivity) (10*Par.b+299),
    small_tiny] with L hL he hm hn ht
  exact caps_of_growth hL he hm hn ht
end
end Condition
end SourceConditionCaps
section SourceConditionScale
namespace Condition
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Condition hiding Allowed allowed_gp alpha caps_of_growth column data_factor eventually_allowed eventually_caps eventually_condition eventually_matrix from_prepared gp_comparison nClass_bound prior prior_small qeBound small_tiny sqrt_column theta theta_eq tiny
open Real Filter
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
noncomputable section
structure Allowed (A σ ξ L : ℝ) : Prop where
  positive : 0 < senders L
  moment : 0 < momentLimit L
  flat : wordCost ξ L < 1
  budget : ∀ y f : ℝ, sideSize σ L ≤ y → f ≤ 1/16 →
    (1 + wordCost ξ L) ^ senders L * f + 16 * opCost ξ L ^ 2 + 16 * opCost ξ L ^ 2 +
      prior L + ((senders L : ℝ)^2 + (senders L : ℝ)^3 * gamma L) / momentLimit L +
      ((senders L : ℝ)^2 * y⁻¹ + 3 * senders L * prior L) / alpha L < 1
  retained : prior L + alpha L / theta L ≤ 1/8
  class_bound : classSize A L ≤ gpFraction L / 8 * sideSize σ L
  word_bound : opCost ξ L ≤ wordCost ξ L * √((gpFraction L / 8) *
    ((1 - wordCost ξ L) / Fintype.card (Bank.Word (width L))))
  gp_norm : exp (-((log L)^((10*Par.b+300:ℕ):ℝ))) ≤ qeBound A L
  classes : ∀ N : ℕ, N ≤ ⌈(log L)^((Par.b+3:ℕ):ℝ)⌉₊ →
    ClassBudget N (sideSize σ L) (gpSize σ L) (gpFraction L) (opCost ξ L)
      (prior L) (theta L) (column L) (wordCost ξ L) (qeBound A L)
theorem eventually_allowed {A σ ξ : ℝ} (hA : 1 ≤ A) (hs : 0 < σ)
    (hs' : σ < 1/4) (hξ : 0 < ξ) :
    ∀ᶠ L : ℝ in atTop, Allowed A σ ξ L := by
  filter_upwards [eventually_caps hξ, sides_size hA hs hs', sender_bound, variance_fits,
    countWords_le hξ, ratio_lean hξ, nClass_bound, gp_comparison hA,
    tendsto_log_atTop.eventually (eventually_gt_atTop 0)] with L hc hsize ht hv
      hw hr hn hg he
  have hl := zero_lt_one.trans_le hc.large
  have hr' := restrict_cost hξ hl he hr.1 hr.2 hw
  have hf : wordCost ξ L < 1 := lt_of_le_of_lt (hc.flat.trans (inv_bound hc.large)) (by norm_num)
  refine ⟨ht.1,hv.1,hf,?_,hc.retained,hsize.2.1,hr'.2,hg.1,?_⟩
  · intro y f hy hgood
    have ha : y⁻¹ ≤ prior L := by
      have he' := hsize.2.2.trans hy
      have h := one_div_le_one_div_of_le (exp_pos _) he'
      rw [one_div,one_div] at h
      exact h.trans hc.atoms
    have hp : prior L ≤ 1/16 := by
      have hα : alpha L ≤ 1 := exp_le_one_iff.mpr (neg_nonpos.mpr (by positivity))
      have h := hc.edits.trans
        (mul_le_of_le_one_left (by positivity) hα)
      exact (h.trans (inv_bound hc.large)).trans (by norm_num)
    exact data_factor hc.large ht.2 (exp_pos _).le hc.flat hgood (exp_pos _).le hc.op
      hp hv.1 hv.2 ha (exp_pos _).le hc.edits
  · intro N hN
    refine ⟨exp_pos _,hsize.1,exp_pos _,(exp_pos _).le,(exp_pos _).le,
      exp_pos _,hc.trim,exp_pos _,hc.trim_again N (hn N hN),(exp_pos _).le,hr'.1,?_⟩
    rw [sqrt_column]
    exact le_trans (by linarith only [hc.negligible] :
      wordCost ξ L + 2 * tiny L ≤ 3 * tiny L) hg.2
end
end Condition
end SourceConditionScale

-- Part013

section SourcePostEnvelope
namespace Post
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Post hiding at_scale envelope eventually_numeric finish_trial numeric parameters prior_scale window
open Real Filter
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open Bounty.Regular82.Parity
open Bounty.Regular82.Selection
open scoped Classical
noncomputable section
structure Envelope (A L ξ ρ : ℝ) : Prop where
  pos : 0 < L
  num : numeric A L
  count : ∀ k : ℝ, |k - A * L| ≤ tol A L → k ≤ 2 * A * L
  width : 1 + tol A L ≤ 3 * tol A L
  tilt : ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
    |2 * (h / (senders L : ℝ)) - 1| ≤ ρ
  mass : exp (-√L) ≤ Condition.prior L
  norm : (Condition.wordCost ξ L)^2 ≤ exp (-(2 * (ξ/8) * L))
theorem envelope {A ρ : ℝ} (hA : 1 ≤ A) (hρ : 0 < ρ) (ξ : ℝ)
    (hb₀ : bexp (6*A/ρ) ≤ Par.b) :
    ∀ᶠ L : ℝ in atTop, Envelope A L ξ ρ := by
  have ha := zero_lt_one.trans_le hA
  filter_upwards [eventually_gt_atTop (0:ℝ), eventually_numeric hA,
    tendsto_log_atTop.eventually (eventually_gt_atTop 0),
    Scale.log_power_large Par.b (by dec) 4,
    ((raw_tendsto Par.b).comp (tendsto_id.const_mul_atTop ha)).eventually (eventually_ge_atTop 1),
    eventually_ge_atTop (exp (exp 1)),(raw_tendsto ((10*Par.b+299)*2)).eventually (eventually_ge_atTop 1)]
      with L hL hu hl he hw hL₀ hm
  have ht := CBS.tilt_window_abs hA hρ hb₀ hL₀
  refine ⟨hL,hu,fun k hk => (Scale.window hA hL hl he hk).2,?_,ht,?_,?_⟩
  · have hh : 1 ≤ tol A L := hw
    linarith
  · rw [Condition.prior, exp_le_exp, neg_le_neg_iff]
    apply le_of_sq_le_sq _ (sqrt_nonneg _)
    rw [sq_sqrt hL.le, ← pow_mul]
    exact (one_le_div (by positivity : 0 < log L ^ ((10*Par.b+299)*2))).mp hm
  · unfold Condition.wordCost
    rw [pow_two, ← exp_add, exp_le_exp]
    exact le_of_eq (by ring)
variable {V F I : Type} [Fintype V] [Fintype I] [Fintype F] [AddCommGroup F]
    {A L ξ ρ D : ℝ}
theorem prior_scale {W : Type} {P : Finset V} {word : V → W} {p : V → F} {s : F}
    {w : I → W} {μ : Law (I → V)}
    (hp : Condition.Precount P word p w s μ (Condition.prior L / Fintype.card F)) :
    Condition.prior L ≤ (Fintype.card (AddChar F ℂ) : ℝ) *
      Fourier.mass (Spectrum.joint (Spectrum.fiberWeights P word w)) (Transform.total p) s := by
  obtain ⟨_,hr,_⟩ := Spectrum.fiber_prior hp
  rw [characters, mul_comm]
  exact (div_le_iff₀ (by positivity : 0 < (Fintype.card F : ℝ))).mp hr
end
end Post
end SourcePostEnvelope
section SourceCBSPrior
namespace CBS
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.CBS hiding M_pos_uniform cutoff cutoff_large moment_window prior_cost prior_scalar prior_scalar_pow support_decay tail_uniform tilt_window
open Filter Real
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
noncomputable section
variable {C l D δ : ℝ}
theorem prior_scalar_pow (hδ : 0 < δ) (N : ℕ) :
    ∀ᶠ L : ℝ in atTop, ∀ M P : ℝ, 0 ≤ M → M ≤ exp (δ*L/2) →
      exp (-(log L)^(10*Par.b+299)) ≤ P → exp (-(δ*L)) * M / P ≤ 1/L^N := by
  filter_upwards [log_power (10*Par.b+299) (4/δ), exp_linear (show 0 < δ/4 by positivity) N]
    with L h hN M P hM hM' hP
  rw [div_mul_eq_mul_div,div_le_iff₀ hδ] at h
  have h1 := mul_le_mul_of_nonneg_left hM' (exp_pos (-(δ * L))).le
  have hp := (exp_pos _).trans_le hP
  apply (div_le_div_of_nonneg_right h1 hp.le).trans
  apply (div_le_div_of_nonneg_left (by positivity) (exp_pos _) hP).trans
  rw [← exp_add, ← exp_sub]
  exact le_trans (exp_le_exp.mpr (by linarith only [h])) hN
theorem prior_scalar (hδ : 0 < δ) :
    ∀ᶠ L : ℝ in atTop, ∀ M P : ℝ, 0 ≤ M → M ≤ exp (δ*L/2) →
      exp (-(log L)^(10*Par.b+299)) ≤ P → exp (-(δ*L)) * M / P ≤ 1/L^7 :=
  prior_scalar_pow hδ 7
theorem prior_cost (hC : 1 ≤ C) (hl : 0 < l) (hD : 0 < D) (hδ : 0 < δ) (a : ℝ) :
    ∃ d : ℕ, ∀ᶠ L : ℝ in atTop, 2^(d+1)+2 ≤ senders L ∧
      ∀ R K P : ℝ, R ≤ 2*D*L*log 2 → 0 < K → K ≤ exp (a*L/(log L)^4) →
        exp (-(log L)^(10*Par.b+299)) ≤ P →
        exp (-(δ*L)) * Ent.momentCost C l R K d / P ≤ 1/L^7 := by
  obtain ⟨d,hd⟩ := prior_moment hC hl hD hδ a
  refine ⟨d,?_⟩
  filter_upwards [hd,prior_scalar hδ,eventually_gt_atTop (0:ℝ)] with L h hs hL
  refine ⟨h.1,?_⟩
  intro R K P hR hK hK' hP
  apply hs _ P (exp_pos _).le _ hP
  apply (h.2 R K hR hK hK').trans
  exact exp_le_exp.mpr (by linarith only [mul_pos hδ hL])
end
end CBS
end SourceCBSPrior
section SourceEntScale
namespace Ent
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Ent hiding PriorBound eventually_prior_bound
noncomputable section
open Finset Real Filter
open Bounty.Regular82.Selection
open Bounty.Regular82.Spectrum
open Bounty.Regular82.MarkedQC hiding suite_estimate suite_far
open Tres.MarkedQC
open scoped Classical
def PriorBound (l D δ a L : ℝ) : Prop :=
  ∀ {V S I J Λ F : Type} [Fintype V] [Fintype I] [Fintype J] [Fintype Λ]
    [AddCommGroup F] [Fintype F]
    {q : ℕ} {G : SimpleGraph V} {R : Set V} {bank : Bank.Design q S}
    {Q : Bool → Finset V} {P W T : Finset V} {A : Bool → V → V → ZMod 2}
    {Apm : V → V → ZMod 2} {f : Bank.Vertex S → V} {word : V → Bank.Word q}
    {ordEdit : Bool → V → Prop} {sendEdit : V → Prop}
    {p : V → F} {b : Bool → V → ℝ} {k : Bool → V → F → ℝ}
    {center size ε δ' η γ : ℝ}
    {w : I → Bank.Word q} {s : F} {μ : Law (I → V)} {d H α : ℝ}
    {o : J → Bool} {x : J → V} {i₀ : I} {tests : Λ → Query J I V V}
    {m h u : ℕ} {β ρ : ℝ},
    Trace.Prepared G R bank Q P W T A Apm f word ordEdit sendEdit p b k
      center size (D*L) l (exp (a*L/(log L)^4)) ε δ' η γ →
    Condition.Selected G Q P A sendEdit word p k w s μ d
      (exp (-(log L)^(10*Par.b+299))/Fintype.card F) H α →
    Fintype.card I = Scale.senders L → (∀ j, x j ∈ Q (o j)) → 2 ≤ m → 3 ≤ h →
    (suite (rowMoment p (fiberWeights P word w)) χ p (fiberWeights P word w)
      (reference Q A) i₀ tests (exp (-(δ*L))) m h u β ρ L).good x →
    Moment.Signs μ (Post.bit A o x) (1/L^7)
variable {C l D ξ δ : ℝ}
theorem eventually_prior_bound (hg : GGMT 2 C) (hC : 1 ≤ C) (hl : 0 < l) (hl' : l ≤ 1)
    (hD : 0 < D) (hδ : 0 < δ) (a : ℝ) :
    ∀ᶠ L : ℝ in atTop, PriorBound l D δ a L := by
  obtain ⟨j,hj⟩ := CBS.prior_cost hC hl hD hδ a
  filter_upwards [hj,eventually_gt_atTop (0:ℝ)] with L hc hL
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
  exact fiber_signs hg hC hp hs hl hl' (exp_pos _) hx (exp_pos (-(δ*L))).le j
    (hc.1.trans_eq ht.symm) (fun M => hc.2 _ _ M hR (exp_pos _) le_rfl)
    v hv D' hrel hgap
end
end Ent
end SourceEntScale
section SourceConditionApply
namespace Condition
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Condition hiding Allowed allowed_gp alpha caps_of_growth column data_factor eventually_allowed eventually_caps eventually_condition eventually_matrix from_prepared gp_comparison nClass_bound prior prior_small qeBound small_tiny sqrt_column theta theta_eq tiny
open Finset Real
open Bounty.Regular82.Selection
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open Bounty.Regular82.Pool
open scoped Classical
noncomputable section
variable {V F S I : Type} [Fintype V] [Fintype I] [Fintype F] [AddCommGroup F]
  {G : SimpleGraph V} {R : Set V} {P W T : Finset V} {Q : Bool → Finset V} {N : ℕ}
  {A : Bool → V → V → ZMod 2} {Apm : V → V → ZMod 2}
  {ordEdit : Bool → V → Prop} {sendEdit : V → Prop}
  {p : V → F} {b : Bool → V → ℝ} {χ : Bool → V → F → ℝ}
  {d l K rank A₀ σ ξ L D : ℝ} {bank : Bank.Design (width L) S}
  {a : Bank.Vertex S → V} {word : V → Bank.Word (width L)}
theorem allowed_gp (hL : Allowed A₀ σ ξ L) {n : ℕ} (hn : 0 < n)
    (hlog : L = log n) (hR : R.ncard = n)
    (pool : Conclusion G R σ D ξ ((10*Par.b+300:ℕ):ℝ) ((Par.b+3:ℕ):ℝ) (gpFraction L))
    (hN : N ≤ ⌈(log L)^((Par.b+3:ℕ):ℝ)⌉₊) :
    ∀ U ⊆ R, gpSize σ L ≤ (U.ncard : ℝ) →
      Ordinary G U N (gpFraction L * U.ncard) (qeBound A₀ L) := by
  intro U hU ht
  have hm := pool.ordinary U hU
  rw [hR, ← hlog, Real.rpow_def_of_pos (by positivity : (0:ℝ) < n), ← hlog] at hm
  have ho := ordinary_crop (hm ht) hN
  obtain ⟨C,hs,hsize,hdis,hop⟩ := ho
  exact ⟨C,hs,hsize,hdis,fun i j hij => (hop i j hij).mono hL.gp_norm⟩
theorem from_prepared (hL : Allowed A₀ σ ξ L)
    (prep : Trace.Prepared G R bank Q P W T A Apm a word ordEdit sendEdit p b χ
      d (sideSize σ L) rank l K (opCost ξ L) (wordCost ξ L) (prior L) (gamma L))
    (hN : N ≤ ⌈(log L)^((Par.b+3:ℕ):ℝ)⌉₊)
    (gp : ∀ U ⊆ R, gpSize σ L ≤ (U.ncard : ℝ) →
      Ordinary G U N (gpFraction L * U.ncard) (qeBound A₀ L))
    (ht : Fintype.card I = senders L) (good : (I → Bank.Word (width L)) → Prop)
    (hgood : (Law.uniform (I → Bank.Word (width L))).prob (fun w => ¬good w) ≤ 1/16) :
    ∃ w s μ, ∃ C : Bool × Fin N → Set V, good w ∧
      Selected G Q P A sendEdit word p χ w s μ d (prior L / Fintype.card F)
        (momentLimit L) (alpha L) ∧
      OrdinaryData G Q P A ordEdit word χ s μ C (classSize A₀ L) (theta L)
        (qeBound A₀ L) (wordCost ξ L) := by
  have ht' : 0 < Fintype.card I := ht.symm ▸ hL.positive
  obtain ⟨i⟩ := Fintype.card_pos_iff.mp ht'
  have hv := prep.variance
  rw [← trace_edge G] at hv
  have hc := hL.budget _ _ prep.sizeP hgood
  rw [← ht] at hc
  obtain ⟨w,s,μ,hw,hsel⟩ := select_data i good prep.posQ prep.posP prep.range
    prep.flat hL.flat prep.signs prep.normP prep.sparse hv (exp_pos _).le hL.moment
    (exp_pos _) hc
  obtain ⟨C,hC⟩ := ordinary_data (hL.classes N hN) prep.posQ prep.posP prep.subQ
    prep.disQ prep.sizeQ hsel prep.signs prep.sparse prep.flat hL.flat prep.normQ
    prep.normP hL.retained hL.class_bound (exp_pos _).le hL.word_bound gp
  exact ⟨w,s,μ,C,hw,hsel,hC⟩
end
end Condition
end SourceConditionApply
section SourceConditionFinal
namespace Condition
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Condition hiding Allowed allowed_gp alpha caps_of_growth column data_factor eventually_allowed eventually_caps eventually_condition eventually_matrix from_prepared gp_comparison nClass_bound prior prior_small qeBound small_tiny sqrt_column theta theta_eq tiny
open Finset Real Filter
open Bounty.Regular82.Selection
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open scoped Classical
noncomputable section
theorem eventually_condition {A₀ σ ξ : ℝ} (hA : 1 ≤ A₀) (hs : 0 < σ)
    (hs' : σ < 1/4) (hξ : 0 < ξ) :
    ∀ᶠ n : ℕ in atTop, let L := log (n : ℝ);
      ∀ {V F S I : Type} [Fintype V] [Fintype I] [Fintype F] [AddCommGroup F]
        {G : SimpleGraph V} {R : Set V} {P W T : Finset V} {Q : Bool → Finset V} {N : ℕ}
        {A : Bool → V → V → ZMod 2} {Apm : V → V → ZMod 2}
        {ordEdit : Bool → V → Prop} {sendEdit : V → Prop}
        {p : V → F} {b : Bool → V → ℝ} {χ : Bool → V → F → ℝ}
        {d l K rank D : ℝ} {bank : Bank.Design (width L) S}
        {a : Bank.Vertex S → V} {word : V → Bank.Word (width L)},
        R.ncard = n →
        Pool.Conclusion G R σ D ξ ((10*Par.b+300:ℕ):ℝ) ((Par.b+3:ℕ):ℝ) (exp (-(L / log L))) →
        Trace.Prepared G R bank Q P W T A Apm a word ordEdit sendEdit p b χ
          d ((n:ℝ)^(1-σ/64)) rank l K (exp (-ξ*L/4)) (exp (-ξ*L/8))
          (exp (-((log L)^(10*Par.b+299)))) (8 * ((log L)^4 / L)) →
        N ≤ ⌈(log L)^((Par.b+3:ℕ):ℝ)⌉₊ → Fintype.card I = senders L →
        ∀ good : (I → Bank.Word (width L)) → Prop,
          (Law.uniform (I → Bank.Word (width L))).prob (fun w => ¬good w) ≤ 1/16 →
          ∃ w s μ, ∃ C : Bool × Fin N → Set V, good w ∧
            Selected G Q P A sendEdit word p χ w s μ d
              (exp (-(log L)^(10*Par.b+299)) / Fintype.card F)
              (((1/5000:ℝ) * width L)^2 / 128) (exp (-(log L)^(10*Par.b+298))) ∧
            OrdinaryData G Q P A ordEdit word χ s μ C
              (exp ((1/(2*A₀)) * (A₀*L))) (exp (-(log L)^(10*Par.b+298) / 2))
              (exp (-((log (A₀*L))^(10*((Par.b:ℕ):ℝ)+20)))) (exp (-ξ*L/8)) := by
  have hl : Tendsto (fun n : ℕ => log (n:ℝ)) atTop atTop :=
    tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [hl.eventually (eventually_allowed hA hs hs' hξ),
    eventually_gt_atTop (0:ℕ)] with n hb hn
  intro L V F S I _ _ _ _ G R P W T Q N A Apm ordEdit sendEdit p b χ d l K rank
    D bank a word hr pool prep hN ht good hgood
  rw [Real.rpow_def_of_pos (by positivity : (0:ℝ) < n)] at prep
  exact from_prepared hb prep hN (allowed_gp hb hn rfl hr pool hN) ht good hgood
end
end Condition
end SourceConditionFinal
section SourceSupport82Ready
namespace Support82
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Support82 hiding Window eventually_window
open Finset Real
open Bounty.Regular82.Spectrum
open Bounty.Regular82.MarkedQC hiding suite_estimate suite_far
open Tres.MarkedQC
open scoped Classical
noncomputable section
variable {I I' J Z H Y X F : Type} [Fintype I] [Fintype J] [Fintype Z] [AddCommGroup Z]
  [Fintype H] [Fintype Y] [Fintype I']
  {A ξ δ L : ℝ} {g u r h : ℕ}
namespace Budget
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Support82 hiding Window eventually_window
open Bounty.Regular82.Support82.Budget
variable (b : Budget A ξ δ L g u r)
include b
end Budget
end
end Support82
end SourceSupport82Ready
section SourceConvexTrialFar
namespace MarkedQC
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.MarkedQC hiding suite_estimate suite_far
open Real
open Bounty.Regular82.Transform
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open scoped Classical
noncomputable section
variable {I J Λ X Y Z F : Type} [Fintype I] [Fintype J] [Fintype Λ] [Fintype Z]
  [AddCommGroup Z] [Fintype Y] [Fintype X]
  {A δ α B W L η ρ : ℝ} {g u v N r l : ℕ}
theorem suite_far (hw : ScaleCB.Ready A δ α B W η L g v N)
    (ν : I → Y → ℝ) (p : Y → F) (χ : Z → F → ℝ) (U : X → Y → ℝ)
    (i₀ : I) (tests : Λ → Query J I X Y) (x : J → X)
    (ht : Fintype.card I = senders L)
    (hρ : ∀ y : ℝ, |y - (senders L:ℝ)/2| ≤ 3 * tol A L →
      |2 * (y / (senders L:ℝ)) - 1| ≤ ρ)
    (hg : (suite (spectrum ν p χ) χ p ν U i₀ tests (exp (-(δ * L))) r l u η ρ L).good x)
    (k : Λ) (h : J → ℕ) (hwnd : ∀ j, |(h j:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L)
    (θ : J → ℝ) (hθ : ∀ j, |θ j| ≤ π/2) (hS : η*L ≤ ∑ j, θ j ^ 2)
    (i : (tests k).Rest) (z : Z) :
    ‖regular ((tests k).regLaw ν) p χ (fun j => U (x j)) i z
        (Arc.bf (ScaleCB.tilt L h) θ) (Arc.cf (ScaleCB.tilt L h) θ)‖ ≤
      exp (-(log L)^27) := by
  have hh (j : J) : h j ≤ Fintype.card I := by
    rw [ht]
    obtain ⟨_, hq, hc, _⟩ := hw.rows (h j) (hwnd j)
    have hm := mul_le_mul_of_nonneg_right (hq.trans (show (3:ℝ)/4 ≤ 1 by norm_num))
      (Nat.cast_nonneg (α := ℝ) (senders L))
    rw [hc, one_mul] at hm
    exact_mod_cast hm
  have ht' (j : J) : |2 * (h j / (Fintype.card I:ℝ)) - 1| ≤ ρ := by
    rw [ht]
    exact hρ _ (hwnd j)
  have hbound := (tests k).reg_far ν p χ U x h (suite_good.mp hg).2.2 hh ht' θ hθ hS i z
  rw [ht] at hbound
  exact hbound
end
end MarkedQC
end SourceConvexTrialFar
section SourceConvexApplied
namespace MarkedQC
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.MarkedQC hiding suite_estimate suite_far
open Real
open Bounty.Regular82.Transform
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open scoped Classical
noncomputable section
variable {I J Λ X Y Z F : Type} [Fintype I] [Fintype J] [Fintype Λ] [Fintype Z]
  [AddCommGroup Z] [Fintype Y] [Fintype X] [AddCommMonoid F]
  {A ξ δ α B W L η ρ : ℝ} {g m u N : ℕ}
theorem suite_estimate
    (hw : ScaleCB.Ready A δ α B W η L g (u+1) N)
    (hb : Support82.Budget A ξ δ L m u ⌊α * L⌋₊)
    (ν : I → Y → ℝ) (p : Y → F) (χ : Z → F → ℝ) (U : X → Y → ℝ)
    (i₀ : I) (tests : Λ → Query J I X Y) (x : J → X) (a : J → Z) (σ : J → ℝ)
    (h : J → ℕ) (s : F) (Q : ℝ) (hQ : 0 < Q)
    (hP : exp (-√L) ≤ Q * Fourier.mass (Spectrum.joint ν) (total p) s)
    (horth : ∀ y, ∑ z, χ z s * χ z y = if y = s then Q else 0)
    (hν : ∀ i y, 0 ≤ ν i y) (hn : ∀ i, ∑ y, ν i y = 1)
    (hχ : ∀ z y, |χ z y| = 1)
    (hz : ∀ z, χ z 0 = 1) (hadd : ∀ z x y, χ z (x+y) = χ z x * χ z y)
    (hz' : ∀ y, χ 0 y = 1) (hadd' : ∀ z w y, χ (z+w) y = χ z y * χ w y)
    (hbin : ∀ z : Z, z + z = 0)
    (he : ∀ j y, U (x j) y = σ j * χ (a j) (p y)) (hσ : ∀ j, |σ j| = 1)
    (hvs : ∀ j, χ (a j) s = 1)
    (hsp : ∀ i, ∑ z, |spectrum ν p χ i z| ^ g ≤ exp (δ*L/100))
    (hk : (Fintype.card J:ℝ) ≤ 2*A*L) (hzs : (Fintype.card Z:ℝ) ≤ exp (B*L))
    (ht : Fintype.card I = senders L)
    (hh : ∀ j, Even (h j)) (hwnd : ∀ j, |(h j:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L)
    (hρ : ∀ y : ℝ, |y - (senders L:ℝ)/2| ≤ 3 * tol A L →
      |2 * (y / (senders L:ℝ)) - 1| ≤ ρ)
    (hg : (suite (spectrum ν p χ) χ p ν U i₀ tests (exp (-(δ * L))) ⌊α * L⌋₊
      (CBS.cutoff A L) u η ρ L).good x)
    (μ : Selection.Law (I → Y)) (hμ : μ.wt = Fourier.prior (Spectrum.joint ν) (total p) s)
    (k : Λ) : Estimate μ x (fun j => U (x j)) h (1/L^N) (tests k) := by
  let d := tests k
  obtain ⟨D, hd, hD, hd', hgd⟩ :=
    suite_regular hb ν p χ U i₀ tests x a σ hn hχ hz' hadd' he hσ hk hg k
  obtain ⟨E, hm, hE, he', hge⟩ := suite_marked hb ν p χ U i₀ tests x hk hg k
  have hfar := suite_far hw ν p χ U i₀ tests x ht hρ hg k h hwnd
  have htot := ht.symm.trans d.split_size.symm
  rw [← mass_relabel d.split ν p s] at hP
  have hraw := hw.numerator hb (d.regLaw ν) (d.markLaw ν) p χ (fun j => U (x j)) (d.f x)
    a σ h s Q hQ hP horth (fun i => hν i.val) (fun i => hn i.val)
    (fun i => hν i.val) (fun i => hn i.val) hχ hz hadd hz' hadd' hbin he hσ hvs
    (d.hf x) (d.reg_moment ν p χ hsp) d.T d.hT D E hD hE hd hm hgd hge hd' he'
    hk hzs htot d.arity hh hwnd hfar
  rw [← ht] at hraw
  exact query_estimate μ x (fun j => U (x j)) h (1/L^N) d ν p s hμ hraw
end
end MarkedQC
end SourceConvexApplied

-- Part014

section SourcePrepScaleBase
namespace Trace
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Trace hiding bank_preparation eventually_prepare tuningA tuningB tuning_trim
open Real Filter
noncomputable section
namespace Slack
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Trace hiding bank_preparation eventually_prepare tuningA tuningB tuning_trim
open Bounty.Regular82.Trace.Slack hiding edits tuning
variable {L W ρ σ ξ c : ℝ} {u : ℕ} (H : Slack L W ρ σ ξ c u)
include H
theorem edits :
    100 * (((u:ℝ) + 1) * exp (-((log L)^(10*Par.b+300))/2)) ≤ exp (-((log L)^(10*Par.b+299))) := by
  have hL : 200 ≤ L := by linarith [H.Wlarge, H.small]
  have hpow : log L ≤ (log L)^(10*Par.b+299) := le_self_pow₀ (by linarith [H.large]) (by dec)
  have hfac : 100 * ((u:ℝ)+1) ≤ exp (log L + log L) := by
    rw [exp_add, exp_log H.Lpos]
    linarith [H.u_le, H.small, mul_le_mul_of_nonneg_right hL H.Lpos.le]
  rw [← mul_assoc]
  refine (mul_le_mul_of_nonneg_right hfac (exp_pos _).le).trans ?_
  rw [← exp_add, exp_le_exp, show (log L)^(10*Par.b+300) = (log L)^(10*Par.b+299) * log L from pow_succ _ _]
  have hp : 0 ≤ (log L)^(10*Par.b+299) := by linarith [H.large]
  linarith only [hpow, hp, mul_le_mul_of_nonneg_left H.large hp]
end Slack
end
end Trace
end SourcePrepScaleBase
section SourcePrepScale
namespace Trace
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Trace hiding bank_preparation eventually_prepare tuningA tuningB tuning_trim
open Real Filter
noncomputable section
namespace Slack
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Trace hiding bank_preparation eventually_prepare tuningA tuningB tuning_trim
open Bounty.Regular82.Trace.Slack hiding edits tuning
variable {L W ρ σ ξ c : ℝ} {u : ℕ} (H : Slack L W ρ σ ξ c u)
include H
theorem tuning {n : ℕ} (hn : 0 < (n:ℝ)) (hL : L = log n)
    (hρ : 0 < ρ) (hρ' : ρ ≤ 1) :
    TuningB n u ρ σ ((n:ℝ)^(1-σ/1024)) ((log L)^4/L)
      (exp (min (ξ/4) (σ/2048) * L)) (exp (-ξ*L/2)) (exp (-((log L)^(10*Par.b+300))/2))
      (exp (-ξ*L/4)) ((n:ℝ)^(1-σ/64)) (exp ((c+2)*L/(log L)^4))
      (exp (-ξ*L/4)) (exp (-ξ*L/8)) (exp (-((log L)^(10*Par.b+299)))) := by
  have hcost : 0 ≤ cost u := by unfold cost; positivity
  refine ⟨hρ.le, hρ', exp_pos _, fun _ hw => H.room hn hL hρ hw, ?_, ?_, ?_, ?_,
    H.density, ?_, ?_, edits H⟩
  · refine H.atom.trans ?_
    rw [neg_mul, exp_neg, inv_eq_one_div]
    exact one_div_le_one_div_of_le (by norm_num)
      (H.two.trans (exp_le_exp.mpr (by linarith [H.Wpos])))
  · refine (mul_le_mul H.atom H.price hcost (exp_pos _).le).trans (le_trans ?_ H.gamma)
    rw [← exp_add, exp_le_exp]
    linarith [H.Wpos]
  · refine (mul_le_mul (pow_le_pow_left₀ (by positivity) H.atom 2)
      (pow_le_pow_left₀ hcost H.price 3) (by positivity) (by positivity)).trans (le_trans ?_ H.gamma)
    rw [← exp_nat_mul, ← exp_nat_mul, ← exp_add, exp_le_exp]
    push_cast
    linarith [H.Wpos]
  · rw [rpow_def_of_pos hn, rpow_def_of_pos hn, ← hL]
    refine (mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_left H.price (exp_pos _).le) (exp_pos _).le).trans ?_
    rw [← exp_add, ← exp_add, exp_le_exp]
    linarith [mul_le_mul_of_nonneg_right (min_le_right (ξ/4) (σ/2048)) H.Lpos.le,
      H.σcost, H.Wpos]
  · refine (mul_le_mul_of_nonneg_left H.price (exp_pos _).le).trans ?_
    rw [← exp_add, exp_le_exp]
    linarith [H.ξcost, H.Wpos]
  · have h4 : (4:ℝ) ≤ exp W := by linarith [H.five]
    refine (mul_le_mul h4 (mul_le_mul_of_nonneg_right H.binary (exp_pos _).le)
      (by positivity) (exp_pos _).le).trans ?_
    rw [← exp_add, ← exp_add, exp_le_exp]
    linarith [H.ξcost, H.Wpos]
end Slack
theorem tuningB {ρ σ ξ c : ℝ} (hρ : 0 < ρ) (hρ' : ρ ≤ 1) (hσ : 0 < σ)
    (hσ' : σ ≤ 1/4) (hξ : 0 < ξ) (_hc : 0 < c) :
    ∀ᶠ n : ℕ in atTop, ∀ u : ℕ, (u:ℝ) ≤ c * log n / (log (log n))^4 →
      let L := log (n:ℝ)
      TuningB n u ρ σ ((n:ℝ)^(1-σ/1024)) ((log L)^4/L)
        (exp (min (ξ/4) (σ/2048) * L)) (exp (-ξ*L/2)) (exp (-((log L)^(10*Par.b+300))/2))
        (exp (-ξ*L/4)) ((n:ℝ)^(1-σ/64)) (exp ((c+2)*L/(log L)^4))
        (exp (-ξ*L/4)) (exp (-ξ*L/8)) (exp (-((log L)^(10*Par.b+299)))) := by
  have ht : Tendsto (fun n : ℕ => log (n:ℝ)) atTop atTop :=
    tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_gt_atTop 0,
    ht.eventually (eventually_slack (ρ := ρ) (c := c) hσ hξ hσ')] with n hn h
  intro u hu
  exact Slack.tuning (h u hu) (by exact_mod_cast hn) rfl hρ hρ'
end
end Trace
end SourcePrepScale
section SourceAffineTuning
namespace Trace
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Trace hiding bank_preparation eventually_prepare tuningA tuningB tuning_trim
open Real Filter
open scoped Classical
noncomputable section
variable {σ D ξ c L x : ℝ}
theorem tuning_trim (hx : 1 ≤ x) (h : 2*log 2 ≤ x) :
    2 * exp (-(x^(10*Par.b+300))) ≤ exp (-(x^(10*Par.b+300))/2) := by
  have he : x ≤ x^(10*Par.b+300) := by
    simpa only [pow_one] using pow_le_pow_right₀ hx (by dec : (1:ℕ) ≤ (10*Par.b+300))
  nth_rw 1 [← Real.exp_log (show (0:ℝ) < 2 by norm_num)]
  rw [← Real.exp_add, Real.exp_le_exp]
  linarith only [he,h]
theorem tuningA (hσ : 0 < σ) (hσ' : σ < 1/4) (hD : 0 < D) (hξ : 0 < ξ) :
    ∀ᶠ n : ℕ in atTop, TuningA ((n:ℝ)^(1-σ/1024)) (D * log n)
      (exp (-ξ * log n)) (exp (-(log (log n)^(10*Par.b+300))))
      (min (ξ/8) (σ/4096)/(2*(D+1)*log 2)) (log (log n)^4/log n)
      (exp (min (ξ/4) (σ/2048) * log n)) (exp (-ξ * log n / 2))
      (exp (-(log (log n)^(10*Par.b+300)) / 2)) := by
  let c := min (ξ/8) (σ/4096)
  have hc : 0 < c := by unfold c; positivity
  have he : min (ξ/4) (σ/2048) = 2*c := by
    unfold c
    rw [mul_min_of_nonneg _ _ (by norm_num : (0:ℝ) ≤ 2)]
    congr 1 <;> ring
  have hc' : 2*c ≤ ξ/4 := by rw [← he]; exact min_le_left _ _
  have hs : 3*c ≤ 1-σ/1024 := by
    have : c ≤ σ/4096 := min_le_right _ _
    linarith
  filter_upwards [eventually_gt_atTop (1:ℕ),
    Pool.loglog_lim.eventually (eventually_ge_atTop 1),
    Pool.loglog_lim.eventually (eventually_ge_atTop (1/c)),
    Pool.loglog_lim.eventually (eventually_ge_atTop (2*log 2)),
    Pool.log_lim.eventually (eventually_ge_atTop (2*log 2/ξ))]
    with n hn hx hx' hx'' hl
  have hn' : 1 < (n:ℝ) := by exact_mod_cast hn
  have hn'' := zero_lt_one.trans hn'
  have hL := Real.log_pos hn'
  have hx₀ : 0 < log (log n) := by linarith
  have hγ : 0 < log (log n)^4/log n := by positivity
  have hf := tuning_fraction hD hc hL hx hx'
  rw [he]
  refine ⟨by positivity, (exp_pos _).le, (exp_pos _).le, (tuning_cap hσ hσ' hD hξ).1.le,
    hγ, Real.one_le_exp_iff.mpr (by positivity), (exp_pos _).le, exp_pos _,
    tuning_trim hx hx'', hf.2, ?_, tuning_reference hc' hL ?_, ?_⟩
  · apply le_of_mul_le_mul_left _ (show 0 < 1 / (log (log n)^4/log n) by positivity)
    rw [← mul_assoc _ (log (log n)^4/log n), div_mul_cancel₀ _ hγ.ne', one_mul,
      Real.rpow_def_of_pos hn'']
    calc
      _ ≤ exp (c*log n) * exp (2*c*log n) := mul_le_mul_of_nonneg_right
        (hf.1.trans (by linarith [Real.add_one_le_exp (c * log n)])) (exp_pos _).le
      _ ≤ _ := by
        rw [← Real.exp_add, Real.exp_le_exp]
        linarith [mul_le_mul_of_nonneg_right hs hL.le]
  · rw [mul_comm ξ]
    exact (div_le_iff₀ hξ).mp hl
  rw [Real.exp_le_exp]
  linarith [mul_pos hξ hL]
end
end Trace
end SourceAffineTuning
section SourceTraceScale
namespace Trace
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Trace hiding bank_preparation eventually_prepare tuningA tuningB tuning_trim
noncomputable section
open Real Filter
open scoped Classical
theorem eventually_prepare {ρ σ D ξ C : ℝ} (hρ : 0 < ρ) (hρ' : ρ ≤ 1)
    (hσ : 0 < σ) (hσ' : σ < 1/4) (hD : 0 < D) (hξ : 0 < ξ) (hC : 0 < C) :
    ∀ᶠ n : ℕ in atTop, ∀ {V S : Type} [Fintype V] [Fintype S] (G : SimpleGraph V) (R : Set V),
      R.ncard = n → Rich.IsRich G R ρ σ →
      Pool.Four G R ((n:ℝ)^(1-σ/1024)) (D * log n)
        (exp (-ξ * log n)) (exp (-(log (log n)^(10*Par.b+300)))) →
      ∀ (bank : Bank.Design (Scale.width (log n)) S), Bank.AtScale C (log n) S bank →
      CanPrepare G R bank ((n:ℝ)^(1-σ/64)) (D * log n)
        (min (ξ/8) (σ/4096)/(2*(D+1)*log 2))
        (exp ((Bank.expandedBound C+2) * log n / (log (log n))^4))
        (exp (-ξ*log n/4)) (exp (-ξ*log n/8)) (exp (-((log (log n))^(10*Par.b+299))))
        (8 * ((log (log n))^4 / log n)) := by
  have ht : Tendsto (fun n : ℕ => log (log (n:ℝ))) atTop atTop :=
    tendsto_log_atTop.comp (tendsto_log_atTop.comp tendsto_natCast_atTop_atTop)
  filter_upwards [tuningA hσ hσ' hD hξ,
    tuningB hρ hρ' hσ hσ'.le hξ (Bank.expandedBound_pos hC),
    ht.eventually (eventually_gt_atTop (0:ℝ))] with n ha hb hl
  intro V S _ _ G R hR hr ho bank h
  let _ : Fintype Stamp := Bank.stampFintype
  let _ : DecidableEq S := Classical.typeDecidableEq _
  let T := Fin (Bank.trials (log n))
  have hu : (Fintype.card (Index (Scale.width (log n)) S T) : ℝ) ≤
      Bank.expandedBound C * log n / (log (log n))^4 :=
    (le_div_iff₀ (pow_pos hl 4)).mpr h.enlarged
  have hB := hb _ hu
  have hf : Frequent S T := h.halfReceipts
  have hB' : TuningB R.ncard (Fintype.card (Index (Scale.width (log n)) S T))
      ρ σ ((n:ℝ)^(1-σ/1024)) ((log (log n))^4/log n)
      (exp (min (ξ/4) (σ/2048) * log n)) (exp (-ξ*log n/2))
      (exp (-((log (log n))^(10*Par.b+300))/2)) (exp (-ξ*log n/4)) ((n:ℝ)^(1-σ/64))
      (exp ((Bank.expandedBound C+2)*log n/(log (log n))^4)) (exp (-ξ*log n/4))
      (exp (-ξ*log n/8)) (exp (-((log (log n))^(10*Par.b+299)))) := by rw [hR]; exact hB
  exact prepare bank hr ho ha hB' hf
end
end Trace
end SourceTraceScale
section SourceTraceStage
namespace Trace
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Trace hiding bank_preparation eventually_prepare tuningA tuningB tuning_trim
noncomputable section
open Real Filter
open scoped Classical
theorem bank_preparation {ρ σ D ξ : ℝ} (hρ : 0 < ρ) (hρ' : ρ < 1/4)
    (hσ : 0 < σ) (hσ' : σ < 1/4) (hD : 0 < D) (hξ : 0 < ξ) :
    ∃ C : ℝ, 0 < C ∧
    ∀ᶠ n : ℕ in atTop, ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V),
      R.ncard = n → Rich.IsRich G R ρ σ →
      ∀ {B density : ℝ}, Pool.Conclusion G R σ D ξ ((10*Par.b+300:ℕ):ℝ) B density →
      ∃ (S : Type) (_ : Fintype S) (bank : Bank.Design (Scale.width (log n)) S),
        Bank.AtScale C (log n) S bank ∧
        CanPrepare G R bank ((n:ℝ)^(1-σ/64)) (D * log n)
          (min (ξ/8) (σ/4096)/(2*(D+1)*log 2))
          (exp ((Bank.expandedBound C+2) * log n / (log (log n))^4))
          (exp (-ξ*log n/4)) (exp (-ξ*log n/8)) (exp (-((log (log n))^(10*Par.b+299))))
          (8 * ((log (log n))^4 / log n)) := by
  obtain ⟨C,hC,hc⟩ := Bank.scaled
  have ht : Tendsto (fun n : ℕ => log (n:ℝ)) atTop atTop :=
    tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  refine ⟨C,hC,?_⟩
  filter_upwards [ht.eventually hc, eventually_prepare hρ (by linarith) hσ hσ' hD hξ hC]
    with n hb hp
  intro V _ G R hn hr B density hc
  obtain ⟨S,hs,bank,hbank⟩ := hb
  refine ⟨S,hs,bank,hbank,hp G R hn hr ?_ bank hbank⟩
  have hf := hc.four
  have hpow (x : ℝ) : x ^ ((10*Par.b+300:ℕ):ℝ) = x ^ ((10*Par.b+300):ℕ) := by
    simpa only [Nat.cast_ofNat] using Real.rpow_natCast x (10*Par.b+300)
  rw [hn,hpow] at hf
  exact hf
end
end Trace
end SourceTraceStage
section SourcePostParameters
namespace Post
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Post hiding at_scale envelope eventually_numeric finish_trial numeric parameters prior_scale window
open Real Filter
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open Bounty.Regular82.Bank
open Bounty.Regular82.Parity
open Bounty.Regular82.Selection
open scoped Classical
noncomputable section
structure Parameters (A ξ l D a L : ℝ) where
  m : ℕ
  g : ℕ
  u : ℕ
  N : ℕ
  δ : ℝ
  α : ℝ
  W : ℝ
  η : ℝ
  ρ : ℝ
  env : Envelope A L ξ ρ
  cut : 3 ≤ CBS.cutoff A L
  rows : Ent.RowBound l D (ξ/8) a L m
  spec : Ent.RowBound l D δ a L g
  prior : Ent.PriorBound l D δ a L
  ready : ScaleCB.Ready A δ α (spaceRate D) W η L g (u+1) 7
  budget : Support82.Budget A (ξ/8) δ L m u ⌊α * L⌋₊
  sample : Tilt.SamplingScale A (1/(2*A)) (ξ/8) η ρ (spaceRate D) L N
omit [Par] in
theorem parameters {A ξ D σ H : ℝ} (hA : 1 ≤ A) (hξ : 0 < ξ) (hD : 0 < D)
    (hσ : 0 < σ) (hσ' : σ < 1/4) (hg : Ent.GGMT 2 H) (hH : 1 ≤ H) :
    ∃ b₀ : ℕ, ∀ [Par], b₀ ≤ Par.b → ∀ a : ℝ,
    ∀ᶠ L : ℝ in atTop, ∃ z : Parameters A ξ (capRate ξ σ D) D a L,
      z.δ = ξ/8/100/(z.m+1) ∧ exp z.W = peso A z.δ ∧
      z.η = z.δ^2 / (320000 * A * (peso A z.δ + z.g)^2) := by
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
  obtain ⟨m,_,_,hm⟩ := Ent.eventually_row_bound hg hH hl hl' hD hξ'
  obtain ⟨δ,α,u,hδ,e₀,_,hb,hr⟩ := ScaleCB.choose hA hξ' hB m 7
  obtain ⟨g,hg',_,hs⟩ := Ent.eventually_row_bound hg hH hl hl' hD hδ
  obtain ⟨W,η,hη,e₁,e₂,hw₀⟩ := hr g hg'
  obtain ⟨ρ,hρ,ht₀⟩ := Tilt.eventually_sampling hA
    (show 0 < 1/(2*A) by positivity) hξ' hη hB
  refine ⟨max (bexp (4800 * A^2 * (peso A δ + g) / δ)) (bexp (6*A/ρ)), ?_⟩
  intro _ hbb a
  have hw := hw₀ ((le_max_left _ _).trans hbb)
  have ht := ht₀
  filter_upwards [envelope hA hρ ξ ((le_max_right _ _).trans hbb), CBS.cutoff_large hA 0 3, hm a, hs a,
    Ent.eventually_prior_bound hg hH hl hl' hD hδ a, hw, hb, ht] with L he hc hr₁ hr₂ hp hw' hb' ht'
  obtain ⟨N,hN⟩ := ht'
  have hc' : 3 ≤ CBS.cutoff A L := by
    rw [pow_zero, mul_one] at hc
    exact_mod_cast hc
  exact ⟨⟨m,g,u,N,δ,α,W,η,ρ,he,hc',hr₁.2,hr₂.2,hp,hw',hb',hN⟩,e₀,e₁,e₂⟩
end
end Post
end SourcePostParameters
section SourcePostFinite
namespace Post
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Post hiding at_scale envelope eventually_numeric finish_trial numeric parameters prior_scale window
open Real
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open Bounty.Regular82.Bank
open Bounty.Regular82.Parity
open Bounty.Regular82.Selection
open scoped Classical
noncomputable section
variable {V S I F : Type} [Fintype V] [Fintype S] [Fintype I] [Fintype F] [AddCommGroup F]
    {A ξ l D a L c : ℝ} {G : SimpleGraph V} {bank : Design (width L) S} {R : Set V}
    {Q : Bool → Finset V} {P W T : Finset V} {f : Vertex S → V} {word : V → Word (width L)}
    {ordEdit : Bool → V → Prop} {sendEdit : V → Prop}
    {B : Bool → V → V → ZMod 2} {Apm : V → V → ZMod 2}
    {p : V → F} {b : Bool → V → ℝ} {k : Bool → V → F → ℝ}
    {center size ε δ η γ : ℝ} {w : I → Word (width L)} {s : F} {μ : Law (I → V)}
theorem Parameters.realize (z : Parameters A ξ l D a L)
    (hscale : AtScale c L S bank) (hi : Fintype.card I = senders L)
    (hp : Trace.Prepared G R bank Q P W T B Apm f word ordEdit sendEdit p b k
      center size (D*L) l (exp (a*L/(log L)^4)) ε δ η γ)
    (hrep : ∀ u x, x ∈ Q u → ∀ y, Pool.sign (B u) x y = b u x * k u x (p y))
    (hw : wordOK L w)
    (hsel : Condition.Selected G Q P B sendEdit word p k w s μ center
      (Condition.prior L / Fintype.card F) (Condition.momentLimit L) (Condition.alpha L))
    {C : Bool × Fin z.N → Set V}
    (hord : Condition.OrdinaryData G Q P B ordEdit word k s μ C
      (Condition.classSize A L) (Condition.theta L) (Condition.qeBound A L)
      (Condition.wordCost ξ L)) : HasSample G (A / 2 * L) := by
  have hi' : 0 < Fintype.card I := hi.symm ▸ hscale.positive
  obtain ⟨i₀⟩ := Fintype.card_pos_iff.mp hi'
  obtain ⟨_,hν,hU,hop⟩ := Spectrum.graph_inputs hord hsel.pre
    (by unfold Condition.classSize; positivity) hp.disQ
  have hz := bounded_order hp.order
  have tr := Tilt.select_for_moments z.budget z.sample
    (Ent.rowMoment p (Spectrum.fiberWeights P word w)) Ent.χ p
    (Spectrum.fiberWeights P word w) (Spectrum.reference Q B) i₀ B sendEdit
    hi hz (z.rows hp w) (sq_nonneg _) z.env.norm (Ent.χ_abs hp.binary)
    hν hU hop hord.size_le hord.op
  refine finish_trial z.env.pos z.env.num hscale hi hp hsel hord hw le_rfl le_rfl le_rfl tr ?_
  intro n x hsize hx hgood hwin
  let o := Tilt.ordinarySide (n := n)
  have hm (j : Pos n) : x j ∈ Q (o j) := hord.sub j.1 (hx j)
  have hsign := z.prior hp hsel hi hm z.budget.cutoff z.cut hgood
  have hb : 0 ≤ 1 / L^7 := by have := z.env.pos; positivity
  refine from_tests (e := fun j => Spectrum.reference Q B (x j)) ?_ (fun j => (hwin j).2.1)
    hb le_rfl hb le_rfl hsign ?_
  · intro j v
    rw [Spectrum.reference_pos hord hp.disQ hx j v]
    exact Moment.reference_one B o x j v
  · obtain ⟨v,σ,he,hσ,hvs,_⟩ := Support82.ordinary_chars hp hrep hord x hx
    have hwnd (j : Pos n) :
        |(req G x (Fintype.card I) j : ℝ) - (senders L : ℝ)/2| ≤ 3 * tol A L := by
      have h := (hwin j).2.2.2
      rw [hi] at h ⊢
      exact h.trans z.env.width
    have hm' : μ.wt = Fourier.prior (Spectrum.joint (Spectrum.fiberWeights P word w))
        (Transform.total p) s := by
      obtain ⟨_,_,heq⟩ := Spectrum.fiber_prior hsel.pre
      rw [heq]
      rfl
    exact MarkedQC.suite_estimate z.ready z.budget (Spectrum.fiberWeights P word w) p Ent.χ
      (Spectrum.reference Q B) i₀ (Moment.query G B o sendEdit) x v σ
      (req G x (Fintype.card I)) s (Fintype.card (AddChar F ℂ)) (by positivity)
      (z.env.mass.trans (prior_scale hsel.pre)) (Ent.binaryOrthogonal hp.binary s)
      hν.nonneg hν.total (Ent.χ_abs hp.binary) chi_zero (Ent.χ_add_right hp.binary)
      zero_chi (Ent.χ_add_left hp.binary) (Ent.dual_binary hp.binary) he hσ hvs
      (z.spec hp w) (z.env.count _ hsize) hz hi (fun j => (hwin j).1) hwnd
      z.env.tilt hgood μ hm'
end
end Post
end SourcePostFinite
section SourceConditionMatrix
namespace Condition
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Bounty.Regular82.Condition hiding Allowed allowed_gp alpha caps_of_growth column data_factor eventually_allowed eventually_caps eventually_condition eventually_matrix from_prepared gp_comparison nClass_bound prior prior_small qeBound small_tiny sqrt_column theta theta_eq tiny
open Finset Real Filter
open Bounty.Regular82.Selection
open Bounty.Regular82.Scale hiding budget budget_strict count_tolerance edit_scales exp_edit finish_budget half_tolerance ordinary_balance tol tol_le window
open Tres.Scale
open scoped Classical
noncomputable section
theorem eventually_matrix {A₀ σ ξ : ℝ} (hA : 1 ≤ A₀) (hs : 0 < σ)
    (hs' : σ < 1/4) (hξ : 0 < ξ) :
    ∀ᶠ n : ℕ in atTop, let L := log (n : ℝ);
      ∀ {V F S : Type} [Fintype V] [Fintype F] [AddCommGroup F]
        {G : SimpleGraph V} {R : Set V} {P W T : Finset V} {Q : Bool → Finset V} {N : ℕ}
        {A : Bool → V → V → ZMod 2} {Apm : V → V → ZMod 2}
        {ordEdit : Bool → V → Prop} {sendEdit : V → Prop}
        {p : V → F} {b : Bool → V → ℝ} {χ : Bool → V → F → ℝ}
        {d l K rank D : ℝ} {bank : Bank.Design (width L) S}
        {a : Bank.Vertex S → V} {word : V → Bank.Word (width L)},
        R.ncard = n →
        Pool.Conclusion G R σ D ξ ((10*Par.b+300:ℕ):ℝ) ((Par.b+3:ℕ):ℝ) (gpFraction L) →
        Trace.Prepared G R bank Q P W T A Apm a word ordEdit sendEdit p b χ
          d ((n:ℝ)^(1-σ/64)) rank l K (opCost ξ L) (wordCost ξ L) (prior L) (gamma L) →
        N ≤ ⌈(log L)^((Par.b+3:ℕ):ℝ)⌉₊ →
        ∃ w : Post.Words L, ∃ s μ, ∃ C : Bool × Fin N → Set V, Post.wordOK L w ∧
          Selected G Q P A sendEdit word p χ w s μ d
            (prior L / Fintype.card F) (momentLimit L) (alpha L) ∧
          OrdinaryData G Q P A ordEdit word χ s μ C
            (classSize A₀ L) (theta L) (qeBound A₀ L) (wordCost ξ L) := by
  have hl : Tendsto (fun n : ℕ => log (n:ℝ)) atTop atTop :=
    tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_condition hA hs hs' hξ,
    hl.eventually (Matrix82.scaled_words (by norm_num : (0:ℝ) < 1/16))] with n hn hw
  intro L V F S _ _ _ G R P W T Q N A Apm ordEdit sendEdit p b χ d l K rank
    D bank a word hr pool prep hN
  exact hn (I := Post.Y L) hr pool prep hN (Fintype.card_fin _)
    (Post.wordOK L) (fair_event hw)
end
end Condition
end SourceConditionMatrix

-- Part001

section SourceLimit
section
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Real Filter
open Bounty.Regular82.Bank
open Bounty.Regular82.Selection
open Bounty.Regular82.Assembly
open scoped Classical
noncomputable section
omit [Par] in
def SampleConstruction : Prop :=
  ∀ A ρ σ D ξ : ℝ, 1 ≤ A → 0 < ρ → ρ < 1/4 → 0 < σ → σ < 1/4 → 0 < D → 0 < ξ →
  ∃ b₀ : ℕ, ∀ [Par], b₀ ≤ Par.b → ∀ᶠ n : ℕ in atTop,
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V), R.ncard = n →
      Rich.IsRich G R ρ σ →
      Pool.Conclusion G R σ D ξ ((10*Par.b+300:ℕ):ℝ) ((Par.b+3:ℕ):ℝ) (exp (-(log n / log (log n)))) →
      HasSample G (A / 2 * log n)
/-- El orden que necesita `b = b(C)`: primero `D, ξ`, después `M, B`. -/
def PoolUniform : Prop :=
  ∀ C ρ σ : ℝ, 0 < C → 0 < ρ → ρ < 1/4 → 0 < σ → σ < 1/4 →
  ∃ D ξ : ℝ, 0 < D ∧ 0 < ξ ∧ ∃ N₀ : ℕ, ∀ n ≥ N₀, ∀ M B : ℝ, Pool.Win n M B →
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V), R.ncard = n →
    Rich.IsRich G R ρ σ →
    (∀ S ⊆ R, Regular G S → (S.ncard : ℝ) ≤ C * log R.ncard) →
    Pool.Conclusion G R σ D ξ M B (exp (-(log n / log (log n))))
omit [Par] in
theorem exclude (hp : PoolUniform) (hs : SampleConstruction) : Exclusion := by
  intro C hC
  obtain ⟨ρ,σ,hρ,hρ',hσ,hσ',hr⟩ := Rich.reservoir C hC
  obtain ⟨D,ξ,hD,hξ,N₁,hm₀⟩ := hp (2*C) ρ σ (by positivity) hρ hρ' hσ hσ'
  let A := 4 * (C+1)
  have hA : 1 ≤ A := by unfold A; linarith
  obtain ⟨b₀,hs₀⟩ := hs A ρ σ D ξ hA hρ hρ' hσ hσ' hD hξ
  -- acá se elige `b`, después de `C, ρ, σ, D, ξ`
  let _ : Par := ⟨max 80 b₀, le_max_left _ _⟩
  have hwin := Pool.win_eventually (M := ((10*Par.b+300:ℕ):ℝ)) (B := ((Par.b+3:ℕ):ℝ))
    (by exact_mod_cast (by omega : 1 ≤ 10*Par.b+300)) (by positivity)
  have hm := (eventually_ge_atTop N₁).mp (hwin.mono fun n hw hn => @hm₀ n hn _ _ hw)
  have hs₁ := hs₀ (le_max_right 80 b₀)
  obtain ⟨n₀,h₀⟩ := eventually_atTop.mp
    (hm.and hs₁)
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
omit [Par] in
theorem conditional_limit (hp : PoolUniform) (hs : SampleConstruction) :
    (Filter.Tendsto (fun n : ℕ => (Erdos82.F n : ℝ) / Real.log n) Filter.atTop Filter.atTop) :=
  from_exclusion (exclude hp hs)
end
end
end SourceLimit

-- Part017

section SourceReduction
section
open Bounty.Regular82 hiding SampleConstruction conditional_limit construct_sample exclude limit_of_trials
open Real Filter
open scoped Classical
noncomputable section
omit [Par] in
theorem construct_sample {H : ℝ} (hg : Ent.GGMT 2 H) (hH : 1 ≤ H) : SampleConstruction := by
  intro A ρ σ D ξ hA hρ hρ' hσ hσ' hD hξ
  obtain ⟨b₀,hpar⟩ := Post.parameters hA hξ hD hσ hσ' hg hH
  refine ⟨b₀, ?_⟩
  intro _ hb₀
  obtain ⟨C,_,hc⟩ := Trace.bank_preparation hρ hρ' hσ hσ' hD hξ
  have hu : Tendsto (fun n : ℕ => log (n:ℝ)) atTop atTop :=
    tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [hc, Condition.eventually_matrix hA hσ hσ' hξ, hu.eventually
    (hpar hb₀ (Bank.expandedBound C + 2))]
    with n hbank hmat hp
  intro V _ G R hr rich pool
  obtain ⟨z,_⟩ := hp
  obtain ⟨S,_,bank,hscale,hposs⟩ := hbank G R hr rich pool
  obtain ⟨F,_,_,Q,P,W,T,B,Apm,f,word,ordEdit,sendEdit,p,b,k,center,hprep⟩ := hposs
  obtain ⟨B',ht,hrep,_⟩ := Support82.pad_prepared hprep
  obtain ⟨w,s,μ,Q',hw,hsel,hord⟩ := hmat hr pool ht z.sample.crop
  exact z.realize hscale (Fintype.card_fin _) ht hrep hw hsel hord
end
end
end SourceReduction

end Tres
/-- El teorema final, con los tres recortes. -/
theorem target_tres : Filter.Tendsto (fun n : ℕ => (Erdos82.F n : ℝ) / Real.log n)
    Filter.atTop Filter.atTop := by
  open Bounty.Regular82 in
  obtain ⟨H, hH, hg⟩ := Marton.exists_ggmt (m := 2) le_rfl
  refine Tres.conditional_limit ?_ (Tres.construct_sample hg hH)
  intro C ρ σ hC hρ hρ' hσ hσ'
  obtain ⟨D, hD, h⟩ := Pool.pool_flat_uniform hg hH
    C ρ σ hC hρ hρ' hσ hσ'
  exact ⟨D, Pool.xi H σ D, hD, Pool.xi_pos _ _ _, h⟩
/-! ### Un cuello con umbral escrito: `tilt_window` (Part008:1032) -/
namespace Tres.Umbral
open Real Bounty.Regular82 Bounty.Regular82.Scale Bounty.Regular82.Gate15
noncomputable section
/-- `N₀` para el exponente 80 de la fuente, con `x = 6A/η`. -/
def N80 (x : ℝ) : ℕ := ⌈exp (exp (max 1 (x ^ ((56:ℝ)⁻¹))))⌉₊
/-- `N₀` para el exponente `b ≥ bexp x`: es absoluto. -/
def Nb : ℕ := ⌈exp (exp (exp 1))⌉₊

theorem tilt_window_80 {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) :
    ∀ n : ℕ, N80 (6*A/η) ≤ n → ∀ h : ℝ,
      |h - (senders (log n) : ℝ)/2| ≤ 3 * Bounty.Regular82.Scale.tol A (log n) →
      |2 * (h / (senders (log n) : ℝ)) - 1| ≤ η := by
  intro n hn h hh
  have hA' := zero_lt_one.trans_le hA
  have hx : 0 < 6*A/η := by positivity
  have h1 : exp (exp (max 1 ((6*A/η) ^ ((56:ℝ)⁻¹)))) ≤ n := (Nat.le_ceil _).trans (by exact_mod_cast hn)
  have hn0 : (0:ℝ) < n := (exp_pos _).trans_le h1
  have h2 := (le_log_iff_exp_le hn0).mpr h1
  have hL : 0 < log n := (exp_pos _).trans_le h2
  have h3 := (le_log_iff_exp_le hL).mpr h2
  have he : 0 < log (log n) := zero_lt_one.trans_le ((le_max_left _ _).trans h3)
  have hp : 6*A/η ≤ log (log n) ^ 56 := by
    calc
      _ = ((6*A/η) ^ ((56:ℝ)⁻¹)) ^ 56 := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul hx.le]; norm_num
      _ ≤ _ := pow_le_pow_left₀ (by positivity) ((le_max_right _ _).trans h3) _
  have ht : 0 < (senders (log n) : ℝ) := lt_of_lt_of_le (by unfold raw; positivity) (senders_low _)
  refine (Bounty.Regular82.CBS.tilt_angle ht hh).trans ((div_le_iff₀ ht).mpr ?_)
  calc
    _ ≤ (6*A) * raw (log n) 80 := by linarith only [Bounty.Regular82.Scale.tol_le hA hL he]
    _ ≤ (log (log n) ^ 56 * η) * raw (log n) 80 :=
      mul_le_mul_of_nonneg_right ((div_le_iff₀ hη).mp hp) (by unfold raw; positivity)
    _ = η * raw (log n) 24 := by unfold raw; field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (senders_low _) hη.le

/-- La instancia de `parameter_window`: `A = 4(C+1)` y el `η` del recorte 02. -/
theorem tilt_window_C {C δ : ℝ} (hC : 0 < C) (hδ : 0 < δ) (g : ℕ) :
    ∀ n : ℕ, N80 (4800 * (4*(C+1))^2 * (peso (4*(C+1)) δ + g) / δ) ≤ n → ∀ h : ℝ,
      |h - (senders (log n) : ℝ)/2| ≤ 3 * Bounty.Regular82.Scale.tol (4*(C+1)) (log n) →
      |2 * (h / (senders (log n) : ℝ)) - 1| ≤ δ / (800 * (4*(C+1)) * (peso (4*(C+1)) δ + g)) := by
  have hA : 1 ≤ 4*(C+1) := by linarith
  have hp : 0 < peso (4*(C+1)) δ := by unfold peso; positivity
  have h := tilt_window_80 (η := δ / (800 * (4*(C+1)) * (peso (4*(C+1)) δ + g))) hA (by positivity)
  convert h using 4
  field_simp
  ring

/-- Con el exponente elegido por el recorte 01 el umbral no depende de `A` ni de `η`. -/
theorem tilt_window_b [Par] {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) (hb : bexp (6*A/η) ≤ Par.b) :
    ∀ n : ℕ, Nb ≤ n → ∀ h : ℝ,
      |h - (senders (log n) : ℝ)/2| ≤ 3 * Tres.Scale.tol A (log n) →
      |2 * (h / (senders (log n) : ℝ)) - 1| ≤ η := by
  intro n hn
  have h1 : exp (exp (exp 1)) ≤ n := (Nat.le_ceil _).trans (by exact_mod_cast hn)
  have hn0 : (0:ℝ) < n := (exp_pos _).trans_le h1
  exact Tres.CBS.tilt_window_abs hA hη hb ((le_log_iff_exp_le hn0).mpr h1)
end
end Tres.Umbral
#print axioms Tres.Umbral.tilt_window_80
#print axioms Tres.Umbral.tilt_window_C
#print axioms Tres.Umbral.tilt_window_b
#print axioms Bounty.Regular82.Pool.pool_flat_uniform
#print axioms Bounty.Regular82.Gate15.choose_budget_log
#print axioms Tres.CBS.tilt_window_abs
#print axioms Tres.Tilt.power_b
#print axioms Tres.ScaleCB.choose
#print axioms Tres.Post.parameters
#print axioms Tres.construct_sample
#print axioms Tres.exclude
#print axioms target_tres
/-! Control: qué usa de verdad `target_tres`. -/
open Lean in
run_cmd do
  let env ← getEnv
  let mut seen : NameSet := {}
  let mut st := [`target_tres]
  while !st.isEmpty do
    let x := st.head!
    st := st.tail!
    if !seen.contains x then
      seen := seen.insert x
      if let some c := env.find? x then
        let ds := c.type.getUsedConstants ++ ((c.value? (allowOpaque := true)).elim #[] (·.getUsedConstants))
        for d in ds do
          if !seen.contains d then st := d :: st
  for x in [`Gate19.tilt_window_b, `Bounty.Regular82.Gate15.choose_sparse_log, `Bounty.Regular82.Pool.four_at_once,
      `Tres.Scale.tol, `Tres.Post.parameters, `Erdos82.F,
      `Bounty.Regular82.Scale.tol, `Bounty.Regular82.CBS.tilt_window, `Bounty.Regular82.Support82.choose_sparse,
      `Bounty.Regular82.Pool.get_smalls, `Bounty.Regular82.Pool.get_ordinary, `Bounty.Regular82.Tilt.eventually_power,  `Bounty.Regular82.Pool.PoolLemma, `Bounty.Regular82.Post.parameters,
      `Bounty.Regular82.exclude, `Bounty.Regular82.construct_sample, `Bounty.target] do
    logInfo m!"{x}: existe {env.contains x}, usado {seen.contains x}"
/-! Fidelidad: con `b = 80` las definiciones repetidas son las de la fuente. -/
section
local instance instParArbitrary : Tres.Par := ⟨80, le_rfl⟩
example (A L : ℝ) : Tres.Scale.tol A L = Bounty.Regular82.Scale.tol A L := rfl
example (A L : ℝ) : Tres.CBS.cutoff A L = Bounty.Regular82.CBS.cutoff A L := rfl
example (L : ℝ) : Tres.Condition.alpha L = Bounty.Regular82.Condition.alpha L := rfl
example (L : ℝ) : Tres.Condition.theta L = Bounty.Regular82.Condition.theta L := rfl
example (L : ℝ) : Tres.Condition.column L = Bounty.Regular82.Condition.column L := rfl
example (L : ℝ) : Tres.Condition.tiny L = Bounty.Regular82.Condition.tiny L := rfl
example (L : ℝ) : Tres.Condition.prior L = Bounty.Regular82.Condition.prior L := rfl
example (A L : ℝ) : Tres.Condition.qeBound A L = Bounty.Regular82.Condition.qeBound A L := by
  unfold Tres.Condition.qeBound Bounty.Regular82.Condition.qeBound Tres.Par.b; norm_num [instParArbitrary]
end
/-! Barrido: axiomas de todas las constantes de este archivo. -/
open Lean in
run_cmd do
  let env ← getEnv
  let mut k : Nat := 0
  let mut ax : NameSet := {}
  for (n, _) in env.constants.map₂.toList do
    k := k + 1
    for a in ← collectAxioms n do ax := ax.insert a
  logInfo m!"constantes nuevas: {k}; axiomas: {ax.toList}"
