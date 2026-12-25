# 141 · Mapa de `Part011.lean`

24/12/2026. Autor: frente 141 (Claude Opus 5.6), un agente, sin subagentes. **Sin gate.**
Fuente: `~/howe82/Conjectures/Erdos/P82/Part011.lean`, leído entero (2260 líneas). `~/howe82` no se editó ni se
recompiló. Las líneas son del archivo original; «P10» = `Part010.lean`, etc. La sesión anterior no dejó archivo: esto
se hizo de cero.

## Resultado en cuatro puntos

- El archivo da **la cota de la función de partición `Z` y el precio de fijar `h` marcas** (`markCost`). Nada de él
  usa una exponencial iterada: su único `∀ᶠ` es `exp₃`, y sólo por `log K ≥ 100/e` con `1/e = 32A/ξ`.
- Esa condición es más fuerte que lo que se usa. Basta `(log K)^{162} ≥ 100/e`. **Compila** (abajo, recorte 1). No
  baja la altura `exp₃`: divide por 162 el exponente de adentro.
- **El umbral absoluto que el informe 24 dejó «sin calcular» es `log K ≥ 4045,7`** (`b = 80`; cuenta numérica).
- **Para la ventana angosta que propone el informe 60**, `Room` no molesta (`room_delta`, **compila**), pero
  `Room.degree` (2224) sí, tal como está probado: pide `R` del orden de `10⁶/δ²`, o sea normas de cruce
  `≤ exp(−10⁶/δ²)`. Hoy la entrada es `exp(−(log L)^{840})`, así que `1/δ` queda polilogarítmico. Es lo primero que
  hay que mirar ahí.

## 1. Qué hace, en cinco líneas

1. Expande el indicador «todos los grados pares» como suma sobre cortes `S ⊔ Sᶜ` de signos `±1` (3–474).
2. Agrupa por tamaños de clase y obtiene series dobles en `(s,u)` con pesos gaussianos `w(n) = exp(−α(n−M)²/M)`.
3. Prueba `F(x) ≥ −exp(−M/(128α))·F(|x|)` con una ecuación con retardo y un promedio Gamma (856–1339).
4. Con eso compara `Z` con su parte par `E`: `½E ≤ Z ≤ 9^m E`, y `Z ≥ 3/8` bajo `Room` (1340–1869).
5. Cobra las marcas, `em(stop T) ≤ markCost·a·Z` (1870–1998), y elige las escalas para que todo dé `≤ 1/8` (1999–2260).

## 2. Definiciones y lemas principales (20)

`m = |I|` es el número de clases. `a` acota la probabilidad de cada prueba.

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 89 | `Parity.count_cuts` | Sumar `f(lengths S, lengths Sᶜ)` sobre los `S` es sumar sobre tamaños `t` con peso `∏ C(n_i,t_i)`. |
| 205 | `even_expansion` | `2^{\|P\|}·1[todos los grados pares] = Σ_S cut(S)`. |
| 240 | `drop_marks` | Sacar `h` marcas cuesta a lo sumo `2^h`, con sus signos metidos en un campo `±1`. |
| 270, 274 | `moment`, `major` | Momento con signo de las respuestas de `u` ante `s`, y su versión con valor absoluto. |
| 338 | `transpose` | El momento con campo 1 es simétrico en `(s,u)`. |
| 444, 453 | `envelope`, `sample_major` | `Σ_t mult(t)·major`; domina el promedio de `poly` para todo campo con `\|φ\| ≤ 1`. |
| 513 | `w_remove_many` | Si `h ≤ n` y `α ≥ 1`: `n^{(h)}·w(n) ≤ price^h·w(n−h)`, con `n^{(h)}` el factorial descendente. |
| 828 | `aggregate` | `em(stop T) ≤ (2·price)^h·(Σ_f a_f)·b`, con `b` la suma de la envolvente. |
| 868, 932 | `g`, `g_deriv` | `g_β(y) = Σ e^{−βj(j−1)/2}y^j/j!` cumple `g'(y) = g(e^{−β}y)`. |
| 1124 | `delay_comparison` | Si `(1−r)A ≤ 1/8`, `r ≥ ½`: `f(y) ≥ −e^{−A/8}h(y)` para todo `y ≥ 0`. |
| 1250 | `F_eq_gamma_integral` | `F(M,α,s,x)` es una integral Gamma de `g_{2α/M}`. |
| 1329 | `F_comparison` | Si `4α ≤ M`: `F(s,x) ≥ −exp(−M/(128α))·F(s,\|x\|)` para todo `s`, `x`. |
| 1433 | `F_le_Fe` | Si `e^{2α/M} ≤ 2`, `x ≥ 0`: la serie entera es `≤ 3` veces su parte par. |
| 1539 | `row_compare` | Por fila, la serie positiva es `≤ 3^m` veces la serie par. |
| 1758 | `A_le_E` | La serie doble positiva `A` es `≤ 9^m·E`, con `E` la parte par en las dos variables. |
| 1786, 1815 | `signed_floor`, `compare` | `E ≤ Z + e^{−M/(128α)}A`; si `e^{−M/(128α)}9^m ≤ ½`, entonces `½E ≤ Z ≤ 9^m E`. |
| 1861 | `Z_lower` | Bajo `Room`, `Z ≥ 3/8` (de `E ≥ e^{−αm/M} ≥ 3/4`, 1835). |
| 1909 | `room_marked` | Bajo `Room`, vale `Marked` con costo `markCost(M,α,m,h)`, para todo `h`. |
| 2045 | `eventually_room` | Para `K` grande y todo `m ∈ [L^{b+2}, 3L^{b+2}]` (aquí `L = log K`) valen `Room` y cuatro holguras. |
| 2143, 2151, 2224 | `Room.collision`, `.tests`, `.degree` | Las tres pérdidas (choques, pruebas locales, grados) son `≤ 1/8` cada una. |

