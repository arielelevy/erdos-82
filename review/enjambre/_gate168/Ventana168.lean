import Conjectures.Erdos.P82.Part036
/-! Gate 168: la obstrucción a mover `senders` y el 27 sobrevive sin `rowbound`: basta `1 + tol ≤ s/2` (`Sample.window`). -/
namespace Ventana168
open Real Bounty.Regular82 Bounty.Regular82.Scale
set_option maxRecDepth 20000

theorem obst_window {A L s δ X : ℝ} (hA : 1 ≤ A) (hL : 1 < L) (hX : 0 ≤ X)
    (hw : 1 + tol A L ≤ s/2) (hpat : s * (X * log L) ≤ δ/200 * L) :
    400 * A * X * log L ≤ δ * log (A*L) ^ 80 := by
  have hA0 : 0 < A := by linarith
  have hL0 : 0 < L := by linarith
  have he : 0 < log L := Real.log_pos hL
  have hg : 0 < log (A*L) := Real.log_pos (by nlinarith)
  have h1 : 2 * tol A L * (X * log L) ≤ δ/200 * L :=
    (mul_le_mul_of_nonneg_right (by linarith only [hw]) (by positivity)).trans hpat
  have h3 : tol A L * log (A*L)^80 = A*L := by unfold tol; field_simp
  have h4 := mul_le_mul_of_nonneg_right h1 (show 0 ≤ log (A*L)^80 by positivity)
  have h5 : (400 * A * X * log L) * (L/200) ≤ (δ * log (A*L)^80) * (L/200) := by
    calc _ = 2 * (A*L) * (X * log L) := by ring
      _ = 2 * (tol A L * log (A*L)^80) * (X * log L) := by rw [h3]
      _ = 2 * tol A L * (X * log L) * log (A*L)^80 := by ring
      _ ≤ _ := h4
      _ = _ := by ring
  exact le_of_mul_le_mul_right h5 (by positivity)

/-- `cutoff` acota el corte `w` por debajo de lo lineal. -/
theorem cutoff_ceiling {A L w : ℝ} (h0 : 0 ≤ A*L / (10*log (A*L)^325))
    (h : 20*(64*w+1) ≤ ((CBS.cutoff A L / 2 : ℕ):ℝ)) :
    2560*w ≤ A*L / (10*log (A*L)^325) := by
  have h1 : ((CBS.cutoff A L / 2 : ℕ):ℝ) ≤ (CBS.cutoff A L : ℝ)/2 := Nat.cast_div_le
  have h2 : (CBS.cutoff A L : ℝ) ≤ A*L / (10*log (A*L)^325) := Nat.floor_le h0
  linarith
end Ventana168
#print axioms Ventana168.obst_window
#print axioms Ventana168.cutoff_ceiling
