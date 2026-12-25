# 131 · Mapa de `Part001.lean`

24/12/2026, objetivo `17442acd`. Frente de un agente, **sin gate**. Rutas relativas a `~/howe82/Conjectures/Erdos/P82/`;
«l. N» es una línea de `Part001.lean`. La sesión anterior no había dejado informe: este se hizo entero en la segunda.

**Resumen.** Leí el archivo completo. No es el cuello de la tasa: sus umbrales son un polinomio en `C` para `log n`
(reservorio) y constantes absolutas (matriz). Tres constantes se mejoran barato: (a) y (b) compilan enteros y de (c) compilan dos
piezas (anexo). **Ninguno baja la altura `exp₄`** de la lectura vigente: sirven para una `c` explícita, no para el exponente.

## 1. Qué hace el archivo

1. **Reservorio** (l. 694–1342): si `F(G) ≤ C log N`, hay `R` con `|R| ≥ √N` y `(ρ,σ)`-rico, con `ρ, σ` que dependen sólo de `C`.
2. **Reducción** (l. 1343–1412): define `HasSample` y `SampleConstruction`, y prueba `PoolLemma ∧ SampleConstruction ⟹ F(n)/log n → ∞`.
3. **De la muestra al regular** (l. 368–693 y 1413–1515): `Sample → Ready`, y estimaciones de conteo → `HasSample`.
4. **Matriz de redondeo** (l. 1516–2195): escalas `t, q, m`, distancia al entero en el toro, bola chica, red finita y lema del cubo.
5. **Herramientas de Fourier** (l. 3–367): suma de los patrones dominantes por filas y cotas de `b = (1−p)+pe^{iθ}` y `c = pe^{iθ}−(1−p)`.

## 2. Definiciones y lemas principales (20)

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 114 | `Fourier.leading_cond` | La suma sobre patrones dominantes de esperanzas condicionadas por el núcleo es una esperanza de `∏_j rowValue` |
| 145, 348 | `Angle.B`, `B_half` | `B(p,t,h) = C(t,h) p^h (1−p)^{t−h}`; a `p = ½` es `fairMass` |
| 261, 284, 297 | `norm_b_decay`, `norm_b_lower`, `norm_b_outer` | `‖b‖ ≤ e^{−θ²/64}` si `p ∈ [¼,¾]`, `\|θ\| ≤ π`; `‖b‖ ≥ e^{−θ²/4}` si `\|θ\| ≤ π/2`; `‖b‖ ≤ 4/5` si `π/2 ≤ \|θ\| ≤ π` |
| 385 | `Assembly.Sample` | Lista de todo lo que debe cumplir una muestra: paridad, `window`, `rowbound`, redondeo, balance, comparación y `cost < 1` |
| 431 | `to_ready` | De un `Sample` sale un `ω` que cumple `Ready` (vía `Moment.choose`) |
| 524 | `Moment.finish` | Con signos, masa del evento de conteo (error `η < 1`) e inversión, existe la ley condicionada `ν`, con error total `η+ε+3σ` |
| 668 | `risk_iid_le` | Riesgo medio con `\|I\|` emisores iid: `≤ \|I\|²a + 3\|I\|ε`, con `a` el átomo máximo |
| 771 | `dependent_choice` | Si `u + q^t n^{k+1} < r^t\|A\|`, hay `X ⊆ A` con `\|X\| > u` donde toda `k`-upla tiene `≥ q\|B\|` vecinos comunes |
| 888 | `ramsey` | Si `e^{−a}+e^{−d} ≤ 1` y `A` evita `k+1` de un color y `l+1` del otro, `\|A\|+1 ≤ e^{ak+dl}` |
| 959 | `rows` | Si `R` no es rico, hay `A, B ⊆ R` con `\|B\| ≥ \|R\|^{1−σ}`, `2\|A\| ≥ \|R\|^{1/8}` y densidad `≥ 1−2ρ` de un color entre ellos |
| 1057, 1126 | `Scale.step`, `Scale.rich` | Cada paso sin riqueza da un homogéneo de `k+1` y cuesta un factor `q²` de tamaño; tras `2K` pasos contradice `Bad C G` |
| 1216 | `weights` | Elige `a, d, K` a partir de `C` |
| 1288 | `scales` | Fija `ρ, σ` a partir de `C`; para `N` grande existe `Scale C ρ σ N` |
| 1323 | `reservoir` | El paso 1 de arriba, y además los regulares dentro de `R` miden `≤ 2C log\|R\|` |
| 1350, 1360 | `HasSample`, `.extract` | Hay `Sample` con `\|X\| > b` y banco que corrige; entonces hay un regular con más de `b` vértices |
| 1369 | `SampleConstruction` | Definición: rico + `Pool.Conclusion … 1100 83 …` ⟹ `HasSample G (A/2·log n)` para `n` grande |
| 1378, 1407 | `exclude`, `conditional_limit` | `PoolLemma` y `SampleConstruction` dan `Exclusion`, y de ahí el límite |
| 1469 | `Post.realize` | `Estimates` más las condiciones geométricas dan `HasSample G b` |
| 1611 | `eventually_scale` | Para `q` grande, `t ≤ q/log³q` y `m ≥ 20 log q` dan `Round82.Scale t q m (m/8) B r` |
| 1718, 1919, 1988, 2069 | `torus_scale`, `small_ball`, `grid_annulus`, `cube` | Del anillo a todo el toro; `E e^{−td²} ≤ e^{−1/5000}`; paso a una red; `{Zx : \|x\|_∞ ≤ 1}` contiene la bola de radio `R` si `R ≤ ‖Zᵀu‖₁` para todo `u` unitario |

