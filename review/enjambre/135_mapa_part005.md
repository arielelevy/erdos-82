# 135 · Mapa de `Part005.lean`

24/12/2026, segunda sesión (la primera no dejó archivo). Un agente, sin gate. Fuente: `~/howe82/Conjectures/Erdos/P82/Part005.lean`,
2234 líneas, SHA-256 `9f97abad…c1b41d`, igual al de `review/2026-12-23/fuentes_sha256.txt`. Leído entero.
De los otros archivos leí sólo los tramos que cito. «005:n» es la línea n de Part005.

## 1. Qué hace

1. Es un archivo de herramientas: 17 secciones y casi ninguna elección de escala. **No tiene ningún `∀ᶠ`.**
2. Bloque *Trace/Ent* (3–841): entropía y KL finitas, la hipótesis de Marton `GGMT`, la condición `Cap` (poca masa en
   cosets), el paso a un coset donde vale `Cap`, y la estructura `Prepared`, que es el contrato de la etapa de preparación.
3. Bloque *Fourier/Spectrum* (842–1166): truncar sumas sobre soportes, contar frecuencias grandes, colas y pivotes en
   medidas producto.
4. Bloque *Transform/Moment* (1167–1644): expandir en coeficientes, reindexar, y los 8 tipos de test, con a lo sumo 3 emisores y 2 filas.
5. Bloque *Angle* (1645–2234): inversión de Fourier con constantes explícitas para el binomial condicionado `B p t h`,
   con `1/4 ≤ p ≤ 3/4`.

## 2. Definiciones y lemas principales

| # | Línea | Nombre | Enunciado en una frase |
|---|---|---|---|
| 1 | 71 | `sender_subset` | Para todo `s ≠ ∅` y `γ > 0` hay `t ⊆ s` no vacío con `|s| ≤ |t|·e^{1/γ}` y `p ∈ [0,1]` con `Σ_{x∈t}(deg_t(x)/|t| − p)² ≤ 1 + γ|t|` |
| 2 | 241 | `gibbs_subprob` | `H(p) ≤ cross(p,q)` si `q ≥ 0`, `Σq ≤ 1` y `q > 0` en el soporte de `p` |
| 3 | 462 | `GGMT m C` (def.) | Marton entrópico: en grupos finitos de exponente `m`, toda ley reflejada `p` tiene `V` con `H(p mod V) ≤ 2CΔ` y `log|V| ≤ H(p) + 2CΔ`, `Δ = H(p−p') − H(p)` |
| 4 | 520 | `kl_push` | Procesamiento de datos: `KL(f_*p, f_*q) ≤ KL(p,q)` |
| 5 | 598 | `Cap p l` (def.) | `p(z+V) ≤ (|V|/|F|)^l` para todo subgrupo `V` y todo coset |
| 6 | 603, 606 | `M`, `eps` (def.) | `M(C) = 100(C+1)` y `eps(C) = 1/(100·M(C))` |
| 7 | 677 | `cap_entropy` | Si vale `Cap p l`: `l(log|F| − log|V|) ≤ H(q mod V) + KL(q,p)` |
| 8 | 762 | `affine_restriction` | Para `l ≥ 0` hay un coset `a+H` cuya tajada de `s` tiene al menos `|s|·|F|^{−l}` puntos y cumple `Cap` con `l` |
| 9 | 796, 830 | `Prepared`, `CanPrepare` | Contrato con 25 campos: tamaños, normas, grupo binario con `log|F| ≤ 2·rank·log 2`, `Cap`, densidad `K`, palabras planas `δ`, ediciones `η`, varianza `γ` |
| 10 | 947 | `block_truncation` | Cortar a soportes `≤ r` y coeficientes `> δ` cuesta `(Π_j(q‖c_j‖+‖b_j‖))^{|H|}/q^{r+1} + |short|·δ`, con `q ≥ 1` |
| 11 | 968 | `holder` | `Σ_z Π_{i∈s}|a_i(z)| ≤ M` si cada `Σ_z|a_i(z)|^{|s|} ≤ M` |
| 12 | 997 | `card_large` | `#{z : ∃i, |a_i(z)| > τ}·τ^g ≤ |I|·M`, con momentos `g` acotados por `M` |
| 13 | 1058 | `mass_tail` | Chebyshev: `μ(|f| > τ) ≤ R/τ²` |
| 14 | 1122 | `mass_inter` | En medida producto, `μ(∩_{i∈P}E_i) ≤ b^{|P|}` si `E_i` tiene masa `≤ b` en la coordenada `i` y los demás sobreviven al remuestreo |
| 15 | 1260 | `marked_expand` | La transformada marcada es `Σ_A mcoeff(A)·block(A)` |
| 16 | 1383 | `ratio_relabel` | La media a priori de `f·testRatio` no cambia al reindexar emisores |
| 17 | 1522, 1527 | `Test`, `test_card` | 8 tipos de test; en total `1+t+2t²+t³+2tk+tk²` |
| 18 | 1796 | `scale` | `1/9 ≤ B(p,t,h)√t ≤ 12` si `pt = h` y `p ∈ [1/4,3/4]` |
| 19 | 2129 | `M_pos` | `‖M(p,t,h,l)‖ ≤ (9/10)^{l−1}·216(|2p−1| + 32/√t)` si `1 ≤ l ≤ t`, `t ≥ 2`, `pt = h` y `p ∈ [1/4,3/4]` |
| 20 | 2214 | `reconstruction` | `Σ_U M(|U|)Π sign` es el cociente `B(½,t−r,h−u)/B(½,t,h)` con error `(2p)^u(2(1−p))^{r−u}(4/5)^{t−r}/(2B(p,t,h))`, donde `r = |H|`, `u = |s|` |

