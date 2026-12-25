# Encargo 59 · Gate de los lemas en Lean de los gates 17 y 19

24/12/2026. Gate de **un** agente (Claude Opus 5.6, el mismo modelo que escribió los gates 17 y 19), sin subagentes.
Se recompiló todo con `lean_suelto.sh` (Lean 4.36.0) contra los módulos ya compilados de `~/howe82`, sin tocar ese
proyecto. Los enunciados se cotejaron con las definiciones de Howe leídas en la fuente. `k = |X|`, `t = |Y|`, `s = |S|`.

## Veredicto

| Punto | Archivo | Compila | Axiomas | ¿Dice lo que el informe afirma? | Veredicto |
|---|---|---|---|---|---|
| `product_bound` | anexo del 17 | sí | los tres | sí: `Sample`, `CanCorrect` y `X ≠ ∅` dan `k·t < (s+1)²` | **pasa** |
| `avg_deficit_le_sum` | anexo del 17 | sí | los tres | sí: `rowbound` se cambia por `\|Σ_j (h_j − t/2)\| ≤ t²` | **pasa** |
| `no_bound` | anexo del 17 | sí | los tres | sí: `D` fijo, `\|X\| = 4a+2` para todo `a ∈ ℕ` | **pasa** |
| `tilt_window_b`, `tilt_window_exists` (`b = b(C)`) | `_gate19/TiltB.lean` | sí | los tres | sí, como lema local | **pasa** |
| `moment_window_b`, `gap_forces`, `prior_forces` | `_gate19/TiltB.lean` | sí | los tres | sí | **pasa** |
| `trials_uniform`, `trials_family` | `_gate19/PoolU.lean` | sí | los tres | sí | **pasa** |
| `pool_uniform`, `pool_reordered` | `_gate19/PoolU.lean` | sí | los tres | sí; `pool_reordered` pide `M ≥ 1`, y el informe no lo dice | **pasa**, con esa precisión |

«Los tres» son `propext`, `Classical.choice` y `Quot.sound`. Las tres compilaciones terminaron con `exit 0`. En las fuentes no hay
`sorry`, `axiom`, `native_decide`, `unsafe`, `macro`, `notation` ni `instance` (búsqueda de texto). Los SHA-256 de `PoolU.lean` y
`TiltB.lean` coinciden con los que publica el informe 19. El Lean del 17 se extrajo del bloque de su anexo: `_gate17/` no existe.

## `no_bound`: los dos controles pedidos

El enunciado que imprime el compilador es

```
∃ S x D, CanCorrect D 32 2 ∧ ∀ (a : ℕ), ∃ G x y v o w, Ready G D x y v o w (2 * a + 2) 32 1 32
```

- **`D` es fijo. PROBADO.** `S`, su `Fintype` y `D` se cuantifican antes que `a`, y `CanCorrect D 32 2` queda fuera del `∀ a`. También
  son constantes `q = 2`, `m = 32`, `U = 1`, `R = 32` y `|Y| = 2`. Con `a` cambian `G`, las inmersiones, `o`, `w` y `d = 2a+2`.
- **`|X|` es arbitrariamente grande. PROBADO.** `X = Bool × Fin (2a+1)`, o sea `|X| = 4a+2`. No toma *todo* valor
  natural, sólo los `≡ 2 (mod 4)`, pero no está acotado, que es lo que se usa.
- **No es un enunciado vacío. PROBADO.** `fixed_design` (anexo) lo reformula: con el mismo `D`, para todo `N` hay un `Ready` con
  `|X| > N`, `|V| = |X| + 2 + 216s` y un regular `T` de `|X| + 2 + 2s` vértices, que sale de `Assembly.finish`. Son las cuentas
  `4a+4+216s` y `4a+4+2s` del informe. Por la prueba, el déficit es 1 en los dos emisores: el banco hace trabajo.
- **Alcance.** El tipo de vértices depende de `a`. Es `Ready ∧ CanCorrect`, no `HasSample`. No dice nada de un grafo cualquiera, y
  el informe 17 lo declara.

## `product_bound` y `avg_deficit_le_sum`

- **`k³ < (s+1)⁴`: PROBADO, ahora en Lean** (`Gate59.B`). El informe 17 lo daba como «Lean + una línea». Para todo `Sample` con
  `CanCorrect` y `X ≠ ∅`: `k ≤ t²`, `k·t < (s+1)²` y `k³ < (s+1)⁴`, sin constantes ocultas. `HasSample G b` con `b ≥ 0` da `X ≠ ∅`,
  porque `b < k`.