## 3. Constantes y parámetros

**Parámetros elegidos** (2005–2010 y 2045–2050; `L = log K`; el uso final fija `b = 80` y `K = A·log n`, P12:189–196):

| Parámetro | Valor | Con `b = 80` |
|---|---|---|
| `m` (clases) | `[L^{b+2}, 3L^{b+2}]` | `L^{82}` |
| `δ` (ventana) | `L^{−b}` | `L^{−80}` |
| `α` | `10⁶/δ²` | `10⁶L^{160}` |
| `W` (holgura) | `L^{2b+2}` | `L^{162}` |
| `M` | `K/m` | |
| `J ≥ W²` (2050) | `L^{4b+5}` | `L^{325}` |
| `R ≥ 100W` (2050) | `L^{10b+20}` | `L^{820}` |

**Constantes fijas:**
- `price = (M+1)e^{2α}` (484). `2^h` por marcas (689). `markCost = 2·9^m·(2m(M+1)e^{2α})^h` (definida en P10:1667).
- Retardo: `(1−r)A ≤ 1/8` y pendiente 2 (1014), crecimiento `e^{t/2}` (1062), pérdida `e^{−A/8}` (1124). Con
  `β = 2α/M` y `A = M/(16α)` (1321) sale el `128` de 1309 y 1329.
- `C(s+u+1,s)² ≤ 2·C(s+u,s)·C(s+u+2,s)` (1349), luego `4` (1373), `3` (1433), `3^m` (1542), `9^m` (1759).
- `Room`: `log K ≥ 1000` (2006), `10000·W³ ≤ K` (2007).
- Exponentes del cierre: `10W + 6Wh` (2110), `−2W` (2160), `−90W` (2195 y 2211), `−89W` (2229), `18W` (2236 y 2242).

## 4. Los `∀ᶠ`

**Hay uno solo:** línea 2046, `eventually_room {b c e}`, `b > 1`, `c, e > 0`. Condiciones (2053–2055):

| Condición | Umbral | De qué depende |
|---|---|---|
| `K > 0`, `log K ≥ 1000` | absoluto | nada |
| `log K ≥ 100/c` | `200A` | `c = 1/(2A)` (informe 24) |
| `log K ≥ 100/e` | `3200A/ξ` | `e = ξ/(32A)` (informe 24): es la que da `exp₃` |
| `(log K)^{(2b+2)·3} ≤ K/10000`, por `isLittleO` | `log K ≥ 4045,7` si `b = 80` | sólo `b` |

La última fila cierra lo que el informe 24 dejó sin umbral explícito: `x ≥ log 10⁴ + 486·log x` tiene su raíz grande en
`x = 4045,63`, y la diferencia crece para `x > 486`. Es una cuenta numérica con bisección, no un lema de Lean.
En las líneas 1298 y 1335 hay además dos `filter_upwards` de «casi todo punto» de la medida; no son umbrales.

## 5. Dependencias y usos