## 3. Constantes y parámetros

- **Marton:** `M = 100(C+1)` y `eps = 1/(10⁴(C+1))` (603, 606). Los usa sólo la rama de Part033 en adelante:
  `alpha = −log(1−eps)/log 2` (033:250). `C = 64q³` viene de 034:220, no de acá.
- **Potencias de `1/γ`:** `e^{1/γ}` (64, 73). El `γ` es libre acá; lo fija 014:1427–1431.
- **Test:** `≤ 2` filas y `≤ 3` emisores (1484–1485, 1580, 1588).
- **Ángulo:** ventana `p ∈ [1/4,3/4]` en todo el bloque. Gaussianas `t/64` (1653), `t/256` (1683) y `t/512` (1699).
  Decaimiento `9/10` por orden (1663) y `4/5` fuera del arco (1662, 2021). `32/√t` (1699). `√t ≤ amp t ≤ 3√t` (1746).
  `1/9` y `12` (1798). `48/√t` (1851). `432 = 48·9` (1870). `216 = 432/2` (2131). `240 = 216/0,9` (2149).
- **Parámetros que elige:** sólo dos, por maximización: el coset `(H,a)` que maximiza `|tajada|·|H|^{−l}` (768–770) y, vía
  `Control.dense_subset` (004:1810), el conjunto que maximiza `densidad + γ·log|S|`. No fija ninguna escala en `n`.

## 4. Cada `∀ᶠ`

**Ninguno.** `grep` de `∀ᶠ`, `atTop` y `Eventually`: sólo 005:1862, `Filter.Eventually.of_forall`, que es «casi en todo
punto» para una integral y no pone umbral. Coincide con los informes 20 y 21. Las condiciones sobre `t` son explícitas:
`t > 0` o `t ≥ 2` (1681, 1718, 2129, 2147).

## 5. Dependencias

**Hacia atrás.** Importa Part004. Usa, con lugar comprobado:
- Part000: `Signs` (693), `Sites` (667), `Sparse` (684), `Pool.NormLE` (459), `ratio` (1366), `mass` y `slice` de Fourier (2195–2199).
- Part001: `wave`, `b`, `c`, `B` (136–145), `norm_c_le_b` (204), `norm_c_le` (223), `norm_c_small` (248), `norm_b_decay` (261),
  `norm_b_outer` (297), `prior` (101), `ratio_of_card_one` (355), `countEvent` (496).
- Part004: `Control.dense_subset` (1810), `Flat` (1867), `degree` y `squareError` (2151–2155).

**Hacia adelante** (`grep` por nombre en Part000–036):

