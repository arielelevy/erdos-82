# Encargo 139 · Mapa de `Part009.lean`

24/12/2026. Un agente (`claude-opus-5-6`), sin subagentes. **Sin gate.** La sesión anterior se cortó sin dejar informe;
éste se hizo entero en la segunda. Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; no se tocó). `NNN:l` es
`PartNNN.lean`, línea `l`; sin prefijo, `Part009.lean`. `L = log n`, `s = senders L ≈ L/(log L)^24`.

**Cobertura:** 2001 líneas leídas, con los **103 teoremas** y las 43 definiciones del archivo. La tabla de §2 describe 20.
De los demás archivos leí sólo los lemas que cito.

## 1. Qué hace el archivo

1. Acota el error entre el numerador de Fourier de «todas las filas dan el grado pedido» y su término principal:
   restaura los coeficientes recortados y suma los patrones no dominantes (`reduction`, `numerator`).
2. Prueba que, para `L` grande, la suma de todos esos errores es `≤ 1/L^N` (`total_uniform`).
3. Da las cotas del arco (cerca y lejos de `θ = 0`) y elige el peso `e^T`, el ancho y el radio (`tune`, `choose_width`).
4. Prueba que los soportes con coeficiente grande son pocos o improbables, por pivotes y Sauer–Shelah
   (`pivot_poly`, `marked_bounds`), y fija el presupuesto `Budget` que paga la cota de unión.
5. Reúne todo en `ScaleCB.choose`: elige `δ, α, u`, después `W, η₀`, y entrega `Budget` y `Ready` para `L` grande.

## 2. Definiciones y lemas principales (20)

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 63 | `Fourier.restore_and_sum` | Cambiar los momentos parciales por esperanzas condicionales cuesta `\|I\|·δM/(q·masa)·Σ‖K‖`, más la suma de los patrones retenidos que no son dominantes. |
| 251 | `Fourier.pattern_card` | Los patrones controlados son a lo sumo `\|V\|·\|D\|^{\|I\|}·\|V\|^{\|H\|}`. |
| 288 | `Fourier.angular_tail` | La suma de núcleos no dominantes es `≤ C^k·2^{\|H\|\|T\|}·((1+a^n)^k(1+\|D\|a^r)^n(1+\|E\|(2^{\|H\|}b)^r) − 1)`. |
| 397 | `Fourier.reduction` | Suma recortada menos término principal `≤ restoreBound + tailBound`. |
| 571 | `Fourier.numerator` | Lo mismo para el evento `u = h`, dividido por `fairScale`: error `≤ ε + assignmentError`. |
| 631, 651 | `ScaleCB.Total`, `total_uniform` | Para `L` grande y todo `R ≥ 64(log L)^27`, arco cercano + lejano + `assignmentError ≤ 1/L^N`. |
| 704 | `Arc.generating_bound` | `∏(q‖c_j‖+‖b_j‖) ≤ exp(q·(Σ\|2p_j−1\| + √(\|J\|R)))` si `Σθ² ≤ R`. |
| 720, 731 | `Arc.inner`, `Arc.outer` | Adentro, un error aditivo `ε` cuesta un factor `1+ε·e^{R/4}`; afuera, `∏‖b‖ ≤ e^{−R/64}`. |
| 790 | `Spectrum.moment_exposed` | El momento `2r` de la función característica se acota exponiendo `2r` copias, fila por fila. |
| 942, 1010 | `Arc.Parameters`, `Arc.tune` | Siete desigualdades entre peso, volumen, pérdidas, brecha y momento; valen con `Q = e^T`, `X = δL`. |
| 1080 | `Spectrum.pivot_poly` | Una familia sin conjunto pivote de tamaño `u` tiene `≤ e(\|J\|+1)^u` miembros. |
| 1119 | `Support82.Budget` | Las once condiciones entre `A, ξ, δ, L, g, u, r` que paga la cota de unión. |
| 1142 | `Support82.choose_sparse` | Existe `α > 0` tal que para todo `L ≥ 0` hay `d ≥ 0` con `2AL·e^{−d} + 10⌊αL⌋d ≤ δL/1000`. |
| 1189 | `Support82.choose_budget` | Existen `α, u` tales que `Budget … ⌊αL⌋` vale para `L` grande. |
| 1558 | `Spectrum.marked_bounds` | Dos colas: soporte no vacío de tamaño `< h`, y pivote de tamaño `u`, ésta `≤ C(\|I\|,u)(\|D₀\|R/τ²)^u`. |
| 1718, 1732 | `Budget.regular_cost`, `marked_cost` | Con `R ≤ e^{−2ξL}`, costo local `≤ e^{−ξL/2}` y global `≤ e^{−6AL−ξL}`. |
| 1793 | `Arc.choose_width` | Existen `T, σ, η`, que dependen sólo de `A, δ, α, g`, con `e^T·ancho ≤ δL/4` y `g·ancho ≤ δL/200`. |
| 1832 | `Arc.parameter_window` | Para `L` grande vale `Parameters` para todo vector `h` con `\|h_j − s/2\| ≤ 3·tol`. |
| 1865, 1900 | `ScaleCB.Ready`, `choose` | Todo lo anterior en una estructura; existen `δ, α, u` y, para cada `g > 0`, `W, η₀`. |
| 1977 | `Fourier.controlled_of_kept` | Un patrón con todos sus coeficientes grandes tiene sus diferencias simétricas en `D` y su marca en `E`. |