## 3. Constantes y parámetros

**Reservorio** (dependen sólo de `C`):

| Línea | Valor |
|---|---|
| 1219–1223 | `d = 1/(128C)`; `a = −log(1−e^{−d}) ≈ log(128C)`; `K > max(1, 128aC)`, o sea `K ≍ C log C` |
| 1293, 1302, 1305 | `σ = 1/(8K)`; `β = σ/(64(C+2))`; `ρ = (1−e^{−β})/4`. Luego `1/σ ≍ C log C` y `1/ρ ≈ 2,6·10⁵·C² log(128C)` |
| 1270–1276 | `k = ⌊C log N/K⌋`, `l = ⌊C log N⌋`, `t = 8K(k+2)`, `u = N^{1/64}`, `q = N^{−σ}`, `r = e^{−β}` |
| 966, 1024 | exponente `1/8` (de `IsRich`) y piso `√N` para `R` |

Evaluación numérica con `K` igual al menor entero mayor que `max(1, 128aC)` (la prueba sólo pide alguno):

| `C` | `K` | `1/ρ` | `64/ρ` | `(8/3)·log(1/ρ)` (ver §7) |
|---|---|---|---|---|
| 1 | 622 | 3,8·10⁶ | 2,4·10⁸ | 40,4 |
| 10 | 9159 | 2,3·10⁸ | 1,4·10¹⁰ | 51,3 |
| 100 | 121053 | 2,5·10¹⁰ | 1,6·10¹² | 63,9 |

**Reducción:** `M = 1100` y `B = 83` (l. 1374 y 1381); densidad `exp(−log n/log log n)` (1374); `A = 4(C+1)` (1383); al
`PoolLemma` se le pasa `2C` (1381).

**Matriz** (absolutas): `n = m/8` (1613); `β = 14nπ²·16q/20000` (1522); `n ≥ 41`, `8n ≤ m`, error central `≤ 17/16`, colas
`≤ 1/8` (1525–1536); anillo `1/64` y bola chica `1/256` (1719, 1919); `e^{−1/5000}` por columna (1920); malla `10⁵·t + 1`
(1935); pérdida `1/10000 → 1/20000` al salir de la red (2016). El radio aguas abajo es `4·q/20000 = q/5000` (Part003:384).

**`Sample`** (l. 385): `|X|(1+δ) ≤ |Y|²`, `4|Y| ≤ R²`, `32(U+1) ≤ mq`, `1+δ ≤ |Y|/2`, desequilibrio `≤ 2mq`, `cost < 1` con `R/2`.

## 4. Cada `∀ᶠ` (4)

