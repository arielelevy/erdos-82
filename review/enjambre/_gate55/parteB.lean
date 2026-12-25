
/-- El `D` de `Flat03`, en forma cerrada. -/
def Dflat (C ρ σ : ℝ) : ℝ := Residue.Kfin (4*(C+1)) ρ (σ/4) 2 * (1 + log (1 / (σ/2048)))

theorem Dflat_pos (hC : 0 < C) (hρ : 0 < ρ) (hσ : 0 < σ) (hσ' : σ < 1/4) : 0 < Dflat C ρ σ := by
  have hD := Residue.Kfin_pos (d₀ := 2) (show 0 < 4*(C+1) by positivity) hρ (show 0 < σ/4 by positivity)
  have h := Real.log_nonneg (show 1 ≤ 1 / (σ/2048) by rw [le_div_iff₀ (by positivity)]; linarith)
  unfold Dflat; positivity

--CS--
--FO--
end
end Bounty.Regular82.Pool
#print axioms Bounty.Regular82.Pool.four_at_onceE
#print axioms Bounty.Regular82.Rich.scalesE
#print axioms Bounty.Regular82.Rich.rhoC_inv_le