| Lema | Quién lo usa |
|---|---|
| **`affine_restriction`** (principal) | 014:351, `trace_capped_signs`; de ahí a `prepare_caps` (014:568) |
| **`reconstruction`** (principal) | 009:498, `row`. `Part033:816` es otro lema con el mismo nombre |
| **`mass_inter`** (principal) | 009:1400, `pivot_test` |
| `sender_subset` | 014:569 |
| `M_pos`, `M_zero` | 006:188 y 006:67 |
| `M_geometric` | sólo 008:1080, dentro de `M_pos_uniform`, que **no usa nadie** (también lo dicen los informes 22 y 23) |
| `scale` | 006:59 y 008:1826, en los dos casos sólo la cota inferior `1/9` |
| `meanArc_scaled` | 008:1758 |
| `block_truncation` | 010:992 |
| `holder`; `card_large` | 008:617, 009:20, 010:516; 009:1221 |
| `mass_tail` | 009:1580, 012:364 |
| `cap_entropy` | 008:34, `cap_contraction` |
| `test_card` | 012:1618 |
| `M`, `eps` | 033:13–58 (únicos `unfold`), y como símbolos en 033 y 034 |
| `CanPrepare` | 014:685, 1425 y 1469 |
| `GGMT` | hipótesis en 007, 008, 013, 014 y 015 |

## 6. Dónde se pierde cuantitativamente

No hay factoriales sueltos: el único `t!` (1740, 1783) se cancela en una identidad exacta.

1. **`e^{1/γ}`, 64 y 73.** Es la mayor pérdida del archivo por su forma. Aguas abajo `γ = (log log n)⁴/log n`, o sea
   `e^{1/γ} = n^{1/(log log n)⁴}`: subpolinomial. Entra en `K = exp((B+2)·log n/(log log n)⁴)` (014:1427).
2. **`|F|^{−l}`, 765.** Con `log|F| ≤ 2·rank·log 2`, `rank = D·log n` y `l = min(ξ/8, σ/4096)/(2(D+1)log 2)` (014:1425–1426), cuesta a
   lo sumo `n^{min(ξ/8, σ/4096)}`. Es **polinomial**: en tamaño pesa más que 1, pero sólo achica el exponente `1−σ/1024`
   a `1−σ/64`, que ya está presupuestado.
3. **`eps(C) ≈ 10^{−4}/C`, 606.** Es la única constante de Part005 que termina en un exponente: `2/α_q` es la potencia de
   `lengthScale = ⌈D·τ^{−2/α}⌉` (033:390) y de `d_q`. Con `C₂ = 512`, `2/α₂ = 7,11·10⁶`.
4. **`|short|·δ`, 953,** con `|short| = (#{U : |U| ≤ r})^{|H|}` (901): cuenta de soportes elevada a `|H| ≤ 3`. Cota por
   unión, sin usar cancelación. `δ = e^{−δ₀L}` lo paga en Part009.
5. **`b^{|P|}`, 1127, y `R/τ²`, 1060.** Acá son ajustados para lo que suponen. Los factores `binom(t,u)` y `2^t` no son de
   este archivo: aparecen en 009:1574 y 012:357–358.
6. **`32/√t`, 1699 y 2131:** decaimiento polinomial en `t`, no exponencial. Fuerza `240(|2p−1| + 32/√t) ≤ 1/16`
   (006:186), o sea `t ≥ (32·3840)² ≈ 1,5·10¹⁰`. La media `|2p−1|` es la que alimenta `tilt_window` vía `moment_window`
   (008:1048).
7. **`Σe² ≤ Σ|e|`, 47–60:** convierte la cota `L¹` en `L²` con el factor trivial `|e| ≤ 1`.

No hay potencias de logaritmo en Part005: las `(log log n)⁴` y `(log log n)^{1099}` son de Part014.

## 7. Tres cambios baratos

Los tres enunciados compilan como **lemas locales** (Lean 4.36.0, sobre los `.olean` de `~/howe82`, sólo `propext`,
`Classical.choice` y `Quot.sound`; script al final). **No están integrados** ni llevados al teorema final.