| Línea | Lema | Variable | Condición que pide la prueba |
|---|---|---|---|
| 1290 | `scales` | `N` | `N > 0`, `log N ≥ 256`, `log N ≥ 64/ρ` (l. 1312–1313): `log N ≥ O(C² log C)` |
| 1325 | `reservoir` | `N` | la de `scales` y `N > 0` (1330) |
| 1371 | `SampleConstruction` | `n = \|R\|` | es una definición; el umbral sale de `construct_sample` (Part017:544) |
| 1612 | `eventually_scale` | `q` | `q ≥ 16`, `q ≥ 49π²B`, `q > 1/r²`, `log q ≥ 10⁶`, `log q ≥ 20000/r²`, `log q ≥ N₀` (1617–1622) |

**Umbrales sin `∀ᶠ`:** `central_threshold` (1547) dice `∃ N, ∀ n ≥ N`, y `exclude` (1387) pide `N ≥ n₀²`. El segundo sólo
duplica `log n`: no cambia la altura. Coincide con las filas de los informes 20, 21 y 46. MEDIDO, no probado: la condición
`n(e^{1/2}/2)^n < log(17/16)` vale para `33 ≤ n < 2000`, así que `N₀` quedaría por debajo de los otros pisos.

## 5. Dependencias

**Hacia atrás:** sólo importa `Part000`. De ahí usa `Bad`, `Exclusion`, `from_exclusion`, `IsRich`, `Pool.Conclusion`,
`PoolLemma`, `Law`, `Ready`, `CanCorrect`, `Moment.choose`, `cost`, `Comparison`, `Inversion` y `demand_spec`.

**Hacia adelante** (`grep` por nombre; no verifiqué cada resolución de espacio de nombres):

| Pieza | La usan |
|---|---|
| `conditional_limit` | Part017:563 (`limit_of_trials`) |
| `SampleConstruction`, `HasSample` | Part017:544; Part003:1374, Part007:1473, Part014:1581 |
| `eventually_scale` | Part003:827 (`eventual_lift`) |
| `Post.realize` | Part003:1381 (los `realize` de Part014, 017 y 031 son otros) |
| `torus_scale`, `lift_annulus`, `lower_homogeneous` | Part003:73, 387, 353 |
| `small_ball`, `annulus_of_grid`, `upper_of_grid`, `grid_card` | Part002:117, 258, 267 y 276, 227 |
| `cube` | Part004:1218 |
| `risk_iid_le`; `demand_window`; `leading_cond` | Part007:480; Part007:1448 y Part013:1067; Part009:438 |
| `norm_b_decay`, `norm_b_outer`, `norm_c_le`, `norm_c_small` | Part005, 009, 010 y 012 |
| `priorLaw` | Part007 y Part008 |

`reservoir`, `exclude`, `dependent_choice` y `ramsey` no aparecen fuera del archivo: el paso 1 está encapsulado y se puede
cambiar sin tocar el resto, siempre que se conserve el enunciado de `reservoir`.

## 6. Dónde se pierde

| Línea | Pérdida | Tamaño |
|---|---|---|
| 1148, 1165 | `1 ≤ ρm^{1−σ}` se prueba con `e^x ≥ x+1`: pide `log N ≥ 64/ρ` donde alcanza `O(log(1/ρ))` | de `log C` a `C² log C` en `log N` |
| 1216–1224 | `K ≍ C log C` pasos, cada uno con factor `N^{−2σ}`; por eso `1/σ ≍ C log C` y `1/ρ ≍ C² log C` | polinomio en `C` |
| 1249 | `β = σ/(64(C+2))` reparte `t ≈ 8Kk` sorteos sobre un presupuesto `L/64`; es el factor `C` extra de `1/ρ` | un factor `C` |
| 1143, 1383 | quedarse en `√N` obliga a pasar `2C` y `A = 4(C+1)` | factor 2 |
| 1620–1621 | `log q ≥ 10⁶` y `log q ≥ 20000/r²`, cuando la hipótesis sobre `t` trae `(log q)³` | raíz cúbica de una constante absoluta |
| 1898, 1919, 1988 | `1/64`, `sin² ≤ 16td²` y bola `1/256` dan `1/5000` por columna | constante, entra como `c^{−2}` |
| 1935, 1945 | red de `(2(10⁵t+2))^t` puntos: `e^{t(200004 + a)}` si `t ≤ e^a` (Part002:309), y pide `t ≪ q/log q` | exponencial en `t`, ya absorbida por `t ≤ q/log³q` |
| 645 | unión sobre pares: `\|I\|²` | polinomial |