## 3. Constantes y parámetros

**Elegidos por el archivo**

| Parámetro | Valor | Línea |
|---|---|---|
| `δ` | `ξ/(100(m+1))` | 1136 |
| `d`, `α` | `d = 4000A/δ`; `α = δ/(20000d) = δ²/(8·10⁷A)` | 1145, 1147 |
| `u` | primer natural que da `exists_nat_ge` por encima de `(12A+2ξ)/ξ` | 1193 |
| `r` | `⌊αL⌋` | 1191 |
| `T` | `2δ/α` `= 1,6·10⁸·A/δ` | 1799 |
| `y`, `σ`, `η` | `y = δ/(200(e^T+g))`; `σ = y²/(8A)`; `η = y/(4A)` | 1800–1802 |
| radio interior | `64(log L)^27` | 1756 |
| tamaño mínimo de soporte en la brecha | `cutoff A L / 2` | 1840 |
| umbral de coeficiente grande | `τ = e^{−δL}` | 1723, 1736 |
| exponente de `\|D\|, \|E\|` | `v = u+1` | 1274, 1907 |

**Fijas**

- Decaimiento de núcleos: `a = 97/100`, `b = 1/16` (561, 605); la hipótesis pide `(a³)^l·b` (292).
- Arco: `1/64` por arriba (677), `1/4` por abajo (685); brecha `(4/5)^s` (949).
- Aridades: `|H| ≤ 3`, `|T| ≤ 2` (632); `p_j ∈ [1/4, 3/4]`; `s ≥ 12` (1867); cociente de fila `≤ 8` (507).
- `Parameters`: `K = M = e^{δL/50}`, pérdida `e^{−δL/2}`, `M₀ = e^{δL/100}`, `ε = e^{−R}` (1840–1842).
- Presupuesto (1123–1130): `δ ≤ ξ/100`, `gδ ≤ ξ/100`, `12A+2ξ ≤ uξ`, soportes hasta `10r`, `δL/1000`.
- Espectro: `e^{3ξL/100}` (1220); descriptores `e^{ξL/8}` (1245, 1258).

## 4. Los once `∀ᶠ`

Todos son en `L → ∞`. Las alturas en `n` no las rehice: están en los informes 22 y 23.

| Línea | Lema | Condición | Qué pide |
|---|---|---|---|
| 653 | `total_uniform` | `∀ R ≥ 64(log L)^27`, `Total A δ B L R g v N` | `L ≥ 4` y cinco lemas de Part008: `prior_window`, `integrated_uniform`, `restoration_uniform`, `tail_uniform`, `row_uniform` |
| 1164 | `linear_exp` | `BL ≤ e^{ξL/100}` | `e^x/x ≥ 100B/ξ` con `x = ξL/100 > 0` |
| 1176 | `eventually_poly` | `e(2AL+1)^u + 1 ≤ L^{u+1}` | `L ≥ max(1, e(2A+1)^u + 1)` |
| 1191 | `choose_budget` | `Budget A ξ δ L g u ⌊αL⌋` | `L ≥ max(1, 2/α)`, más 1164 con `B = 2A+1` y 1176 |
| 1760 | `dominates_log` | `C(log L)^p ≤ σL` | `log_power p (C/σ)` (008:884) |
| 1767 | `half_cutoff` | `C(log L)^p ≤ ⌊cutoff/2⌋` | `cutoff_large` con `2C+2` (008:891) y `log L ≥ 1` |
| 1776 | `gap_window` | `20 ≤ δL`; `2(R₀+1) ≤ δL`; `R₀ ≤ σL`; `20(R₀+1) ≤ ⌊cutoff/2⌋`; `L^u ≤ e^{⌊cutoff/2⌋/10}`, con `R₀ = 64(log L)^27` | 1760 con `(130, δ)` y `(64, σ)`; 1767 con `(1300, 27)` y `(10u, 1)`; `log L ≥ 1`; `L > 0` |
| 1834 | `parameter_window` | `R₀ ≤ σL` y `Parameters`, para todo `J, ξ, m, u, d, b, h` con las hipótesis del lema | 1776 y `tilt_window` con `η` (008:1032) |
| 1890 | `uniform` | `Ready A δ α B W η₀ L g v N` | `sender_range`, `demand_range`, `counts` (Part008), 1834 y 653 |
| 1902 | `choose`, primera parte | `Budget … ⌊αL⌋` | 1191 |
| 1904 | `choose`, segunda parte | `Ready … g (u+1) N`, con `W, η₀` que dependen de `g` | 1890 |

