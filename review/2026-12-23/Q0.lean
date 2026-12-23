import Conjectures.Erdos.P82
/-! Q0: todo grafo (en particular, todo regular) de n+1 vértices tiene, para cada v, un inducido regular
que evita v de orden mayor que C log n. Corolario de la prueba recompilada. -/
theorem Q0 : ∀ C : ℝ, 0 < C → ∃ N : ℕ, ∀ n ≥ N, ∀ (R : SimpleGraph (Fin (n+1))) (v : Fin (n+1)),
    ∃ (S : Finset (Fin (n+1))) (d : ℕ), v ∉ S ∧ C * Real.log n ≤ (S.card : ℝ) ∧
      ∀ i ∈ S, {j | j ∈ S ∧ R.Adj i j}.ncard = d := by
  classical
  intro C hC
  obtain ⟨N, h⟩ := Conjectures.Erdos.P82 C hC
  refine ⟨N, fun n hn R v => ?_⟩
  obtain ⟨S, d, h1, h2⟩ := h n hn (R.comap (Fin.succAbove v))
  refine ⟨S.map (Fin.succAboveEmb v), d, ?_, by simpa using h1, ?_⟩
  · simp [Fin.succAbove_ne]
  · intro i hi
    obtain ⟨a, ha, rfl⟩ := Finset.mem_map.mp hi
    rw [← h2 a ha]
    have e : {j | j ∈ S.map (Fin.succAboveEmb v) ∧ R.Adj (Fin.succAboveEmb v a) j} =
        ((S.filter fun j => (R.comap (Fin.succAbove v)).Adj a j).map (Fin.succAboveEmb v) : Finset _) := by
      ext j
      simp only [Set.mem_ofPred_eq, Finset.coe_map, Set.mem_image, Finset.mem_coe, Finset.mem_filter,
        Finset.mem_map, SimpleGraph.comap_adj]
      constructor
      · rintro ⟨⟨b, hb, rfl⟩, hj⟩; exact ⟨b, ⟨hb, hj⟩, rfl⟩
      · rintro ⟨b, ⟨hb, hj⟩, rfl⟩; exact ⟨⟨b, hb, rfl⟩, hj⟩
    rw [e, Set.ncard_coe_finset, Finset.card_map]
    congr!
#print axioms Q0
