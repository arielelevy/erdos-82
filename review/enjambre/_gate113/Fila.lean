import Conjectures.Erdos.P82.Part036

/-! Encargo 113. Fila `ScaleCB.uniform` (Part009:1890): versión con testigos `W`, `η₀` explícitos y con
umbral explícito para el filtro de `tilt_window`; los otros filtros entran como la hipótesis `Resto`. -/
set_option maxRecDepth 8000
set_option maxHeartbeats 4000000
namespace Fila113
open Filter Real Bounty.Regular82 Bounty.Regular82.Scale Bounty.Regular82.CBS
  Bounty.Regular82.ScaleCB Bounty.Regular82.Arc
open scoped Classical
noncomputable section

/-- Los parámetros de `choose_width` (Part009:1799–1802), explícitos. -/
def Tw (δ α : ℝ) : ℝ := 2*δ/α
def yw (δ α : ℝ) (g : ℕ) : ℝ := δ / (200 * (exp (Tw δ α) + g))
def σw (A δ α : ℝ) (g : ℕ) : ℝ := (yw δ α g)^2 / (8*A)
def ηw (A δ α : ℝ) (g : ℕ) : ℝ := yw δ α g / (4*A)

/-- Umbral en `L` del filtro de `tilt_window` con `η = ηw`. -/
def L0 (A δ α : ℝ) (g : ℕ) : ℝ := exp ((6*A/ηw A δ α g) ^ ((1:ℝ)/56))
/-- El mismo umbral en `n`, con `L = log n`. -/
def N0 (A δ α : ℝ) (g : ℕ) : ℕ := ⌈exp (L0 A δ α g)⌉₊

theorem yw_pos {δ α : ℝ} (hδ : 0 < δ) (g : ℕ) : 0 < yw δ α g := by
  unfold yw; positivity
theorem σw_pos {A δ α : ℝ} (hA : 0 < A) (hδ : 0 < δ) (g : ℕ) : 0 < σw A δ α g := by
  have := yw_pos (α := α) hδ g
  unfold σw; positivity
theorem ηw_pos {A δ α : ℝ} (hA : 0 < A) (hδ : 0 < δ) (g : ℕ) : 0 < ηw A δ α g := by
  have := yw_pos (α := α) hδ g
  unfold ηw; positivity

/-- `tilt_window` desde un `L` explícito (misma cuenta que Part008:1033). -/
theorem tilt_real {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) {L : ℝ}
    (h0 : exp ((6*A/η) ^ ((1:ℝ)/56)) ≤ L) :
    ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ η := by
  intro h hh
  have hA' := zero_lt_one.trans_le hA
  have hq : 0 < 6*A/η := by positivity
  have hL : 0 < L := (exp_pos _).trans_le h0
  have hr : (6*A/η) ^ ((1:ℝ)/56) ≤ log L := (Real.le_log_iff_exp_le hL).mpr h0
  have hr0 : 0 < (6*A/η) ^ ((1:ℝ)/56) := rpow_pos_of_pos hq _
  have he : 0 < log L := hr0.trans_le hr
  have hp : 6*A/η ≤ log L ^ 56 := by
    calc 6*A/η = ((6*A/η) ^ ((1:ℝ)/56)) ^ 56 := by
          rw [← Real.rpow_natCast, ← Real.rpow_mul hq.le]; norm_num
      _ ≤ _ := pow_le_pow_left₀ hr0.le hr 56
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by unfold raw; positivity) (senders_low L)
  refine (tilt_angle ht hh).trans ((div_le_iff₀ ht).mpr ?_)
  calc
    _ ≤ (6*A) * raw L 80 := by linarith only [tol_le hA hL he]
    _ ≤ (log L ^ 56 * η) * raw L 80 :=
      mul_le_mul_of_nonneg_right ((div_le_iff₀ hη).mp hp) (by unfold raw; positivity)
    _ = η * raw L 24 := by unfold raw; field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (senders_low L) hη.le