## 5. De qué depende y quién lo usa

**Depende de.** Importa sólo Part008 (línea 1), y por él lo anterior:

- **000:** `Pattern`, `Code`, `code`, `fiber_card`, `kernel_bound`, `restore`, `missing_loss`. **001:** `leading_cond`, `prior`, `norm_b_*`, `norm_c_small`.
- **003:** `raw`, `tol`, `senders`. **005:** `holder`, `large`, `card_large`, `mass_union`, `mass_tail`, `mass_inter`, `resample`, `reconstruction`.
- **006:** `op`, `op.mixture`, `loss_bound`, `ratios`, `positive_control`. **008:** `cutoff`, `tilt_window`, `counts`, `radiusX`, `radiusY` y los `*_uniform`.

**Quién lo usa** (`grep` en Part000–036; los tres primeros son los que tomo como principales):

| Lema | Uso |
|---|---|
| `ScaleCB.choose` | 014:1541, dentro de `Post.parameters`. Es la única llamada. |
| `Fourier.numerator` | 010:460; de ahí llega a `Ready.numerator` (010:1379), que usa 013:1010. |
| `Spectrum.marked_bounds` | 012:1298 y 012:1305. |
| `regular_cost`, `marked_cost` | 012:1468 y 012:1487. |
| `all_local`, `all_global` | 012:1543 y 012:1544. |
| `family_bound`; `pivot_poly`, `pivot_exp` | 013:835 y 849; 012:1223 y 451. |
| `Arc.Parameters`, `generating_bound`, `inner` | 010:1336, 1226 y 626. |
| `moment_exposed`, `characteristic_lip` | 012:634 y 672. |
| `controlled_of_kept`, `retained_unique` | 010:396 y 1193. |

`choose_sparse` sólo se usa en 1192: el de 014:16 es otro lema con el mismo nombre.

## 6. Dónde se pierde

No hay factoriales. El único binomial es `C(k,u)`, acotado por `k^u` (1324).

1. **`e^{−d} ≤ 1/d` (1150).** Hace `1/α` cuadrático en `1/δ` y `T = 1,6·10⁸·A/δ`. Sola es polinomial; la pérdida grande es la siguiente.
2. **`e^T` (1800).** `choose_width` exponencia ese `T`: `1/η` y `1/σ` quedan exponenciales en `A/δ`. `η` va a `tilt_window` (1845).
   Es la mayor pérdida que se origina en este archivo.
3. **`|D|^n` con `|D| ≤ L^{u+1}` (365, 560).** Vale `e^{(u+1)·s·log L}`. `pattern_uniform` (008:1339) lo paga con `log L ≥ max(400(u+1)/δ, 1)`.
4. **`(5√s)^k` (638).** Con `k ≤ 2AL` llega a `e^{AL·log s + O(AL)}`. Lo paga `radiusY`, que es una potencia `n ≈ s`: obliga a un
   radio y un decaimiento de orden `(log L)^27`. El 64 del radio cancela el `1/64` del arco (677).
5. **`e(2A+1)^u` (1178), con `u ≈ 12A/ξ`.** Exponencial en `A/ξ`, como umbral sobre `L`.
6. **`g` y `m`.** `δ = ξ/(100(m+1))` (1136) pierde un factor `m+1`; `y` pierde `1/(e^T+g)` (1800).
7. **`cutoff = ⌊AL/(10·log(AL)^325)⌋` (008:881).** Se hereda: la brecha pide sólo `20(R₀+1) ≤ ⌊cutoff/2⌋` (1778).

## 7. Tres cambios baratos