1. **`M = 5C`, `eps = 1/(12C)`** en vez de `100(C+1)` y `1/(10⁴(C+1))` (603, 606). Bastan `C ≥ 1`, y salen
   `M_ge`, `eps_pos`, `eps_small`, `contract_big` y `contract_small` con los mismos enunciados de 033:13–60. Por qué
   importa: `eps(512)` crece 835 veces, `2/α₂` baja de `7,11·10⁶` a `8,52·10³` y `M(512)` baja 20 veces, lo que achica
   `rankRate`. Es el cambio con más efecto por línea tocada. **Límite:** sigue `1/α_q ≍ q³`; mejora constantes y
   potencias fijas, no la altura de las exponenciales. Las cifras de los informes 67 y 69 (`640000·log 2·q³` y
   `2/α_q ≥ log 2·10⁴(64q³+1)`) son de esta elección, no del método.
2. **`affine_restriction` con la pérdida real** (765): `|tajada| ≥ |s|·(|H|/|F|)^l`, con el mismo `H`. La prueba original
   lo tiene en la mano (`hscore`, 772) y descarta `|H|^l` en 775–779. Además sobra `l ≥ 0`. **Límite:** si `H` es trivial
   no se gana nada, y el consumidor (014:351–364) acota con `|F|`. Sólo sirve si se arrastra `log|F| − log|H|` hasta
   `TuningA.fraction` (013:1118); en el peor caso, la cota final queda igual.
3. **`scale` con `5/9` en vez de `1/9`** (1798), para `0 < h < t` y sin pedir `p ∈ [1/4,3/4]`. Sale de
   `amp t ≥ (5/2)√t` (Stirling, donde el archivo usa `√t`) y de `√(h(t−h)) ≤ t/2`. En papel, sin compilar, divide por 5 la cadena
   `432 → 86,4`, `216 → 43,2`, `240 → 48`, y el piso `t ≥ 1,5·10¹⁰` del punto 6 de §6 baja a `6,0·10⁸`. **Límite:** es sólo constante; en
   008:1048 entra dentro de un `∀ᶠ` y no cambia su altura.

**Para la tasa:** Part005 no es donde atacar. No crea umbrales, y sus tres holguras son constantes. Lo útil es (1), y
sólo si se quiere una constante `c` explícita (informe 67) o bajar potencias fijas (informe 69).

## Qué queda probado

- PROBADO (compilado, lemas locales): para todo `C ≥ 1`, las dos contracciones de 033:28–58 con `M = 5C` y
  `eps = 1/(12C)`; para `V` y `F` finitos, `s ≠ ∅`, todo `p : V → F` y todo `l` real, `affine_restriction'`; para todo
  `0 < h < t`, `5/9 ≤ B(h/t,t,h)√t`. Sin otra constante oculta.
- El resto es lectura de enunciados y pruebas ya compiladas por otros.

## Qué no

- PARCIAL: el efecto aguas abajo de los tres cambios. No recompilé Part033 a Part036 con las constantes nuevas; sólo vi que
  `M` y `eps` se despliegan únicamente en 033:13–58.
- ABIERTO: si el `γ` de `sender_subset` admite una pérdida menor que `e^{1/γ}`. No lo intenté.
- No revisé si estas mejoras de constantes figuran en informes de otros frentes posteriores a mi copia.

## Primer paso que falta

Reemplazar 005:603–606 y las pruebas de 033:13–58 en una copia del proyecto, y compilar hasta el teorema final.

## Siguiente paso concreto

Si interesa `c`, hacer esa sustitución y rehacer las filas `α_q`, `d_q` y `K_r` del informe 67 con `M = 5C`, `eps = 1/(12C)`.

## Script

`LEAN_PATH` con `~/howe82/.lake/build/lib/lean` y los `build/lib/lean` de sus paquetes; `lean +leanprover/lean4:v4.36.0 -j4 T.lean`,
unos 3 s, sin errores ni avisos. El archivo se compiló en `/tmp/m135`, fuera de `~/howe82`.