/-- `choose_width` (Part009:1790) con sus testigos a la vista. -/
theorem width_explicit {A δ α : ℝ} (hA : 0 < A) (hδ : 0 < δ) (hα : 0 < α) (g : ℕ) :
    ∀ L k R w : ℝ, 0 ≤ L → 0 ≤ k → k ≤ 2*A*L → R ≤ σw A δ α g * L → w ≤ k * ηw A δ α g →
        2*(δ*L) ≤ ((⌊α * L⌋₊ + 1 : ℕ):ℝ) * Tw δ α ∧
        exp (Tw δ α) * (w + √(k * (σw A δ α g * L))) ≤ δ*L/4 ∧
        (g:ℝ) * (w + √(k * R)) ≤ δ*L/200 := by
  intro L k R w hL hk hk' hr hw
  have hy : 0 < yw δ α g := yw_pos hδ g
  have hσ : 0 < σw A δ α g := σw_pos hA hδ g
  have hη : 0 < ηw A δ α g := ηw_pos hA hδ g
  have hT : 0 ≤ Tw δ α := by unfold Tw; positivity
  have h1 : w ≤ yw δ α g*L/2 := by
    apply hw.trans
    apply (mul_le_mul_of_nonneg_right hk' hη.le).trans
    exact le_of_eq (by unfold ηw; field_simp; ring)
  have h2 : √(k * (σw A δ α g * L)) ≤ yw δ α g*L/2 := by
    apply Real.sqrt_le_iff.mpr
    refine ⟨by positivity, (mul_le_mul_of_nonneg_right hk' (mul_nonneg hσ.le hL)).trans ?_⟩
    exact le_of_eq (by unfold σw; field_simp; ring)
  have hw' : w + √(k * (σw A δ α g * L)) ≤ yw δ α g*L := by linarith only [h1,h2]
  have h3 : (exp (Tw δ α) + g) * (yw δ α g*L) = δ*L/200 := by unfold yw; field_simp
  refine ⟨?_,?_,?_⟩
  · push_cast
    apply le_trans _ (mul_le_mul_of_nonneg_right (Nat.lt_floor_add_one (α*L)).le hT)
    exact le_of_eq (by unfold Tw; field_simp)
  · apply (mul_le_mul_of_nonneg_left hw' (exp_pos _).le).trans
    linarith only [h3, mul_nonneg (Nat.cast_nonneg (α := ℝ) g) (mul_nonneg hy.le hL),
      mul_nonneg hδ.le hL]
  · have he := add_le_add (le_refl w) (Real.sqrt_le_sqrt (mul_le_mul_of_nonneg_left hr hk))
    apply (mul_le_mul_of_nonneg_left (he.trans hw') (Nat.cast_nonneg g)).trans
    exact (mul_le_mul_of_nonneg_right (le_add_of_nonneg_left (exp_pos (Tw δ α)).le)
      (mul_nonneg hy.le hL)).trans_eq h3

/-- Lo que dan, en un `L` dado, los filtros de `uniform` que NO son `tilt_window`:
`sender_range`, `demand_range`, `counts`, `gap_window` y `total_uniform`. -/
structure Resto (A δ B σ L : ℝ) (g v N : ℕ) : Prop where
  times : 12 ≤ senders L
  many : ∀ n b : ℕ, n+b = senders L → b ≤ 3 → g < n ∧ 2 * (b + 1 + g) ≤ senders L
  demand : ∀ h : ℕ, |(h:ℝ) - (senders L:ℝ)/2| ≤ 1 + tol A L →
    |(h:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L
  rows : ∀ h : ℕ, |(h:ℝ) - (senders L:ℝ)/2| ≤ 3 * tol A L →
    1/4 ≤ h / (senders L:ℝ) ∧ h / (senders L:ℝ) ≤ 3/4 ∧
    h / (senders L:ℝ) * senders L = h ∧
    240 * (|2 * (h / (senders L:ℝ)) - 1| + 32 / √(senders L:ℝ)) ≤ 1/16
  gap : 20 ≤ δ*L ∧ 2 * (innerRadius L + 1) ≤ δ*L ∧ innerRadius L ≤ σ*L ∧
      20 * (innerRadius L + 1) ≤ ((cutoff A L / 2 : ℕ):ℝ) ∧
      L^v ≤ exp (((cutoff A L / 2 : ℕ):ℝ) / 10)
  total : Total A δ B L (innerRadius L) g v N

/-- `Resto` es exactamente lo que entregan esos cinco lemas de Howe (no es una hipótesis vacía). -/
theorem resto_eventually {A δ B σ : ℝ} (hA : 1 ≤ A) (hδ : 0 < δ) (hσ : 0 < σ) (hB : 0 ≤ B)
    (g v N : ℕ) : ∀ᶠ L : ℝ in atTop, Resto A δ B σ L g v N := by
  filter_upwards [sender_range g, demand_range hA, counts hA, gap_window hA hδ hσ v,
    total_uniform hA hδ hB g v N] with L ht hd hc hgap herr
  exact ⟨ht.1, ht.2, hd, hc, hgap, herr _ le_rfl⟩

/-- **La fila, puntual.** Con `W = Tw` y `η₀ = σw` explícitos: en todo `L ≥ L0` donde valga `Resto`,
vale `Ready`. -/
theorem uniform_real {A δ α B : ℝ} {g : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ) (hα : 0 < α)
    (hg : 0 < g) (v N : ℕ) {L : ℝ} (h0 : L0 A δ α g ≤ L)
    (hR : Resto A δ B (σw A δ α g) L g v N) :
    Ready A δ α B (Tw δ α) (σw A δ α g) L g v N := by
  have hA' := zero_lt_one.trans_le hA
  have hη := ηw_pos (α := α) hA' hδ g
  have htilt := tilt_real hA hη h0
  obtain ⟨hx,hxr,hrs,hs,hpoly⟩ := hR.gap
  refine ⟨hg, hR.times, hR.many, hR.demand, hR.rows, ?_, hR.total⟩
  intro J inst ξ m u d b h budget hk hd hb hh
  have hw : ∑ j, |2 * (h j / (senders L:ℝ)) - 1| ≤ (Fintype.card J:ℝ) * ηw A δ α g := by
    apply (Finset.sum_le_sum (fun j _ => htilt _ (hh j))).trans
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  obtain ⟨hr,hS,hRr⟩ := width_explicit hA' hδ hα g L _ _ _ budget.Lpos.le
    (Nat.cast_nonneg _) hk hrs hw
  have hcard : (countShort J ⌊α*L⌋₊:ℝ) ≤ exp (δ * L / 1000) :=
    budget.short_count hk (show ⌊α*L⌋₊ ≤ 10*⌊α*L⌋₊ by omega)
  exact ⟨hrs, tune _ hx (by unfold Tw; positivity) hr hb hS hRr hg hxr hs (hd.trans hpoly) hcard
    le_rfl⟩

/-- **La fila, con `N₀` explícito en `n`** (`L = log n`): para todo `n ≥ N0 = ⌈exp (L0)⌉`. -/
theorem uniform_explicit {A δ α B : ℝ} {g : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ) (hα : 0 < α)
    (hg : 0 < g) (v N : ℕ) :
    ∀ n : ℕ, N0 A δ α g ≤ n → Resto A δ B (σw A δ α g) (log n) g v N →
      Ready A δ α B (Tw δ α) (σw A δ α g) (log n) g v N := by
  intro n hn hR
  refine uniform_real hA hδ hα hg v N ?_ hR
  have h1 : exp (L0 A δ α g) ≤ (n:ℝ) := (Nat.le_ceil _).trans (by exact_mod_cast hn)
  exact (Real.le_log_iff_exp_le ((exp_pos _).trans_le h1)).mpr h1

/-- Recupera `ScaleCB.uniform` con sus testigos a la vista: el `∀ᶠ` es `L ≥ max L0 L₁`, donde `L₁` es
el umbral (no explícito acá) de `Resto`. -/
theorem uniform_again {A δ α B : ℝ} {g : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ) (hα : 0 < α)
    (hB : 0 ≤ B) (hg : 0 < g) (v N : ℕ) :
    ∃ L₁ : ℝ, ∀ L : ℝ, max (L0 A δ α g) L₁ ≤ L →
      Ready A δ α B (Tw δ α) (σw A δ α g) L g v N := by
  obtain ⟨L₁, h₁⟩ := eventually_atTop.mp
    (resto_eventually (B := B) hA hδ (σw_pos (α := α) (zero_lt_one.trans_le hA) hδ g) hB g v N)
  exact ⟨L₁, fun L hL => uniform_real hA hδ hα hg v N ((le_max_left _ _).trans hL)
    (h₁ L ((le_max_right _ _).trans hL))⟩

/-- Altura del umbral explícito: `6A/ηw = 4800·A²·(e^{2δ/α}+g)/δ`. -/
theorem six_over_eta {A δ α : ℝ} {g : ℕ} (hA : 0 < A) (hδ : 0 < δ) :
    6*A/ηw A δ α g = 4800 * A^2 * (exp (2*δ/α) + g) / δ := by
  have : 0 < exp (2*δ/α) + (g:ℝ) := by positivity
  unfold ηw yw Tw; field_simp; ring

/-- Si `6A/ηw ≤ exp₂ X`, entonces `N0 ≤ ⌈exp₄ X⌉`. -/
theorem N0_le_exp4 {A δ α X : ℝ} {g : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ)
    (hX : 6*A/ηw A δ α g ≤ exp (exp X)) :
    N0 A δ α g ≤ ⌈exp (exp (exp (exp X)))⌉₊ := by
  have hA' := zero_lt_one.trans_le hA
  have hη := ηw_pos (α := α) hA' hδ g
  have hq : 0 < 6*A/ηw A δ α g := by positivity
  apply Nat.ceil_mono
  unfold L0
  apply exp_le_exp.mpr
  apply exp_le_exp.mpr
  calc _ ≤ (exp (exp X)) ^ ((1:ℝ)/56) := rpow_le_rpow hq.le hX (by norm_num)
    _ ≤ (exp (exp X)) ^ (1:ℝ) :=
      rpow_le_rpow_of_exponent_le (Real.one_le_exp (exp_pos X).le) (by norm_num)
    _ = _ := rpow_one _

end
end Fila113

#print axioms Fila113.tilt_real
#print axioms Fila113.width_explicit
#print axioms Fila113.resto_eventually
#print axioms Fila113.uniform_real
#print axioms Fila113.uniform_explicit
#print axioms Fila113.uniform_again
#print axioms Fila113.six_over_eta
#print axioms Fila113.N0_le_exp4