**Punto de partida.** El cambio que baja la altura ya está hecho: el testigo `d = log(1+4000A/δ)` del informe 02
(gate 15) deja `e^T = (1+4000A/δ)^40000`. Los tres que siguen se suman a ése. **Ninguno cambia la altura**; el gate 15
ya recomienda no gastar esfuerzo en el grado 40000. Sirven si se quiere una constante explícita.

1. **`10r → 2r` en `Budget.sparse` (1128): el grado baja de 40000 a 8000.**
   `sparse` sólo se consume por `short_count`, y sus tres usos piden soportes de tamaño `≤ 2r` (1696) o `≤ r` (1853, 010:1425).
   - PROBADO (Lean, `sparse2`): para todo `A, δ > 0` hay `α > 0` con `exp(2δ/α) = (1+4000A/δ)^8000` y la cota con `2⌊αL⌋d`, para todo `L ≥ 0`.
   - PROBADO (Lean, `supports2`): con esa hipótesis sigue `|F| ≤ e^{δL/1000}` si los miembros de `F` tienen tamaño `≤ 2r`.
2. **`u` en 1125 y 1193: de `(12A+2ξ)/ξ` a `(6A+ξ)/(0,84ξ)`, un factor 0,595.**
   `pivot_cost` (1295) da `e^{−0,51ξL}` donde la cuenta permite `e^{−0,85ξL}`. `u` entra lineal en el umbral de §6.3 y como
   exponente en §6.5.
   - PROBADO (Lean, `global2`): la conclusión de `global_cost` (1313) vale igual con `6A+ξ ≤ 0,84·uξ`.
3. **`δ` en 1136: de `ξ/(100(m+1))` a `min(ξ/100, ξ/(25(m+1)))`, hasta 4 veces mayor.**
   Con `mδ ≤ ξ/25`, el espectro queda en `e^{6ξL/100}` y no en `e^{3ξL/100}`. Los descriptores suman `(12/100 + 10⁻⁵)ξL` y
   `(6/100 + 3·10⁻⁵)ξL`, los dos por debajo de `ξL/8`. Como `1/δ` está en la base de `e^T`, el factor 4 pesa con todo el grado.
   - PARCIAL: es cuenta en papel sobre 1216, 1241 y 1253. Falta cambiar esos tres enunciados, `Budget.moment` y `H_size`.

## Qué queda probado

Sólo los tres lemas de Lean de §7 (`sparse2`, `supports2`, `global2`): compilan contra Part009 ya compilado, con `propext`,
`Classical.choice` y `Quot.sound`, en 6 segundos. El resto es lectura.

## Qué no

- Los cambios de §7 no están puestos en el proyecto: nadie recompiló Part009–036 con ellos.
- No verifiqué las alturas en `n` ni leí las pruebas de los `*_uniform` más allá de lo citado.
- Nada de esto es una tasa para `F(n)`.

## Primer paso que falta

Llevar el cambio 3 a Lean. Los cambios 1 y 2 ya tienen sus lemas, pero modifican campos de `Budget`.

## Siguiente paso concreto

Si se busca una constante explícita, aplicar los tres cambios juntos sobre `Tres.lean` (informe 38). Si se busca bajar la
altura, este archivo ya no tiene un cambio barato que yo vea: el término que queda es `|D|^n` (§6.3), y el informe 39 (sin
gate) dice que no se saca cambiando sólo `senders` ni `senders` y el 27.

## Anexo: Lean

Se corrió por entrada estándar desde `~/howe82`: `lake env lean --stdin`, rc 0.