- **Importa** sólo P10 (línea 1). Definiciones ajenas que usa, por `grep` y lectura de cada definición: P0 (`Pos` 761,
  `deg` 764, `ok` 768, `mass` 777, `Z` 782); P6 (`Tilt.Law` 1164, `term` 1353, `em` 1358); P7 (`w` 666, `B` 669, `F` 672,
  `step` 687, `Test` 1261, `stop` 1270, `Marked` 1274); P10 (`markCost` 1667, `Room` 1671, `rowRemainder` 1773). Los
  lemas auxiliares que cita (`prob_sum`, `independent_series`, `summable_total`…) no los rastreé a su archivo.
- **Lo usa** directamente sólo P12, en cinco piezas:
  - `eventually_room` en P12:18; `Room.collision`, `.tests` y `.degree` en P12:21–22 (`eventually_scales`).
  - `Z_lower` en P12:46 y `room_marked` en P12:47 (`Tilt.qe`).
  - De ahí sigue `eventually_qe` (P12:50) y `eventually_select` (P12:189).
- **Sin usos en P12–P36** (`grep` por nombre): `marked_total` 1914, `ordered_pattern` 1930, `ordered_total` 1954,
  `generating_comparison` 1984. `F_comparison`, `A_le_Z` y `compare` sólo se usan adentro del archivo.
- Los nombres genéricos (`prob`, `base`, `sign`, `cost`, `tests`) aparecen mucho en otros archivos. Los tomé por
  homónimos sin revisar cada caso.

## 6. Dónde se pierde

| Línea | Pérdida | ¿Importa? |
|---|---|---|
| 484, 492 | `e^{2α}` por marca, `α = 10⁶L^{2b}`. Es el peor caso `n ≪ M`; para `n ≈ M` el cociente `w(n)/w(n−1)` es casi 1. | **Es la pérdida principal.** Fija el orden de `J` y de `R`. |
| 1433, 1539, 1758 | `3` por clase y por variable: `9^m`, `m ≤ 3L^{b+2}`. | Obliga a `K ≥ 128·α·m·(m log 9 + log 2)`, o sea `K ≳ L^{4b+4}`. |
| 2007 | `Room` pide `10⁴W³ = 10⁴L^{6b+6}`, más que el `L^{4b+4}` de arriba. | Sólo mueve un umbral absoluto: `log K` de 4045,7 a unos 2565. |
| 2054–2055 | `log K ≥ 100/e` donde se usa `100 ≤ eW`. | Recorte 1. |
| 2109 | Acota `9^m`, `m`, `M` y `e^{2α}` todos por potencias de `e^W`. | De ahí `J ≥ W²`. |
| 1903, 1978 | Unión sobre las `m^h` asignaciones de clase. | No: `h·log m` es menor que `2αh`. |
| 609 | Factorial descendente `∏ (n_i)^{(h_i)}`. | No: lo absorbe `(M+1)^h`. |
| 1329 | `e^{−M/(128α)}`. | Es ganancia; la constante 128 no cambia órdenes. |

No hay exponenciales iteradas ni factoriales sin cancelar. Todo es polinomial en `log K`, salvo `1/e`.

## 7. Tres cambios baratos

**Recorte 1 — `100/e` contra `W` en vez de contra `log K` (2054–2055). PROBADO, compila.** Para todo `b > 1`, `c, e > 0`
y `K > 0` con `log K ≥ 1000`, `10⁴(log K)^{6b+6} ≤ K`, `100/c ≤ (log K)^{2b+2}` y `100/e ≤ (log K)^{2b+2}`, vale la misma
conclusión para todo `m` de la ventana. Con `b = 80`, `log(AL) ≥ 3200A/ξ` pasa a `(3200A/ξ)^{1/162}`.
- Mientras `3200A/ξ ≤ e^{1345}` manda el umbral absoluto 4045,7.
- **No baja `exp₃`**, porque `1/ξ` es exponencial y la raíz sólo divide su exponente. Las otras filas `log L ≥ c/ξ`
  (`ratio_lean`, `tuningA`, `countWords_le`; informe 64) quedan igual y siguen mandando.

**Recorte 2 — bajar `R` y `J` (2050).**
- `R`: `Room.degree` sólo pide `R ≥ 100W`, y `100·x^{2b+2} ≤ x^{2b+3}` para `x ≥ 100` (**PROBADO, compila**). Alcanza
  `R = L^{163}` en vez de `L^{820}`. Afloja la hipótesis de norma de cruce (P12:127, el 840). El productor da hoy
  `exp(−(log L)^{1098})`, así que sólo sirve si alguien quiere bajar ese 1098.
