import Conjectures.Erdos.P82
/-! Gate del enunciado: definiciones transcriptas de formal-conjectures (main), en otro espacio de nombres. -/
open SimpleGraph Filter
namespace FC82
variable {V : Type*} [Fintype V]
def IsRegularInduced {G : SimpleGraph V} (S : Subgraph G) : Prop :=
  open scoped Classical in
  S.IsInduced ∧ ∃ k, (S.coe).IsRegularOfDegree k
noncomputable def F (n : ℕ) : ℕ :=
  sSup {k | ∀ (G : SimpleGraph (Fin n)), ∃ S : Subgraph G,
    IsRegularInduced S ∧ k ≤ S.verts.ncard}
theorem erdos_82 : Tendsto (fun n => F n / Real.log n) atTop atTop := Bounty.target
end FC82
/-- Forma elemental, sin las definiciones de la prueba. -/
theorem elemental : ∀ C : ℝ, 0 < C → ∃ N : ℕ, ∀ n ≥ N, ∀ G : SimpleGraph (Fin n),
    ∃ (S : Finset (Fin n)) (d : ℕ), C * Real.log n ≤ (S.card : ℝ) ∧
      ∀ i ∈ S, {j | j ∈ S ∧ G.Adj i j}.ncard = d := by
  classical
  intro C hC
  obtain ⟨N, h⟩ := Conjectures.Erdos.P82 C hC
  refine ⟨N, fun n hn G => ?_⟩
  obtain ⟨S, d, h1, h2⟩ := h n hn G
  refine ⟨S, d, h1, fun i hi => ?_⟩
  rw [← h2 i hi, ← Set.ncard_coe_finset]
  congr 1; ext j; simp
#check @FC82.erdos_82
#print axioms FC82.erdos_82
#print axioms Bounty.target
#print axioms Conjectures.Erdos.P82
#print axioms elemental