```lean
import Conjectures.Erdos.P82.Part009
open Real Finset
namespace M139
theorem sparse2 {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) :
    ∃ α : ℝ, 0 < α ∧ exp (2*δ/α) = (1 + 4000*A/δ)^(8000:ℕ) ∧ ∀ L : ℝ, 0 ≤ L →
      ∃ d : ℝ, 0 ≤ d ∧ 2 * A * L * exp (-d) + 2 * (⌊α * L⌋₊ : ℝ) * d ≤ δ * L / 1000 := by
  have hq : 0 < 4000*A/δ := by positivity
  have hp : 0 < 1 + 4000*A/δ := by linarith
  set d := log (1 + 4000*A/δ) with hd'
  have hd : 0 < d := log_pos (by linarith)
  refine ⟨δ/(4000*d), by positivity, ?_, fun L hL => ⟨d, hd.le, ?_⟩⟩
  · have h : 2*δ/(δ/(4000*d)) = ((8000:ℕ):ℝ) * d := by push_cast; field_simp; ring
    rw [h, exp_nat_mul, hd', exp_log hp]
  · have he : exp (-d) ≤ δ/(4000*A) := by
      rw [exp_neg, hd', exp_log hp, inv_le_comm₀ hp (by positivity), inv_div]
      linarith
    have hf : (⌊δ/(4000*d) * L⌋₊ : ℝ) ≤ δ/(4000*d) * L := Nat.floor_le (by positivity)
    calc
      _ ≤ 2*A*L*(δ/(4000*A)) + 2*(δ/(4000*d)*L)*d := by gcongr
      _ = δ*L/1000 := by field_simp; ring
theorem supports2 {J : Type*} [Fintype J] [DecidableEq J] {A δ L : ℝ} {r : ℕ}
    (F : Finset (Finset J)) (hF : ∀ s ∈ F, s.card ≤ 2 * r)
    (hk : (Fintype.card J : ℝ) ≤ 2 * A * L)
    (hs : ∃ d : ℝ, 0 ≤ d ∧ 2 * A * L * exp (-d) + 2 * r * d ≤ δ * L / 1000) :
    (F.card : ℝ) ≤ exp (δ * L / 1000) := by
  obtain ⟨d, hd, h⟩ := hs
  have hb := Bounty.Regular82.Spectrum.support_count F (2 * r) hF (exp_pos (-d)).le (exp_le_one_iff.mpr (by linarith))
  refine le_of_mul_le_mul_right (hb.trans ?_) (pow_pos (exp_pos _) _)
  refine (pow_le_pow_left₀ (by positivity) (add_one_le_exp _) _).trans ?_
  rw [← exp_nat_mul, ← exp_nat_mul, ← exp_add, exp_le_exp]
  push_cast
  linarith only [h, mul_le_mul_of_nonneg_right hk (exp_pos (-d)).le]
theorem pivot2 {ξ δ L R n : ℝ} (hn : n ≤ exp (ξ * L / 8)) (hR : 0 ≤ R)
    (hr : R ≤ exp (-(ξ * L))) (hd : δ ≤ ξ / 100) (hξ : 0 ≤ ξ) (hL : 0 ≤ L) :
    n * (R / exp (-(δ * L)) ^ 2) ≤ exp (-(85/100) * (ξ * L)) := by
  refine (mul_le_mul hn (div_le_div_of_nonneg_right hr (by positivity))
    (by positivity) (exp_pos _).le).trans ?_
  rw [← exp_nat_mul, ← exp_sub, ← exp_add, exp_le_exp]
  push_cast
  linarith only [mul_le_mul_of_nonneg_right hd hL, mul_nonneg hξ hL]
theorem global2 {A ξ δ L R d n : ℝ} {u k : ℕ} (hn0 : 0 ≤ n) (hn : n ≤ exp (ξ * L / 8))
    (hR : 0 ≤ R) (hr : R ≤ exp (-(2 * ξ * L))) (hden : d ≤ ξ * L)
    (hd : δ ≤ ξ / 100) (hξ : 0 ≤ ξ) (hL : 0 ≤ L)
    (hk : (k : ℝ) ≤ exp (ξ * L / 100)) (hu : 6 * A + ξ ≤ 84/100 * (u * ξ)) :
    (k.choose u : ℝ) * (n * ((exp d * R) / exp (-(δ * L)) ^ 2)) ^ u ≤
      exp (-6 * (A * L) - ξ * L) := by
  have hr' : exp d * R ≤ exp (-(ξ * L)) := by
    refine (mul_le_mul_of_nonneg_left hr (exp_pos _).le).trans ?_
    rw [← exp_add, exp_le_exp]
    linarith only [hden]
  have hp := pivot2 hn (by positivity) hr' hd hξ hL
  have hc : (k.choose u : ℝ) ≤ (k : ℝ)^u := by exact_mod_cast Nat.choose_le_pow k u
  refine (mul_le_mul_of_nonneg_right hc (by positivity)).trans ?_
  rw [← mul_pow]
  refine (pow_le_pow_left₀ (by positivity)
    (mul_le_mul hk hp (by positivity) (exp_pos _).le) _).trans ?_
  rw [← exp_add, ← exp_nat_mul, exp_le_exp]
  linarith only [mul_le_mul_of_nonneg_right hu hL]
end M139
```

ESTADO: PARCIAL, mapa de lectura: leí los 103 teoremas del archivo y describo 20 entradas principales; tres lemas de mejora compilan, sin gate y sin cambiar la altura.