- `J`: **PARCIAL** (cuenta a mano y control numérico, sin compilar). `tests` necesita
  `eJ ≥ 2α + d + log(2m(M+1))` más holgura, y eso da `J ≈ L^{2b+5} = L^{165}` si `L⁵ ≥ C/e`. Subiría
  `cutoff = K/(10·log^{325})` (P8:881) a `K/log^{165}`. No busqué a fondo si alguna altura depende de ese exponente; las filas que vi, no.

**Recorte 3 — la ventana angosta del informe 60, vista desde acá.** Es el único de los tres que apunta a `exp₄`.
- `Room` la acepta. **PROBADO, compila** (`room_delta`): para `0 < δ ≤ 1`, `4/δ ≤ m ≤ 10⁶/δ²`, `log K ≤ 10⁶/δ²` y
  `10⁴(10⁶/δ²)³ ≤ K`, vale `Room K (K/m) (10⁶/δ²) δ (10⁶/δ²) m`. Admite `δ = exp(−(log K)^c)`, `c < 1`, para `K` grande
  según `c`.
- Contesta parte de su pregunta abierta: el número de clases es una **elección** (P12:80 `choose_count` y P12:116 `eventually_class_count`), hoy
  `L^{82}`, y puede ser `≈ 4/δ`. No está forzado a ser `K/polylog`.
- **Primer choque:** `degree` (2224) paga `markCost(1) ∋ e^{2α}` contra `e^{−2R}`. Tal como está probado exige `R ≥ α`
  salvo términos menores, o sea `R ≥ 10⁶/δ²`. Con `R` polilogarítmico, `1/δ` también lo es, y por el Lema O del
  informe 60 `tilt_window` queda en `exp₄`. `tests` pide además `J ≥ 2·10⁶/(eδ²)`, y `cutoff ≤ K/J` baja con él.
- Entonces hace falta una de dos cosas: normas de cruce mucho más chicas que `exp(−polylog)`, o sacar `e^{2α}` de
  `price`, por ejemplo tratando aparte las clases con `n_i ≪ M`. **ABIERTO**; no probé ninguna.

## Qué queda probado

Los tres lemas de abajo compilan (Lean 4.36.0, sólo `propext`, `Classical.choice`, `Quot.sound`), contra los `.olean`
de `~/howe82`. Son lemas locales: **no** se enchufaron a P12 ni al teorema final.