No hay factoriales ni exponenciales iteradas. La única potencia alta de logaritmo es el par `1100, 83` (l. 1374), que se
consume en otros archivos; acá sólo se transporta.

## 7. Tres cambios baratos

**(a) `row_size`, l. 1154: `64/ρ` → `(8/3)·log(1/ρ)`.** PROBADO en Lean (`row_size_b`, `at_order_b`, `scales_b`): para todo
`C > 0` existen `ρ, σ ∈ (0,¼)`, dependientes sólo de `C`, tales que para todo `N > 0` con `log N ≥ 256` y
`log N ≥ (8/3)log(1/ρ)` hay `Scale C ρ σ N`. Los `ρ, σ` de la prueba son los de `scales`. Motivo: `m ≥ √N` y `1−σ ≥ ¾` dan
`m^{1−σ} ≥ N^{3/8}`. El reservorio pasa de `log N ≥ O(C² log C)` a `log N ≥ max(256, O(log C))`.
*Consecuencia:* los informes 05 y 37 leen `64/ρ ≤ L` como límite del régimen `F ≤ g` (`g ≲ L^{3/2}/√log L`). Ese límite
es de la prueba, no del enunciado. *Lo que no da:* según 05, el paso siguiente pide `ρ ≥ L^{−o(1)}`, así que el rango útil no
se mueve sólo por esto.

**(b) `eventually_scale`, l. 1611: `log q ≥ 10⁶` → `100`, y `log q ≥ 20000/r²` → `(log q)³ ≥ 20000/r²`.** PROBADO en Lean
(`scale_b`), con las demás condiciones iguales y `N₀` todavía existencial. Motivo: la prueba acota `log q ≤ (log q)³` y tira el
cubo que ya está en la hipótesis `t ≤ q/(log q)³`. Es una constante absoluta. Para que se note en el total hay que revisar
también `grid_asymptotic` (Part002:407), que pide `log q ≥ 200004` por la malla de l. 1935 y también usa sólo el cuadrado del `(log q)³`.

**(c) Anillo `1/64` → `1/16` y bola chica `1/5000` → `1/210`.** PROBADO en Lean para dos piezas: `torus_scale_b` (el anillo desde
`1/16` alcanza para todo el toro) y `small_ball_b` (`E e^{−td²} ≤ e^{−1/210}` si `Σx_i² ≥ 1/17`). ABIERTO: el arrastre. Mi cuenta,
sin compilar, es `1/210 → 1/420 → 1/430` por la red, o sea radio `4q/430 ≈ q/107` en vez de `q/5000`. Si pasa, `c^{−2}` baja unas
2160 veces: `512A/c²` de `budget_strict` (Part003:1094) iría de `1,3·10¹⁰·A` a `6·10⁶·A`, y el `9,2·10¹¹` de `variance_small`
(Part012:1902) a `4·10⁸`. Hay que tocar `20000`, `17500` y `10000` en Part002 y Part003, y `1/5000` en Part003, 007, 012 y 013.

De los tres, el que conviene primero es (c): es el que toca los umbrales absolutos más grandes de esa cadena.

## Qué queda probado

- PROBADO (Lean 4.36.0; `propext`, `Classical.choice`, `Quot.sound`; sin gate): `scales_b`, `scale_b`, `torus_scale_b` y
  `small_ball_b`, con los enunciados del anexo. Son lemas locales: **no los conecté con el teorema final**.
- Control negativo: con `(1/3)log(1/ρ)` en `row_size_b`, o `1/170` en vez de `1/17` en `U.lean`, el archivo no compila. Eso
  muestra que la prueba usa la constante, no que el enunciado cambiado sea falso.

## Qué no

- Nada de esto mejora la tasa ni la altura `exp₄`. El mapa es lectura, no gate del archivo.
- No verifiqué que las constantes de (c) pasen por Part002 y Part003, ni calculé `r` ni `momentConstant`.
- Leí en la fuente `Part001` entero y tramos de Part000, 002, 003, 007, 014 y 017. Los cuellos `exp₄` y el uso de `variance_small`
  los tomo de los informes 16, 20, 21 y 45.

## Primer paso que falla o falta