```lean
import Conjectures.Erdos.P82.Part005
open Finset Real
open scoped Classical
namespace M135
noncomputable section
def M (C : ℝ) := 5*C
def eps (C : ℝ) := 1/(12*C)
variable {C : ℝ}
theorem M_ge (hC : 1 ≤ C) : 2 ≤ M C := by unfold M; linarith
theorem eps_pos (hC : 1 ≤ C) : 0 < eps C := by unfold eps; positivity
theorem eps_small (hC : 1 ≤ C) : eps C ≤ 1/2 := by
  unfold eps
  rw [div_le_iff₀ (by linarith)]; linarith
theorem contract_big {B H₀ D d I Δ : ℝ} (hC : 1 ≤ C) (hD : 0 ≤ D)
    (hI : 0 ≤ I) (he : 2*d+I=D) (hi : Δ=B-H₀+I) (hb : eps C*B ≤ Δ) :
    H₀+M C*d ≤ (1-eps C)*(B+M C*D) := by
  have hm := M_ge hC
  have h1 := mul_le_mul_of_nonneg_right (eps_small hC)
    (mul_nonneg (show 0 ≤ M C by linarith) hD)
  have h2 := mul_le_mul_of_nonneg_right hm hI
  have h3 := congrArg (fun x => M C*x) he
  linarith only [h1,h2,h3,hi,hb]
theorem contract_small {B D d I Δ b' w' A : ℝ} (hC : 1 ≤ C)
    (hB : 0 ≤ B) (hD : 0 ≤ D) (hI : 0 ≤ I) (_hΔ : 0 ≤ Δ) (he : 2*d+I=D)
    (hi : A ≤ B+I) (hb : Δ ≤ eps C*B)
    (hq : b' ≤ 2*C*(I+2*Δ)) (hw : w' ≤ A + 2*C*(I+2*Δ)) :
    b'+M C*(d+Δ)+(1/10)*w' ≤ (1-eps C)*(B+M C*D) := by
  have hC0 : 0 < C := by linarith
  have h1 := mul_le_mul_of_nonneg_right (eps_small hC)
    (mul_nonneg (show 0 ≤ M C by linarith [M_ge hC]) hD)
  have h2 : eps C * B ≤ B/12 := by
    have : eps C ≤ 1/12 := by
      unfold eps; rw [div_le_iff₀ (by linarith)]; linarith
    linarith [mul_le_mul_of_nonneg_right this hB]
  have h3 := congrArg (fun x => M C*x) he
  have h4 : C*Δ ≤ B/12 := by
    apply le_trans (mul_le_mul_of_nonneg_left hb hC0.le)
    apply le_of_eq; unfold eps; field_simp
  have h5 := mul_le_mul_of_nonneg_right
    (show 2.2*C+0.1 ≤ M C/2 by unfold M; linarith) hI
  have h6 : M C*Δ = 5*(C*Δ) := by unfold M; ring
  linarith only [h1,h2,h3,h4,h5,h6,hi,hq,hw,hB]
end
end M135
namespace Bounty.Regular82.Trace
variable {V F : Type} [Fintype V] [Fintype F] [AddCommGroup F]
theorem affine_restriction' (s : Finset V) (hs : s.Nonempty) (p : V → F) {l : ℝ} :
    ∃ (H : AddSubgroup F) (a : F), (slice s p H a).Nonempty ∧
      (s.card : ℝ) * exp (-l * (log (Nat.card F) - log (Nat.card H))) ≤ (slice s p H a).card ∧
      Ent.Cap (Ent.push (uniform (slice s p H a)) (translate p H a)) l := by
  let _ : Fintype (AddSubgroup F) := Fintype.ofFinite _
  let score (u : AddSubgroup F × F) := ((slice s p u.1 u.2).card : ℝ) *
    exp (-l * log (Nat.card u.1))
  obtain ⟨⟨H,a⟩,_,hm⟩ := exists_max_image univ score univ_nonempty
  have hscore : (s.card : ℝ) * exp (-l * log (Nat.card F)) ≤
      (slice s p H a).card * exp (-l * log (Nat.card H)) := by
    simpa [score, slice, AddSubgroup.card_top] using hm (⊤,0) (mem_univ _)
  have hle : (s.card : ℝ) * exp (-l * (log (Nat.card F) - log (Nat.card H))) ≤
      (slice s p H a).card := by
    apply le_of_mul_le_mul_right _ (exp_pos (-l * log (Nat.card H)))
    refine le_trans (le_of_eq ?_) hscore
    rw [mul_assoc, ← exp_add]; congr 2; ring
  have hpos : (0 : ℝ) < s.card := by exact_mod_cast hs.card_pos
  have ht : (slice s p H a).Nonempty := by
    apply card_pos.mp
    exact_mod_cast (mul_pos hpos (exp_pos _)).trans_le hle
  exact ⟨H,a,ht,hle,cap_of_max s p H a l ht (fun J b => hm (J,b) (mem_univ _))⟩
end Bounty.Regular82.Trace
namespace Bounty.Regular82.Angle
open Stirling
theorem amp_lower' {t : ℕ} (ht : 0 < t) : 5/2 * √(t:ℝ) ≤ amp t := by
  have h1 := sqrt_pi_le_stirlingSeq ht.ne'
  have h2 : 5/2 ≤ √π * √2 := by
    rw [← Real.sqrt_mul pi_pos.le]
    exact Real.le_sqrt_of_sq_le (by linarith [pi_gt_d2])
  rw [amp, Real.sqrt_mul (by norm_num : (0:ℝ) ≤ 2), ← mul_assoc]
  exact mul_le_mul_of_nonneg_right (h2.trans (mul_le_mul_of_nonneg_right h1 (by positivity)))
    (by positivity)
theorem scale' {t h : ℕ} (hh : 0 < h) (hlt : h < t) :
    5/9 ≤ B (h/(t:ℝ)) t h * √(t:ℝ) := by
  have ht : 0 < t := by omega
  have ht' : (0:ℝ) < t := by exact_mod_cast ht
  have hr : (0:ℝ) < ↑(t-h:ℕ) := by exact_mod_cast (show 0 < t-h by omega)
  have hh' : (0:ℝ) < h := by exact_mod_cast hh
  have hs : (h:ℝ) + ↑(t-h:ℕ) = t := by exact_mod_cast Nat.add_sub_of_le hlt.le
  have ha := amp_binomial hh hlt
  have h1 := (amp_bounds hh).2
  have h2 := (amp_bounds (show 0 < t-h by omega)).2
  have h3 := amp_lower' ht
  have hb : 0 < B (h/(t:ℝ)) t h := B_pos (by positivity) (by
    rw [div_lt_one ht']; exact_mod_cast hlt) hlt.le
  have hx := Real.sq_sqrt hh'.le
  have hy := Real.sq_sqrt hr.le
  have hz := Real.sq_sqrt ht'.le
  have hxy : √(h:ℝ) * √(↑(t-h:ℕ):ℝ) ≤ t/2 := by
    nlinarith [sq_nonneg (√(h:ℝ) - √(↑(t-h:ℕ):ℝ))]
  have hprod : amp h * amp (t-h) ≤ 9 * (t/2) := by
    have h0 : 0 ≤ amp (t-h) := (Real.sqrt_nonneg _).trans (amp_bounds (show 0 < t-h by omega)).1
    calc _ ≤ (3*√(h:ℝ)) * (3*√(↑(t-h:ℕ):ℝ)) := mul_le_mul h1 h2 h0 (by positivity)
      _ = 9*(√(h:ℝ) * √(↑(t-h:ℕ):ℝ)) := by ring
      _ ≤ _ := by linarith
  have hst : 0 < √(t:ℝ) := by positivity
  apply le_of_mul_le_mul_right _ hst
  nlinarith [mul_le_mul_of_nonneg_left hprod hb.le]
end Bounty.Regular82.Angle
#print axioms M135.contract_small
#print axioms M135.contract_big
#print axioms Bounty.Regular82.Trace.affine_restriction'
#print axioms Bounty.Regular82.Angle.scale'
```

ESTADO: PARCIAL — mapa de lectura: el archivo tiene 160 teoremas, 61 definiciones, 2 estructuras y 1 abreviatura, leídos todos con sus pruebas; la tabla describe 16 teoremas y 7 definiciones o estructuras principales, y los tres cambios de §7 compilan sólo como lemas locales.
