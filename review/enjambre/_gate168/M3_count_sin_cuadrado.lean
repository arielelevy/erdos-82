import Conjectures.Erdos.P82.Part036
/-! Frente 39 (24/12/2026). Obstrucciones puntuales a mover `senders`.
`s` es el valor de los emisores en `L`, arbitrario: nada depende de la definición `Scale.senders`.
`C'` y `ε` son los de `CBS.sender_log_small` (en `pattern_uniform`: `C' = u+1`, `ε = δ/200`). -/
namespace Gate39
set_option maxRecDepth 20000
set_option maxHeartbeats 4000000
open Real Bounty.Regular82 Bounty.Regular82.Scale

/-- (O1) `many_regular C` (con `n = s`) y `sender_log_small` en el mismo `L` fuerzan
`C·C' ≤ ε·(log L)^25`, sea cual sea `s`. -/
theorem obst_many_regular {L s C C' ε : ℝ} (hL : 0 < L) (he : 0 < log L) (hC' : 0 ≤ C')
    (hmany : C * L * log L ≤ s * log L ^ 27)
    (hpat : s * (C' * log L) ≤ ε * L) :
    C * C' ≤ ε * log L ^ 25 := by
  have h1 : C * L * log L * C' ≤ s * log L ^ 27 * C' := mul_le_mul_of_nonneg_right hmany hC'
  have h2 : s * (C' * log L) * log L ^ 26 ≤ ε * L * log L ^ 26 :=
    mul_le_mul_of_nonneg_right hpat (by positivity)
  have h3 : (C * C') * (L * log L) ≤ (ε * log L ^ 25) * (L * log L) := by
    calc (C * C') * (L * log L) = C * L * log L * C' := by ring
      _ ≤ s * log L ^ 27 * C' := h1
      _ = s * (C' * log L) * log L ^ 26 := by ring
      _ ≤ ε * L * log L ^ 26 := h2
      _ = (ε * log L ^ 25) * (L * log L) := by ring
  exact le_of_mul_le_mul_right h3 (by positivity)

/-- (O1') Igual con el corte `w` libre en lugar de `(log L)^27`: `C·C'·log²L ≤ ε·w`. -/
theorem obst_cutoff {L s C C' ε w : ℝ} (hL : 0 < L) (hC' : 0 ≤ C') (he : 0 ≤ log L)
    (hmany : C * L * log L ≤ s * w)
    (hpat : s * (C' * log L) ≤ ε * L) :
    C * C' * log L ^ 2 ≤ ε * w ∨ w < 0 := by
  by_cases hw : w < 0
  · exact Or.inr hw
  left
  push_neg at hw
  have h1 : C * L * log L * (C' * log L) ≤ s * w * (C' * log L) :=
    mul_le_mul_of_nonneg_right hmany (by positivity)
  have h2 : s * (C' * log L) * w ≤ ε * L * w := mul_le_mul_of_nonneg_right hpat hw
  have h3 : (C * C' * log L ^ 2) * L ≤ (ε * w) * L := by
    calc (C * C' * log L ^ 2) * L = C * L * log L * (C' * log L) := by ring
      _ ≤ s * w * (C' * log L) := h1
      _ = s * (C' * log L) * w := by ring
      _ ≤ ε * L * w := h2
      _ = (ε * w) * L := by ring
  exact le_of_mul_le_mul_right h3 hL

/-- (O2) La conclusión de `CBS.tilt_window` en `L` (con `s` por `senders L`) fuerza `6·tol A L ≤ η·s`. -/
theorem tilt_needs {A L s η : ℝ} (hs : 0 < s) (ht : 0 ≤ tol A L)
    (htilt : ∀ h : ℝ, |h - s / 2| ≤ 3 * tol A L → |2 * (h / s) - 1| ≤ η) :
    6 * tol A L ≤ η * s := by
  have h := htilt (s / 2 + 3 * tol A L) (by
    rw [add_sub_cancel_left, abs_of_nonneg (by positivity)])
  have e : 2 * ((s / 2 + 3 * tol A L) / s) - 1 = 6 * tol A L / s := by field_simp; ring
  rw [e, abs_of_nonneg (by positivity), div_le_iff₀ hs] at h
  exact h

/-- (O2') `tilt_window` y `sender_log_small` en el mismo `L`: `6·tol A L·C'·log L ≤ η·ε·L`, sea cual sea `s`.
Con `tol A L = A·L/(log (A·L))^80` es `6·A·C'·log L ≤ η·ε·(log (A·L))^80`. -/
theorem obst_tilt {A L s η C' ε : ℝ} (hs : 0 < s) (ht : 0 ≤ tol A L) (hη : 0 ≤ η)
    (hC' : 0 ≤ C') (he : 0 ≤ log L)
    (htilt : ∀ h : ℝ, |h - s / 2| ≤ 3 * tol A L → |2 * (h / s) - 1| ≤ η)
    (hpat : s * (C' * log L) ≤ ε * L) :
    6 * tol A L * (C' * log L) ≤ η * (ε * L) := by
  have h1 := tilt_needs hs ht htilt
  calc 6 * tol A L * (C' * log L) ≤ η * s * (C' * log L) :=
        mul_le_mul_of_nonneg_right h1 (by positivity)
    _ = η * (s * (C' * log L)) := by ring
    _ ≤ η * (ε * L) := mul_le_mul_of_nonneg_left hpat hη

/-- (O3) `count_tolerance` (`k·(1+tol) ≤ s²`) y `sender_log_small` en el mismo `L`:
`k·tol A L·(C'·log L)² ≤ (ε·L)²`. -/
theorem obst_count {A L s k C' ε : ℝ} (hs : 0 ≤ s) (hk : 0 ≤ k) (hC' : 0 ≤ C') (he : 0 ≤ log L)
    (hcount : k * (1 + tol A L) ≤ s ^ 2)
    (hpat : s * (C' * log L) ≤ ε * L) :
    k * tol A L * (C' * log L) ^ 3 ≤ (ε * L) ^ 2 := by
  have h0 : 0 ≤ s * (C' * log L) := by positivity
  have h1 : k * tol A L ≤ s ^ 2 := by nlinarith only [hcount, hk]
  calc k * tol A L * (C' * log L) ^ 2 ≤ s ^ 2 * (C' * log L) ^ 2 :=
        mul_le_mul_of_nonneg_right h1 (by positivity)
    _ = (s * (C' * log L)) ^ 2 := by ring
    _ ≤ (ε * L) ^ 2 := pow_le_pow_left₀ h0 hpat 2

/-- (O4) `moment_ratio` (`k·s·(log L)^8 ≤ 4A·width²`) con `k ≥ (A/2)·L` y `width ≤ W`:
`s·L·(log L)^8 ≤ 8·W²`. Con `W ≈ L/(log L)^8` es `s ≲ 8L/(log L)^24`: el 24 es el techo. -/
theorem moment_ceiling {A L s k W wd : ℝ} (hA : 0 < A) (hs : 0 ≤ s) (he : 0 ≤ log L)
    (hk : A / 2 * L ≤ k) (hwd : 0 ≤ wd) (hW : wd ≤ W)
    (hm : k * s * log L ^ 8 ≤ 4 * A * wd ^ 2) :
    s * L * log L ^ 8 ≤ 8 * W ^ 2 := by
  have h1 : A / 2 * L * (s * log L ^ 8) ≤ k * (s * log L ^ 8) :=
    mul_le_mul_of_nonneg_right hk (by positivity)
  have h2 : wd ^ 2 ≤ W ^ 2 := pow_le_pow_left₀ hwd hW 2
  have h3 : A * (s * L * log L ^ 8) ≤ A * (8 * W ^ 2) := by nlinarith only [h1, h2, hm, hA]
  exact le_of_mul_le_mul_left h3 hA

end Gate39
#print axioms Gate39.obst_many_regular
#print axioms Gate39.obst_cutoff
#print axioms Gate39.tilt_needs
#print axioms Gate39.obst_tilt
#print axioms Gate39.obst_count
#print axioms Gate39.moment_ceiling