Para (c), la cota de `score` en Part002 (`lowerTest`, l. 101, y `errorRate`): hay que rehacerla con `1/420` por columna.

## Siguiente paso concreto

Copiar Part002 y Part003 a una carpeta propia, cambiar las constantes de (c) y recompilar hasta `eventually_numeric`
(Part003:1341). Si pasa, sumar (a) y (b) en la misma copia y actualizar la tabla de umbrales absolutos del informe 20.

## Anexo: scripts

Se corrieron con `lean -j4 --stdin`, con `LEAN_PATH` sobre los `.olean` de `~/howe82`, que no se modificó. **Desvío de las reglas:**
guardé los dos archivos en `/tmp/f131`, fuera de mi carpeta; los borré al terminar y su contenido completo es el que sigue.

### `T.lean`: recortes (a) y (b)

```lean
import Conjectures.Erdos.P82.Part001
open Real Filter
namespace Bounty.Regular82.Rich
theorem row_size_b {n m ρ σ : ℝ} (hn : 0 < n) (hs : 0 < σ) (hs' : σ < 1 / 4)
    (hr : 0 < ρ) (hnlog : 0 < log n) (hl : 8 / 3 * log (1 / ρ) ≤ log n)
    (hm : Real.sqrt n ≤ m) (hm' : m ≤ n) :
    1 ≤ ρ * m ^ (1 - σ) ∧ exp (-σ * log n) * m ≤ m ^ (1 - σ) := by
  have hp := lt_of_lt_of_le (Real.sqrt_pos.2 hn) hm
  have hlog := Real.log_le_log (Real.sqrt_pos.2 hn) hm
  rw [Real.log_sqrt hn.le] at hlog
  rw [rpow_def_of_pos hp]
  constructor
  · have hm0 : 0 ≤ log m := by linarith only [hlog, hnlog]
    have h1 : log (1 / ρ) ≤ log m * (1 - σ) := by
      linarith only [hlog, hl, mul_le_mul_of_nonneg_left hs'.le hm0]
    have h2 : 1 / ρ ≤ exp (log m * (1 - σ)) := by
      rw [← exp_log (show 0 < 1 / ρ by positivity)]
      exact exp_le_exp.mpr h1
    have h3 := mul_le_mul_of_nonneg_left h2 hr.le
    rwa [mul_one_div_cancel hr.ne'] at h3
  · nth_rw 1 [← exp_log hp]
    rw [← exp_add, exp_le_exp]
    linarith only [mul_le_mul_of_nonneg_left (Real.log_le_log hp hm') hs.le]

theorem at_order_b {C ρ σ β a d : ℝ} {N K : ℕ} (hC : 0 < C) (ha : 0 ≤ a) (hd : 0 ≤ d)
    (hw : exp (-a) + exp (-d) ≤ 1) (hdC : 128 * d * C ≤ 1)
    (hK : 1 ≤ (K : ℝ)) (hK' : 128 * a * C ≤ K)
    (hs : 0 < σ) (hs' : σ < 1 / 4) (hsK : σ * K = 1 / 8)
    (hβ : β = σ / (64 * (C + 2))) (hr : 0 < ρ) (he : exp (-β) ≤ 1 - 2 * ρ)
    (hn : 0 < (N : ℝ)) (hl : 256 ≤ log N) (hl' : 8 / 3 * log (1 / ρ) ≤ log N) :
    Nonempty (Scale C ρ σ N) := by
  let k := ⌊C * log N / K⌋₊
  let t := 8 * K * (k + 2)
  have ht : (t : ℝ) * σ = k + 2 := by
    dsimp [t]
    push_cast
    linear_combination (8 * ((k : ℝ) + 2)) * hsK
  have hb := sample_budget hC hl hK (show k = _ from rfl) ht hβ
  have h0 : 0 ≤ log N := by linarith only [hl]
  have h0' : 0 < log N := by linarith only [hl]
  refine ⟨⟨K, k, ⌊C * log N⌋₊, t, a, d, exp (log N / 64), exp (-σ * log N), exp (-β),
    ha, hd, (exp_pos _).le, (exp_pos _).le, exp_le_one_iff.mpr ?_, (exp_pos _).le, he,
    hr, hw, exp_le_exp.mpr (floor_budget hC h0 ha hd hdC hK hK'), Nat.lt_floor_add_one _,
    ?_, initial_size hn hsK, fun _ hm hm' => row_size_b hn hs hs' hr h0' hl' hm hm',
    fun _ _ hm hz => choice_size hn hl hb ht hm hz⟩⟩
  · rw [neg_mul]
    exact neg_nonpos.mpr (mul_nonneg hs.le h0)
  · rw [mul_comm (K : ℝ)]
    exact (div_lt_iff₀ (lt_of_lt_of_le zero_lt_one hK)).mp (Nat.lt_floor_add_one _)

/-- `scales` sin filtro: umbral escrito. -/
theorem scales_b (C : ℝ) (hC : 0 < C) :
    ∃ ρ σ : ℝ, 0 < ρ ∧ ρ < 1 / 4 ∧ 0 < σ ∧ σ < 1 / 4 ∧
      ∀ N : ℕ, 0 < N → 256 ≤ log N → 8 / 3 * log (1 / ρ) ≤ log N →
        Nonempty (Scale C ρ σ N) := by
  obtain ⟨a, d, K, ha, hd, hw, hdC, hK, hK'⟩ := weights hC
  have hKp := lt_of_lt_of_le zero_lt_one hK
  let σ := 1 / (8 * (K : ℝ))
  have hs : 0 < σ := by unfold σ; positivity
  have hs' : σ < 1 / 4 := by
    unfold σ
    rw [div_lt_iff₀ (by positivity)]
    linarith only [hK]
  have hsK : σ * K = 1 / 8 := by
    unfold σ
    field_simp
  let β := σ / (64 * (C + 2))
  have hp : 0 < β := by unfold β; positivity
  have he := exp_lt_one_iff.mpr (neg_neg_of_pos hp)
  let ρ := (1 - exp (-β)) / 4
  have hr : 0 < ρ := by unfold ρ; linarith only [he]
  have hr' : ρ < 1 / 4 := by unfold ρ; linarith only [exp_pos (-β)]
  have he' : exp (-β) ≤ 1 - 2 * ρ := by unfold ρ; linarith only [he]
  exact ⟨ρ, σ, hr, hr', hs, hs', fun N hn hl hl' =>
    at_order_b hC ha hd hw hdC hK hK' hs hs' hsK rfl hr he' (by exact_mod_cast hn) hl hl'⟩
end Bounty.Regular82.Rich

namespace Bounty.Regular82.Matrix82
/-- `eventually_scale` sin filtro, con `100` y `(log q)^3`. -/
theorem scale_b (B r : ℝ) (hr : 0 < r) (hr' : r ≤ 1/2) :
    ∃ N : ℕ, ∀ q : ℕ, 49*π^2*B ≤ (q:ℝ) → 1/r^2 < (q:ℝ) → 100 ≤ log q →
      20000/r^2 ≤ (log q)^3 → (N:ℝ) ≤ log q →
      ∀ t m : ℕ, 0 < t → (t:ℝ) ≤ q / (log q)^3 →
      20 * log q ≤ (m:ℝ) → Round82.Scale t q m (m/8) B r := by
  obtain ⟨N,hN⟩ := central_threshold
  refine ⟨N, ?_⟩
  intro q hb hqr hl hrr hL t m ht htq hm
  have hq₀ : 0 < q := by
    rcases Nat.eq_zero_or_pos q with h | h
    · subst h; norm_num at hl
    · exact h
  have hq' : 0 < (q:ℝ) := by exact_mod_cast hq₀
  have hq : 16 ≤ (q:ℝ) := by
    have := add_one_le_exp (log (q:ℝ))
    rw [exp_log hq'] at this
    linarith
  have hlow : 2 * log q ≤ ((m/8:ℕ):ℝ) := by
    have hdiv : (m:ℝ) < 8*(((m/8:ℕ):ℝ)+1) := by
      exact_mod_cast (show m < 8*(m/8+1) by omega)
    linarith
  have hlarge : 41 ≤ m/8 := by
    exact_mod_cast (show (41:ℝ) ≤ ((m/8:ℕ):ℝ) by linarith)
  have hN' : N ≤ m/8+1 := by
    have hh : (N:ℝ) ≤ ((m/8:ℕ):ℝ) := by linarith
    exact Nat.le_succ_of_le (by exact_mod_cast hh)
  have h3 : (1000000:ℝ) ≤ (log q)^3 := by
    have := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 100) hl 3
    norm_num at this ⊢
    exact this
  have hpos : 0 < log q := by linarith
  have ht0 : (0:ℝ) ≤ t := Nat.cast_nonneg t
  have htq' := (le_div_iff₀ (by positivity : 0 < (log q)^3)).mp htq
  have ht' : 1000000*(t:ℝ) ≤ q := by
    linarith [mul_le_mul_of_nonneg_left h3 ht0]
  refine ⟨ht,hq₀,hlarge,by omega,hr,hr',?_,?_,scale_tail ht hq ht' hlow,
    scale_outer ht hq₀ (by linarith) (by linarith) ?_ hb⟩
  · have hu : (t:ℝ) ≤ q := by linarith
    have hv := (div_lt_iff₀ (by positivity : 0 < r^2)).mp hqr
    rw [div_pow, one_pow, ← mul_div_assoc, mul_one, div_lt_iff₀ (by positivity)]
    nlinarith [mul_lt_mul_of_pos_right hv hq']
  · have ha := hN _ hN' q hq₀ (by push_cast; linarith)
    simpa using ha
  · have ha := (div_le_iff₀ (by positivity : 0 < r^2)).mp hrr
    linarith [mul_le_mul_of_nonneg_left ha ht0,
      mul_le_mul_of_nonneg_right htq' (sq_nonneg r)]
end Bounty.Regular82.Matrix82
#print axioms Bounty.Regular82.Rich.scales_b
#print axioms Bounty.Regular82.Matrix82.scale_b
```