- **«Sin usar `rowbound`» (comentario del Lean): hay que leerlo como lo aclara el informe.** El teorema recibe `rowbound` como
  campo de `Sample` y lo usa por medio de `to_ready`; la cuenta posterior no lo usa.
- **«`rowbound` es un artefacto»: PROBADO para `Moment.choose`, ahora en Lean** (`Gate59.choose_sum`). El informe 17 probaba sólo el
  lema de la media. `choose_sum` es el `choose` de Howe sin las hipótesis `hw` y `hc`, con la cota de la suma en su lugar; la
  prueba es la misma. `sum_from_rowbound` prueba que la hipótesis nueva se sigue de las viejas, así que es más débil o igual.
- No se rehizo `to_ready` ni `product_bound` con un `Sample` sin `rowbound`. La cota `k < (s+1)²/2` de esa variante sigue **en papel**
  (PARCIAL). Leí `to_ready`: usa `rowbound` una sola vez, como argumento de `choose`.

## El lema local de `b = b(C)`

- `tolB b A L = A·L/(log(A·L))^b`, y `tolB 80 = tol` por `rfl`. La conclusión es la de `CBS.tilt_window` (Part008:1032), con `tolB b`
  en lugar de `tol`.
- Cuantificadores de `tilt_window_exists`: para todo `A ≥ 1` y `η > 0` existe `b ≥ 24` con `b ≤ 25 + max(0, log(6A/η))`, y vale para
  **todo** `L ≥ e^e` y todo `h`. `b` no depende de `L`; el umbral no depende de `A` ni de `η`. Es lo que dice el informe.
- La hipótesis sobre `h` no es vacía: se cumple en `h = senders L/2` (`example` compilado en `TiltB2.lean`).
- **Es local.** Ningún teorema de Howe lo consume, y no da `exp₆` ni una tasa. El informe 19 lo dice.

## Los lemas uniformes del 19

- `trials_uniform`: `C` y `N₀` se eligen después de `ρ, σ, A` y antes de `n, b, M`. Ventanas: `1 ≤ b ≤ √(log log n)` y
  `0 < M ≤ √(log log n)`. `RefSplit` y `Trial` tienen la misma forma que en `Update.Trials` (Part017:512). `N₀` existe sin cota.
- `pool_uniform`: `D, ξ, N₀` antes que `M, B`, con `M ≥ 1`, `B > 0`, `2(M+2) ≤ √(log log n)` y `2(B+4) ≤ √(log log n)`.
- **Precisión:** `pool_reordered` pide `M ≥ 1` y `PoolLemma` (Part000:555) pide `0 < M`. No es literalmente `PoolLemma` con los
  cuantificadores cambiados. No probé el tramo `0 < M < 1`. No afecta el uso del informe, `M = 10b+300`.

## Qué queda probado

Los tres teoremas del gate 17 y los nueve del gate 19 que figuran en la tabla compilan y dicen lo que sus informes afirman, con la
precisión `M ≥ 1`. Son nuevos, en Lean y **sin gate**: `Gate59.B`, `Gate59.fixed_design`, `Gate59.sum_from_rowbound` y `Gate59.choose_sum`.

## Qué no

- No revisé las partes en papel de los informes 17 y 19: T2′, el conteo de §4.1, las alturas `E_k`, «manda `prior_density`».
- De `PoolU.lean` leí los enunciados principales y la prueba de `trials_family`; las demás pruebas las valida el kernel.
- No repetí los mutantes del gate 19.

## Primer paso que falla o falta

Ninguno falla. Falta el tramo `0 < M < 1` en `pool_reordered`, si se lo quiere citar como `PoolLemma` reordenado.

## Siguiente paso concreto

Agregar «`M ≥ 1`» donde el informe 19 describe `pool_reordered`, y citar `Gate59.B` y `Gate59.choose_sum` para (B) y para el artefacto.

## Anexo. Reproducción y Lean propio

Archivos auxiliares en `review/enjambre/_gate59/` con sus `.log`. `Gate17.lean` es el anexo del 17 más dos `#check`; `Extra17.lean` agrega
lo que sigue; `TiltB2.lean` y `PoolU2.lean` agregan a los originales más `#print axioms` y el `example`. Cada uno se repite con
`bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate59/<archivo>.lean`.

