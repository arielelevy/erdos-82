import Conjectures.Erdos.P82.Part036
-- Generado por generar_cadena.py; no editar a mano.
set_option linter.constructorNameAsVariable false
set_option maxRecDepth 8000
set_option maxHeartbeats 4000000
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

theorem parameter_window_log {A δ α : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) (hα : 0 < α)
    {g : ℕ} (hg : 1 ≤ g) (v : ℕ)
    (hw₀ : exp (2*δ/α) = peso A δ) :
    ∃ T σ : ℝ, 0 < σ ∧ exp T = peso A δ ∧ σ = δ^2 / (320000 * A * (peso A δ + g)^2) ∧ ∀ᶠ L : ℝ in atTop, ∀ {J : Type*} [Fintype J]
      {ξ : ℝ} {m u d b : ℕ} (h : J → ℕ),
      Support82.Budget A ξ δ L m u ⌊α*L⌋₊ →
      (Fintype.card J:ℝ) ≤ 2*A*L → (d:ℝ) ≤ L^v → b ≤ 3 →
      (∀ j, |(h j:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L) →
      innerRadius L ≤ σ*L ∧
      Parameters (fun j => h j / (senders L:ℝ)) ⌊α*L⌋₊ (cutoff A L / 2) g b d
        (exp T) (exp (-(δ*L))) (exp (δ*L/50)) (exp (-(δ*L)/2))
        (exp (δ*L/100)) (exp (δ*L/50)) (exp (-(innerRadius L))) (innerRadius L) (σ*L) := by
  obtain ⟨T,σ,η,hT,hσ,hη,e₁,e₂,_,hwidth⟩ := choose_width_log (zero_lt_one.trans_le hA) hδ hα g hw₀
  refine ⟨T,σ,hσ,e₁,e₂,?_⟩
  filter_upwards [gap_window hA hδ hσ v, tilt_window hA hη] with L hgap htilt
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
section
open Real Filter Scale CBS ScaleCB
open scoped Classical
theorem uniform_log {A δ α B : ℝ} {g : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ)
    (hα : 0 < α) (hB : 0 ≤ B) (hg : 0 < g) (v N : ℕ)
    (hw₀ : exp (2*δ/α) = peso A δ) :
    ∃ W η₀ : ℝ, 0 < η₀ ∧ exp W = peso A δ ∧ η₀ = δ^2 / (320000 * A * (peso A δ + g)^2) ∧ ∀ᶠ L : ℝ in atTop, Ready A δ α B W η₀ L g v N := by
  obtain ⟨W, η₀, houter, e₁, e₂, hp⟩ := parameter_window_log hA hδ hα hg v hw₀
  refine ⟨W, η₀, houter, e₁, e₂, ?_⟩
  filter_upwards [sender_range g, demand_range hA, counts hA, hp,
    total_uniform hA hδ hB g v N] with L ht hd hc hpar herr
  refine ⟨hg, ht.1, ht.2, hd, hc, ?_, herr _ le_rfl⟩
  intro J inst ξ m u d b h hb hk hD hh hw
  exact hpar h hb hk hD hh hw

theorem choose_log {A ξ B : ℝ} (hA : 1 ≤ A) (hξ : 0 < ξ) (hB : 0 ≤ B) (m N : ℕ) :
    ∃ (δ α : ℝ) (u : ℕ), 0 < δ ∧ δ = ξ/100/(m+1) ∧ 0 < α ∧
      (∀ᶠ L : ℝ in atTop, Support82.Budget A ξ δ L m u ⌊α*L⌋₊) ∧
      ∀ g : ℕ, 0 < g → ∃ W η₀ : ℝ, 0 < η₀ ∧ exp W = peso A δ ∧ η₀ = δ^2 / (320000 * A * (peso A δ + g)^2) ∧
        ∀ᶠ L : ℝ in atTop, Ready A δ α B W η₀ L g (u+1) N := by
  obtain ⟨δ, e₀, hδ, hd, hm⟩ := choose_delta_exp m hξ
  obtain ⟨α, u, hα, he, hb⟩ := choose_budget_log (zero_lt_one.trans_le hA) hξ hδ hd hm
  exact ⟨δ, α, u, hδ, e₀, hα, hb, fun _ hg => uniform_log hA hδ hα hB hg (u+1) N he⟩
end
section
open Real Filter Scale Bank Parity Selection Post
open scoped Classical
theorem parameters_log {A ξ D σ H : ℝ} (hA : 1 ≤ A) (hξ : 0 < ξ) (hD : 0 < D)
    (hσ : 0 < σ) (hσ' : σ < 1/4) (hg : Ent.GGMT 2 H) (hH : 1 ≤ H) (a : ℝ) :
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
  obtain ⟨δ,α,u,hδ,e₀,_,hb,hr⟩ := choose_log hA hξ' hB m 7
  obtain ⟨g,hg',_,hs⟩ := Ent.eventually_row_bound hg hH hl hl' hD hδ
  obtain ⟨W,η,hη,e₁,e₂,hw⟩ := hr g hg'
  obtain ⟨ρ,hρ,ht⟩ := Tilt.eventually_sampling hA
    (show 0 < 1/(2*A) by positivity) hξ' hη hB
  filter_upwards [envelope hA hρ ξ, CBS.cutoff_large hA 0 3, hm a, hs a,
    Ent.eventually_prior_bound hg hH hl hl' hD hδ a, hw, hb, ht] with L he hc hr₁ hr₂ hp hw' hb' ht'
  obtain ⟨N,hN⟩ := ht'
  have hc' : 3 ≤ CBS.cutoff A L := by
    rw [pow_zero, mul_one] at hc
    exact_mod_cast hc
  exact ⟨⟨m,g,u,N,δ,α,W,η,ρ,he,hc',hr₁.2,hr₂.2,hp,hw',hb',hN⟩,e₀,e₁,e₂⟩
end
section
open Real Filter
open scoped Classical
theorem construct_sample_log {H : ℝ} (hg : Ent.GGMT 2 H) (hH : 1 ≤ H) : SampleConstruction := by
  intro A ρ σ D ξ hA hρ hρ' hσ hσ' hD hξ
  obtain ⟨C,_,hc⟩ := Trace.bank_preparation hρ hρ' hσ hσ' hD hξ
  have hu : Tendsto (fun n : ℕ => log (n:ℝ)) atTop atTop :=
    tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [hc, Condition.eventually_matrix hA hσ hσ' hξ, hu.eventually
    (parameters_log hA hξ hD hσ hσ' hg hH (Bank.expandedBound C + 2))]
    with n hbank hmat hp
  intro V _ G R hr rich pool
  obtain ⟨z,_⟩ := hp
  obtain ⟨S,_,bank,hscale,hposs⟩ := hbank G R hr rich pool
  obtain ⟨F,_,_,Q,P,W,T,B,Apm,f,word,ordEdit,sendEdit,p,b,k,center,hprep⟩ := hposs
  obtain ⟨B',ht,hrep,_⟩ := Support82.pad_prepared hprep
  obtain ⟨w,s,μ,Q',hw,hsel,hord⟩ := hmat hr pool ht z.sample.crop
  exact z.realize hscale (Fintype.card_fin _) ht hrep hw hsel hord
end
section
open Real Scale CBS
open scoped Classical
/-- Umbral a la vista: la condición que `tilt_window` pide con el `η` de `choose_width_log`. -/
theorem tilt_umbral {A δ L : ℝ} {g : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ) (hL : 0 < L) (hl : 0 < log L)
    (hu : 4800 * A^2 * (peso A δ + g) / δ ≤ (log L)^56) :
    ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ δ / (800 * A * (peso A δ + g)) := by
  intro h hh
  have hA' := zero_lt_one.trans_le hA
  have hp : 0 < peso A δ := by unfold peso; positivity
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by unfold raw; positivity) (senders_low L)
  refine (tilt_angle ht hh).trans ((div_le_iff₀ ht).mpr ?_)
  have hη : 0 < δ / (800 * A * (peso A δ + g)) := by positivity
  have hk : 6*A ≤ log L ^ 56 * (δ / (800 * A * (peso A δ + g))) := by
    refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_right hu hη.le)
    field_simp; ring
  calc
    _ ≤ (6*A) * raw L 80 := by linarith only [tol_le hA hL hl]
    _ ≤ (log L ^ 56 * (δ / (800 * A * (peso A δ + g)))) * raw L 80 :=
      mul_le_mul_of_nonneg_right hk (by unfold raw; positivity)
    _ = (δ / (800 * A * (peso A δ + g))) * raw L 24 := by unfold raw; field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (senders_low L) hη.le
end
end
end Bounty.Regular82.Gate15
/-- El teorema final, con `parameters_log` en lugar de `Post.parameters`. -/
theorem target_log : Filter.Tendsto (fun n : ℕ => (Erdos82.F n : ℝ) / Real.log n) Filter.atTop Filter.atTop := by
  open Bounty.Regular82 in
  obtain ⟨H, hH, hg⟩ := Marton.exists_ggmt (m := 2) le_rfl
  exact conditional_limit (Pool.pool_of_ggmt hg hH (Update.split_of_trials Update.direct_trials))
    (Gate15.construct_sample_log hg hH)
#print axioms Bounty.Regular82.Gate15.parameters_log
#print axioms Bounty.Regular82.Gate15.tilt_umbral
#print axioms target_log