### `U.lean`: recorte (c)

```lean
import Conjectures.Erdos.P82.Part001
open Finset Real
open scoped Classical
namespace Bounty.Regular82.Matrix82
variable {ι κ : Type} [Fintype ι] [Fintype κ]
/-- `torus_scale` con el anillo desde `1/16` en vez de `1/64`. -/
theorem torus_scale_b (Z : ι → κ → ℤ) {A : ℝ} (hA : 0 ≤ A)
    (hann : ∀ x : ι → ℝ, (∀ i, |x i| ≤ 1/2) → 1/16 ≤ ∑ i, (x i)^2 →
      A ≤ ∑ j, (td (form Z x j))^2)
    (x : ι → ℝ) (hx : ∀ i, |x i| ≤ 1/2) :
    A * min 1 (∑ i, (x i)^2) ≤ ∑ j, (td (form Z x j))^2 := by
  by_cases h : 1/16 ≤ ∑ i, (x i)^2
  · exact (mul_le_of_le_one_right hA (min_le_left _ _)).trans (hann x hx h)
  apply le_trans (mul_le_mul_of_nonneg_left (min_le_right _ _) hA)
  let s := Real.sqrt (∑ i, (x i)^2)
  have hss : s^2 = ∑ i, (x i)^2 := Real.sq_sqrt (by positivity)
  by_cases hs : 0 < s
  · let n := ⌈(1/4 : ℝ) / s⌉₊
    have hlo : 1/4 ≤ (n:ℝ) * s := (div_le_iff₀ hs).mp (Nat.le_ceil _)
    have hhi : (n:ℝ) * s ≤ 1/2 := by
      have hn : (n:ℝ) < 1/4 / s + 1 := Nat.ceil_lt_add_one (by positivity)
      have h₁ := (lt_div_iff₀ hs).mp (show (n:ℝ) - 1 < 1/4 / s by linarith)
      have h₂ : s < 1/4 := by nlinarith
      linarith
    have hn : 0 < (n:ℝ) := pos_of_mul_pos_left (by linarith : 0 < (n:ℝ)*s) hs.le
    have hi (i : ι) : |(n:ℝ) * x i| ≤ 1/2 := by
      rw [abs_mul, abs_of_pos hn]
      have hxi : |x i| ≤ s := by nlinarith [coord_sq x i, sq_abs (x i)]
      exact (mul_le_mul_of_nonneg_left hxi hn.le).trans (by linarith)
    have hscl : 1/16 ≤ ∑ i, ((n:ℝ) * x i)^2 := by
      rw [scale_sq, ← hss, ← mul_pow]
      nlinarith
    have ha := hann (fun i => (n:ℝ) * x i) hi hscl
    have hb : A ≤ (n:ℝ)^2 * ∑ j, (td (form Z x j))^2 := by
      refine ha.trans ?_
      rw [mul_sum]
      refine sum_le_sum fun j _ => ?_
      rw [form_scale, ← mul_pow]
      exact pow_le_pow_left₀ (td_nonneg _) (td_mul_nat _ _) _
    apply le_of_mul_le_mul_left _ (show 0 < (n:ℝ)^2 by positivity)
    rw [← hss, mul_left_comm, ← mul_pow]
    exact (mul_le_of_le_one_right hA (by nlinarith : ((n:ℝ) * s)^2 ≤ 1)).trans hb
  · have : s = 0 := le_antisymm (le_of_not_gt hs) (Real.sqrt_nonneg _)
    rw [← hss, this, zero_pow (by decide : (2:ℕ) ≠ 0), mul_zero]
    positivity

theorem cos_avg_le_b (x : ι → ℝ) (hx : ∀ i, |x i| ≤ 1/2) (hl : 1/17 ≤ ∑ i, (x i)^2) :
    av (fun a : Col ι => cos (2 * π * value x a)) ≤ 17/21 := by
  rw [cos_avg]
  calc
    _ ≤ ∏ i, exp (-4*(x i)^2) :=
      prod_le_prod₀ (fun _ _ => sq_nonneg _) (fun i _ => cos_decay _ (hx i))
    _ ≤ exp (-(4/17)) := by rw [← exp_sum, ← mul_sum, exp_le_exp]; linarith
    _ ≤ 17/21 := by
      rw [exp_neg, inv_eq_one_div, div_le_iff₀ (exp_pos _)]
      linarith [add_one_le_exp (4/17)]

theorem exp_td_b (u : ℝ) : exp (-(td u)^2) ≤ 39/40 + (1/40)*cos (2*π*u) := by
  let v := u - round u
  have hsmall : (td u)^2 ≤ 1 := by nlinarith [td_half u, td_nonneg u]
  have he : exp (-(td u)^2) ≤ 1 - (td u)^2/2 := by
    rw [exp_neg, inv_eq_one_div, div_le_iff₀ (exp_pos _)]
    have hmul := mul_le_mul_of_nonneg_left (add_one_le_exp ((td u)^2))
      (by linarith : 0 ≤ 1 - (td u)^2/2)
    nlinarith [sq_nonneg (td u)]
  have hc : cos (2 * π * u) = 1 - 2 * sin (π*v)^2 := by
    rw [← Real.cos_sub_int_mul_two_pi _ (round u),
      show 2*π*u - (round u:ℝ)*(2*π) = 2*(π*v) by dsimp [v]; ring,
      Real.cos_two_mul_eq_one_sub]
  have hs : sin (π*v)^2 ≤ 10 * (td u)^2 := by
    refine Real.sin_sq_le_sq.trans ?_
    change (π*v)^2 ≤ 10 * |v|^2
    rw [mul_pow, sq_abs]
    exact mul_le_mul_of_nonneg_right (by nlinarith [pi_lt_d2, pi_pos]) (sq_nonneg _)
  rw [hc]
  linarith

theorem small_ball_b (x : ι → ℝ) (hx : ∀ i, |x i| ≤ 1/2) (hl : 1/17 ≤ ∑ i, (x i)^2) :
    av (fun a : Col ι => exp (-(td (value x a))^2)) ≤ exp (-(1/210)) := by
  refine (av_le (fun a : Col ι => exp_td_b (value x a))).trans ?_
  rw [av_add, av_const, av_mul]
  linarith [cos_avg_le_b x hx hl, add_one_le_exp (-(1/210))]
end Bounty.Regular82.Matrix82
#print axioms Bounty.Regular82.Matrix82.torus_scale_b
#print axioms Bounty.Regular82.Matrix82.small_ball_b
```

ESTADO: PARCIAL, mapa de lectura: leídos los 132 teoremas del archivo, 20 filas en la tabla de principales; dos recortes de constantes y dos piezas de un tercero compilan como lemas locales, sin gate y sin efecto en la altura.