```lean
namespace Gate59
open Bounty.Regular82 Bounty.Regular82.Bank Bounty.Regular82.Assembly Bounty.Regular82.Selection Finset
open scoped Classical

/-- (B), sobre los testigos mismos: `X ≠ ∅`, `Sample` y `CanCorrect` dan `k ≤ t²`, `k t < (s+1)²`, `k³ < (s+1)⁴`. -/
theorem B {V S X Y Ω J : Type} [Fintype V] [Fintype S] [Fintype X] [Fintype Y] [Fintype Ω] [Fintype J]
    {q : ℕ} {G : SimpleGraph V} {D : Design q S}
    {x : X → V} {y : Ω → Y → V} {a : Vertex S → V} {o : X → Bool} {w : Y → Word q}
    {μ ν : Law Ω} {B : Ω → Y → X → ℝ} {E : J → Ω → Prop} {F : X → Y → Ω → Prop}
    {d m : ℕ} {U : ℤ} {R p ε α β H δ : ℝ}
    (h : Sample G D x y a o w μ ν B E F d m U R p ε α β H δ)
    (hc : CanCorrect D m (Fintype.card Y)) [Nonempty X] :
    (Fintype.card X : ℝ) ≤ (Fintype.card Y : ℝ)^2 ∧
      (Fintype.card X : ℝ) * Fintype.card Y < ((Fintype.card S : ℝ)+1)^2 ∧
      (Fintype.card X : ℝ)^3 < ((Fintype.card S : ℝ)+1)^4 := by
  have hX : 0 < Fintype.card X := Fintype.card_pos
  have hδ : 0 ≤ δ := (abs_nonneg _).trans (h.xclose (Classical.arbitrary X))
  have h1 := Gate17.product_bound h hc
  have h2 : (Fintype.card X : ℝ) ≤ (Fintype.card Y : ℝ)^2 := by
    refine le_trans ?_ h.rowbound
    nlinarith [(Nat.cast_nonneg (Fintype.card X) : (0:ℝ) ≤ _)]
  refine ⟨h2, h1, ?_⟩
  have h0 : (0:ℝ) < Fintype.card X := by exact_mod_cast hX
  calc (Fintype.card X : ℝ)^3 = (Fintype.card X:ℝ)^2 * Fintype.card X := by ring
    _ ≤ (Fintype.card X:ℝ)^2 * (Fintype.card Y:ℝ)^2 := by gcongr
    _ = ((Fintype.card X:ℝ) * Fintype.card Y)^2 := by ring
    _ < (((Fintype.card S:ℝ)+1)^2)^2 := by gcongr
    _ = _ := by ring

/-- `D` fijo y `|X|` más grande que cualquier `N`; regular de `|X|+2+2s` vértices y `|V| = |X|+2+216s`. -/
theorem fixed_design : ∃ (S : Type) (_ : Fintype S) (D : Design 2 S), CanCorrect D 32 2 ∧
    ∀ N : ℕ, ∃ (V X : Type) (_ : Fintype V) (_ : Fintype X) (G : SimpleGraph V) (x : X → V)
      (y : Bool → V) (v : Vertex S → V) (o : X → Bool) (w : Bool → Word 2) (d : ℕ),
      N < Fintype.card X ∧ Ready G D x y v o w d 32 1 32 ∧
      Fintype.card V = Fintype.card X + 2 + 216 * Fintype.card S ∧
      ∃ T, Regular G T ∧ T.ncard = Fintype.card X + 2 + 2 * Fintype.card S := by
  obtain ⟨S, fS, D, hD, h⟩ := Gate17.no_bound
  refine ⟨S, fS, D, hD, fun N => ?_⟩
  obtain ⟨G, x, y, v, o, w, hr⟩ := h N
  refine ⟨_, _, inferInstance, inferInstance, G, x, y, v, o, w, _, ?_, hr, ?_, ?_⟩
  · simp only [Gate17.XX, Fintype.card_prod, Fintype.card_bool, Fintype.card_fin]; omega
  · change Fintype.card ((Gate17.XX N ⊕ Bool) ⊕ (S × State × Bool)) = _
    rw [Fintype.card_sum, Fintype.card_sum, Fintype.card_prod (α := S), Fintype.card_prod (α := State),
      state_card, Fintype.card_bool]; ring
  · have hD' : CanCorrect D 32 (Fintype.card Bool) := by rw [Fintype.card_bool]; exact hD
    have h := finish G D x y v o w _ 32 1 32 hr hD'
    rwa [Fintype.card_bool] at h

/-- La hipótesis sobre la suma es consecuencia de las de `Moment.avg_deficit_le`. -/
theorem sum_from_rowbound {J : Type} [Fintype J] (h : J → ℝ) {t δ : ℝ}
    (hw : ∀ j, |h j - t/2| ≤ δ) (hc : (Fintype.card J : ℝ) * δ ≤ t^2) :
    |∑ j, (h j - t/2)| ≤ t^2 :=
  ((abs_sum_le_sum_abs _ _).trans ((sum_le_sum (s := univ) fun j _ => hw j).trans_eq
    (by simp))).trans hc
end Gate59
#print axioms Gate59.B
#print axioms Gate59.fixed_design
#print axioms Gate59.sum_from_rowbound

namespace Gate59
open Finset Bounty.Regular82 Bounty.Regular82.Moment Bounty.Regular82.Selection
open scoped Classical
variable {Ω I J U : Type} [Fintype Ω] [Fintype I] [Fintype J] [Fintype U] [DecidableEq I]
/-- `Moment.choose` de Howe con `hw` y `hc` cambiadas por la cota de la suma. -/
theorem choose_sum (μ ν : Law Ω) (A : Ω → I → I → ℝ) (B : Ω → I → J → ℝ)
    (E : U → Ω → Prop) (F : J → I → Ω → Prop) (h : J → ℝ)
    {p ε α β D R d : ℝ}
    (hI : 0 < Fintype.card I) (hp : p ∈ Set.Icc 0 1) (hε : 0 ≤ ε) (hR : 0 < R)
    (hA : ∀ x i l, A x i l ∈ Set.Icc 0 1) (hB : ∀ x i j, B x i j ∈ Set.Icc 0 1)
    (hh : ∀ j, h j / (Fintype.card I : ℝ) ∈ Set.Icc 0 1)
    (hd : |d - ((Fintype.card J : ℝ) + Fintype.card I)/2| ≤ 1)
    (hc : |∑ j, (h j - (Fintype.card I : ℝ)/2)| ≤ (Fintype.card I : ℝ)^2)
    (hexact : ∀ x, 0 < ν.wt x → ∀ j, ∑ i, B x i j = h j)
    (he : ∑ u, μ.prob (E u) ≤ α) (hf : ∀ j, ∑ i, μ.prob (F j i) ≤ β)
    (hD : μ.mean (fun x => intErr (A x) p) ≤ D)
    (hcomp : Comparison μ ν A B E F h ε)
    (hcost : cost (Fintype.card I) (Fintype.card J) (Fintype.card U) α β D ε R < 1) :
    ∃ x, 0 < ν.wt x ∧ (∀ u, ¬E u x) ∧ (∀ j i, ¬F j i x) ∧
      (∀ j, ∑ i, B x i j = h j) ∧ |avg (deficit d (A x) (B x))| ≤ 4 * Fintype.card I ∧
      ∑ i, (deficit d (A x) (B x) i - avg (deficit d (A x) (B x)))^2 ≤ R^2 := by
  have hi := (intErr_compare μ ν A hp hε hcomp.adj hcomp.wedge).trans
    (add_le_add hD le_rfl)
  have hj := rowErr_le ν B h hε hB hh hcomp.bit hcomp.pair
  let G := fun x => 2 * (intErr (A x) p + rowErr (B x) h)
  have hG (x : Ω) : 0 ≤ G x := by
    unfold G intErr rowErr
    positivity
  have hu := mul_le_mul_of_nonneg_left (add_le_add hi hj) (by norm_num : (0:ℝ) ≤ 2)
  rw [← Law.mean_add, ← Law.mul_mean] at hu
  have hb := fail_le μ ν E F he hf hcomp.bank hcomp.edit
  obtain ⟨x,hx,hclean,hsq⟩ := select_clean ν _ G (sq_pos_of_pos hR) hb hG hu hcost
  exact ⟨x, hx, fun u h' => hclean (.inl ⟨u,h'⟩), fun j i h' => hclean (.inr ⟨j,i,h'⟩),
    hexact x hx, Gate17.avg_deficit_le_sum hI _ _ h (hA x) (hexact x hx) hd hc,
    (centered_deficit_le hI d p (A x) (B x) h).trans hsq.le⟩
end Gate59
#print axioms Gate59.choose_sum
```

ESTADO: PROBADO — los lemas en Lean de los gates 17 y 19 recompilan con los tres axiomas habituales y dicen lo que afirman sus informes; en `no_bound`, `D` es fijo y `|X| = 4a+2` no está acotado; única precisión: `pool_reordered` pide `M ≥ 1`.