```lean
import Conjectures.Erdos.P82.Part011
open Real Filter
namespace Bounty.Regular82.Series
/-- recorte 1: 100/c y 100/e contra (log K)^(2b+2), no contra log K -/
theorem eventually_room' {b c e : ℝ} (hb : 1 < b) (hc : 0 < c) (he : 0 < e) {K : ℝ}
    (hK : 0 < K) (hL : 1000 ≤ log K)
    (hc' : 100/c ≤ (log K)^(2*b+2)) (he' : 100/e ≤ (log K)^(2*b+2))
    (hbig : 10000 * ((log K)^(2*b+2))^3 ≤ K) (m : ℕ)
    (hm : (log K)^(b+2) ≤ m) (hm' : (m:ℝ) ≤ 3*(log K)^(b+2)) :
      let L := log K
      let W := L^(2*b+2)
      Room K (K/m) (10^6 / (L^(-b))^2) (L^(-b)) W m ∧
      100 ≤ c * W ∧ 100 ≤ e * W ∧ W^2 ≤ L^(4*b+5) ∧ 100*W ≤ L^(10*b+20) := by
  have hp : 0 < log K := by linarith
  have hL1 : 1 ≤ log K := by linarith
  refine ⟨room_of_large hb hL hK rfl hbig hm hm', ?_, ?_, ?_, ?_⟩
  · rw [mul_comm]; exact (div_le_iff₀ hc).mp hc'
  · rw [mul_comm]; exact (div_le_iff₀ he).mp he'
  · rw [← rpow_mul_natCast hp.le]
    apply rpow_le_rpow_of_exponent_le hL1
    push_cast; linarith
  · refine le_trans (mul_le_mul_of_nonneg_right (by linarith : 100 ≤ log K)
      (by positivity : 0 ≤ (log K)^(2*b+2))) ?_
    rw [mul_comm, ← rpow_add_one hp.ne']
    exact rpow_le_rpow_of_exponent_le hL1 (by linarith)

/-- recorte 2: `degree` ya vale con R = (log K)^(2b+3) -/
theorem R_menor {b x : ℝ} (hx : 100 ≤ x) : 100 * x^(2*b+2) ≤ x^(2*b+3) := by
  have h0 : 0 < x := by linarith
  refine (mul_le_mul_of_nonneg_right hx (by positivity)).trans_eq ?_
  rw [mul_comm, ← rpow_add_one h0.ne']; congr 1; ring

/-- `Room` con ventana delta arbitraria y W = 10^6/δ^2 -/
theorem room_delta {K δ : ℝ} {m : ℕ} (hδ : 0 < δ) (hδ1 : δ ≤ 1)
    (hm : 4/δ ≤ m) (hmW : (m:ℝ) ≤ 10^6/δ^2) (hK0 : 0 < K)
    (hK : log K ≤ 10^6/δ^2) (hbig : 10000 * (10^6/δ^2)^3 ≤ K) :
    Room K (K/m) (10^6/δ^2) δ (10^6/δ^2) m := by
  have hd2 : 0 < δ^2 := by positivity
  have hd3 : δ^2 ≤ 1 := pow_le_one₀ hδ.le hδ1
  have hW : (10:ℝ)^6 ≤ 10^6/δ^2 := (le_div_iff₀ hd2).mpr (by nlinarith)
  have h4 : 4 ≤ (m:ℝ) * δ := (div_le_iff₀ hδ).mp hm
  have hm1 : 1 ≤ (m:ℝ) := by nlinarith [Nat.cast_nonneg (α := ℝ) m]
  have hm0 : 0 < (m:ℝ) := by linarith
  refine ⟨by linarith, hm1, hmW, hδ, hδ1, ?_, hW, le_rfl, div_mul_cancel₀ _ hm0.ne', ?_, ?_, hbig⟩
  · exact le_of_eq (by field_simp)
  · apply (div_le_iff₀ hm0).mpr
    nlinarith [mul_le_mul_of_nonneg_right h4 hK0.le]
  · exact (exp_log hK0).symm.le.trans (exp_le_exp.mpr hK)
end Bounty.Regular82.Series
```

Compilado con `LEAN_PATH=<olean de howe82 y de sus paquetes> lean +leanprover/lean4:v4.36.0 R.lean`, más un
`#print axioms` por lema. Cuenta del umbral (Python, bisección en `x > 486`): raíz de `x − log(10⁴) − 486·log x`.

## Qué no

- Ninguno de los recortes baja una altura de la lectura global. El 1 y el 2 mueven constantes o exponentes.
- Los valores `c = 1/(2A)` y `e = ξ/(32A)`, y que `1/ξ` sea exponencial, son del informe 24: no los rederivé.
- El choque del recorte 3 es sobre **esta** prueba de `degree`. No es una imposibilidad para otras.
- El `J` del recorte 2 no está compilado.

## Primer paso que falla o falta

Para bajar de `exp₄` por la ventana angosta: `Room.degree` (2224), que pide `R ≳ 10⁶/δ²`. Falta saber si el productor
de `Op … (exp (−R))` (P12:1799–1839, hoy `(log L)^{1098}`) admite un `R` mayor que todo polilogaritmo.

## Siguiente paso concreto

1. Leer de dónde sale `exp(−(log L)^{1098})` (P3:1156–1372 y P12:1830) y decidir si puede ser `exp(−(log L)^{C})` con
   `C` creciente, o si está topeado. Eso decide el recorte 3.
2. Si está topeado: intentar `w_remove` (492) restringido a `n ≥ M/2`, donde el costo por marca es `e^{α(1−1/M)}` en
   vez de `e^{2α}`. Sólo gana un factor 2 en el exponente; para ganar un orden hace falta `n ≥ M(1−o(1))`.
3. Enchufar el recorte 1 cuando se recompile P12: cambia dos hipótesis de `filter_upwards`.

**Cobertura:** el archivo tiene 155 teoremas y 44 definiciones o abreviaturas. Los leí todos, con sus pruebas; la tabla
del punto 2 describe 20 entradas. No es un gate de ninguno.

ESTADO: PARCIAL — mapa de lectura: 155 de 155 lemas leídos y 20 entradas descritas; tres lemas locales compilan y ninguno baja la altura global.
