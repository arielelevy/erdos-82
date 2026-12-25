# Encargo 159 · Mapa de `Part029.lean`

24/12/2026. Lectura de un agente. La sesión anterior no había dejado archivo en esta ruta: se hizo todo en ésta.
Fuente: `~/howe82/Conjectures/Erdos/P82/Part029.lean`, 2021 líneas, leído entero, pruebas incluidas.
Contenido (`grep`): 78 `theorem`, 25 `def`, 4 `structure`, 1 `abbrev` y 17 líneas con `∀ᶠ`.

`H` es siempre el largo del bloque (`length`), salvo donde se dice que es un grafo. `s = k^{1/128}`, `L = log n`,
`k = original A L = ⌈A·L⌉`. El archivo trabaja en la rama `SplitLemma`, no en la de `Post.parameters`.

## 1. Qué hace, en cinco líneas

1. **Paquetes (3–335):** corrige una suma entera exacta cambiando pocos bloques, con costo `≤ 3b` (`adjust`).
2. **Reserva y costos (336–524):** fija `H = (4d+2s)·D·d⁵` y la pérdida `W`, y prueba que son subpolinomiales en `L`.
3. **Agenda (525–879):** elige `J, Q, R, T, E, f` en función de `H, W, τ, ρ` y prueba que caben en `k^{1/128}`.
4. **Pools de control (880–1740):** en un conjunto `Rich5` sumerge un grafo dado y saca pools disjuntos, iguales y
   casi regulares, uno por etiqueta (`tag_pools`).
5. **Escala de potencias (1741–2021):** elige los exponentes en `s` y empaqueta todo en `prepare_set`.

## 2. Definiciones y lemas principales (veinte)

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 34 | `residue_series` | Con `(M+1)D` bloques de salto `m ≤ M` y bastantes bloques que varían módulo cada `d ≤ m`, hay `R` con `≤ M` bloques más tal que `S ∪ R` alcanza `D+1` sumas consecutivas |
| 67 | `Packet.correction` | Lo mismo sin fijar `m`: palomar sobre los saltos `≤ M`; usa a lo sumo `cap M D` bloques |
| 181 | `cheap_count` | Si el costo total es `≤ K·b`, sacar los bloques de costo `> b/Q` quita a lo sumo `K·Q` |
| 246 | `fill_reserve` | Con reserva `quota` de unos y de ceros en `S`, se reasigna `S` y la suma total queda exacta |
| 304 | `adjust` | Junta los anteriores: hay `S` de costo `≤ 3b` y valores admisibles `z` en `S` que igualan `∑ x` |
| 342, 345 | `copies`, `length` | `copies = D·d⁵`; `length = (4d+2s)·D·d⁵`, que es `H` |
| 403 | `reserve_margin` | Si `d³ ≤ H` y `d` es grande respecto de `M, 1/β`, entonces `reserve·(quota + 2d) ≤ β·H` |
| 456 | `loss_bounds` | Con `W = loss ρ B D`: `2^h e^{−W} < ρ^h/2` y `2^h e^{−W} ≤ e^{−B}` para todo `h ≤ D` |
| 607 | `control_sizes` | Si `F, Q, T` son `Tiny`, para `L` grande `3F ≤ k^{1/128}` y `Q·T+2 ≤ k^{1/128}` |
| 625 | `Scheduled` | Estructura con las doce condiciones sobre `k H J Q R T E f` |
| 648 | `scheduled_eventually` | Para `L` grande hay `R, T, E, f` que cumplen `Scheduled` y `(1+Hk)^{T·J·J} ≤ e^{L/Z}` |
| 719 | `mass_floor` | Si `m ≤ L/(zH(w+1))` y `h ≤ H`: `e^{−L/z} ≤ (e^{−w})^{hm}` y `2^{hm} ≤ e^{L/z}` |
| 756 | `tagCost` | Con `Q = tagCount`, el costo de repetir etiqueta, `(h+h³)·b/Q`, es `< ε/4` |
| 833 | `choices` | Versión existencial de toda la agenda. **No está en el camino** (se usa `explicit_choices`, Part030:401) |
| 951 | `Supports.placed` | Vértices puestos en sus pools dan `Placed`: inyectividad y adyacencias correctas con el banco |
| 1012 | `Scale` | Estructura con todas las desigualdades numéricas que pide `tag_pools` |
| 1133 | `rich_embed_aux` | En un `Rich5`, inmersión voraz de cualquier grafo `H` sobre `X`; con `m` vértices puestos, cada una de las `2^m` trazas conserva al menos `(ρ/2)^m·card R` |
| 1340 | `pick_trial` | Entre los ensayos `j ∈ J` hay uno con costo total `≤ η²·(card U)²` (momento exponencial y promedio) |
| 1729 | `tag_pools` | Con `Scale`, un `Rich5` contiene la configuración `TagPools` completa |
| 1855, 1989 | `power_scale`, `prepare_set` | `Scale` vale con pools `n^{1−τ/256}` y error `s^{−4} = k^{−1/32}` si `s^{80} ≤ log n`; `prepare_set` lo entrega con el banco armado |

## 3. Constantes y parámetros

**Paquetes y largo**

| Línea | Elección |
|---|---|
| 64, 224 | `cap = (M+1)D + M`; `quota = 2∑r + cap·D` |
| 219 | `Enough`: `(M+1)²D + K·cap` bloques cortos, y `(K+1)·cap` que varían módulo cada `d ≤ M` |
| 342, 345 | exponente 5 en `copies`; `H = (4d+2s)·D·d⁵` |
| 348, 354, 407 | `reserve = ⌈8/β⌉`; radios `r ≤ (β/100)²·a` |
| 366 | `need = 2(M+1)² + (K+1)(3M+2)`; se pide `d ≥ 2·need` y `d ≥ 2·reserve·(6M+6)/β` |
| 452 | `W = B + (D+1)(log 2 + log(1/ρ)) + 1` |

**Agenda**

| Línea | Elección |
|---|---|
| 531 | `R = tailCycles = 2(⌈(log L)²/l⌉+1)`, con `l = rate = θ/(1000JH)` |
| 534 | `E = ⌈budget + H·Y⌉`, con `Y = R·J` |
| 537 | `f = bank = 100(4EQY + HY + 10)` |
| 607–615, 636–637 | exponente `1/128` para `3f` y `QY+2` |
| 699, 702 | `denominator = zH(w+1)`; `J = ⌈4(A+1)·zH(W+1)⌉` |
| 822–830 | `θ = ρ/100`, `β = ρ/10`, `z = 4096/τ` |
| 752 | `Q = H + ⌈8(H+H³)·b/ε⌉` |
| 789 | `b = tagFactor = 2H²(H+1)(100/ε)²`, con `ε = tolerance = θ/(1000J)` |

**Pools (1855–1919)**

| Parámetro de `Scale` | Valor | Condición que lo pide |
|---|---|---|
| `j` (ensayos) | `⌈s^{64}⌉` | `he`, 1030 |
| `r`, `δ` | `s^{−16}` | `hd`, 1031 |
| `u` | `s^{−24}` | `he`, 1030 |
| `η` | `2/s⁸` | `hη'`, `herr`, 1029 y 1036 |
| tamaño, error | `n^{1−τ/256}`, `s^{−4}` | 1034–1037 |
| excepcionales | `n^{1/5}`, heredado de `Rich5` (Part000:531) | 1023, 1035 |
| condición global | `s ≥ 128`, `s^{80} ≤ log n` | 1855–1857, 1994–1995 |

## 4. Cada `∀ᶠ` (17 líneas, 18 apariciones)

La línea 651 lleva dos. Alturas en `n`: tomadas de los informes 28 y 29, no recalculadas.

| Línea | Lema | Condición |
|---|---|---|
| 430 | `reserve_large` | En `d : ℕ`: `1 ≤ d`, `2·need ≤ d`, `2·reserve·(6M+6)/β ≤ d`, y `d³ ≤ H ⇒ 100 ≤ θH`. No es un umbral en `n` |
| 550 | `tail_large`, hipótesis | `0 < l L ≤ 1` |
| 551 | `tail_large` | `C ≤ tailCycles L (l L)`; umbral escrito `log L ≥ max(C,1)` |
| 560 | `tail_rows` | `∀ l > 0`, `2·log(2000k)/l + 1 ≤ tailCycles L l`; `log L ≥ max(log(2000(A+1)), 2)` |
| 610 | `control_sizes` | `3F ≤ k^{1/128}` y `QT+2 ≤ k^{1/128}`. **La más cara** |
| 651 | `scheduled_eventually`, hipótesis | `0 < J L`; `0 < H L` |
| 652 | ídem | `100 ≤ θ·H L` |
| 653 | ídem | `0 < Z L` |
| 654 | `scheduled_eventually` | Existen `R T E f` con `Scheduled` y la cota de mensajes |
| 663 | ídem, `hl` | `0 < l L ≤ 1` |
| 835 | `choices`, hipótesis | `0 < τ L` |
| 836 | ídem | `100 ≤ (ρ/100)·H L` |
| 837 | `choices` | Existen `J Q R T E f` con `Choices` |
| 848, 852, 857, 861 | `choices`, internos | Positividad de `Z`, `H`, `denominator`, `J` |

De la 880 en adelante no hay ningún `∀ᶠ`: la parte de pools es finita y explícita.

## 5. Dependencias y usos

**Hacia atrás** (importa sólo Part028; la definición está donde se indica):
- Part000: `degIn` (38), `Rich5` (531).
- Part004: `nbr`, `links`, `density` (1739–1748), `dense_subset` (1810).
- Part016: `tails` (700), `Variant` (903), `Balanced` (1261), `Bank` (1306), `bank_exists` (1375), `labels` (1936), `Placed` (1957).
- Part027: `Can`, `Gap`, `Varies` (1309–1317), `full_reach` (1453).
- Part028: `TagPools` (1277), `Tiny` (1507), `original` (1579), `cycles` (1670), `rate`, `tolerance`, `triangles`,
  `budget` (1755–1764), `tail_slack` (1815), `ready_eventually` (1977), `message_bound` (2102).

**Hacia adelante** (`grep` por nombre):

| Lema | Quién lo usa fuera de Part029 |
|---|---|
| `adjust` | Part030:1458 |
| `scheduled_eventually` | Part030:429, en `explicit_choices` |
| `prepare_set` (única salida de `tag_pools`) | Part030:54, en `Choices.prepare` |
| `Supports.placed` | Part035:1351 |
| `mass_floor` | Part032:2167 |
| `many_copies`, `reserve_margin` | Part034:377, 383 y 406 |
| `reserve_large`, `length_bounds`, `length_tiny`, `loss_tiny`, `loss_bounds` | Part035:1797, 1802, 1891, 1890, 1901 |

`tagFactor_bound` y `TagPools.supported` no aparecen por nombre en ningún otro archivo.

## 6. Dónde se pierde

1. **Banco, 537 y 610 (la mayor).** Sustituyendo las definiciones, el término dominante es (cuenta propia)
   `f ≈ 2,56·10²³ · H⁹ J⁷ (log L)⁴ / θ⁵`. Con `J ≍ H`, salvo `W, 1/τ, A`, da `H¹⁶`, igual que en 29. La condición
   `3f ≤ k^{1/128}` eleva eso a la 128: `L ≥ H^{2048}`.
2. **`H` trae un factorial de afuera, 342–345.** El factor `D` es `∏(2d_i)!` (Part034:481). Es lo que fija la altura; Part029
   sólo lo multiplica por `(4d+2s)d⁵`.
3. **Etiquetas, 752 y 789.** `Q ≈ 1,6·10¹⁴·H⁶J³/θ³`: cotas de unión (`h + h³`, y `C(2d,2) ≤ H²` en 807).
4. **Cola, 531.** `(log L)²` donde alcanza `2·log L`; entra en `f` como `Y²`, o sea `(log L)⁴`.
5. **Pérdida, 452.** `W` es lineal en `D = 2b`, con factor `log(2/ρ)`: es `2^h` contra `ρ^h` (459). `W` entra en `J`, y `J⁷` en `f`.
6. **Inmersión voraz, 1097 y 1137.** Factor `(ρ/2)^{jx}` y unión sobre `2^{jx}` trazas, con `jx ≤ 2s^{65}`. Se paga
   con `e^{s^{68}}` (1783, 1808) contra `log n ≥ s^{80}`.
7. **Subconjunto denso, 1032.** Factor `e^{1/r} = e^{s^{16}}`.
8. **Elección del ensayo, 1030.** Suma sobre las `l` etiquetas en vez de máximo: factor `2l`.
9. **Pools `n^{1−τ/256}`, 1868.** Pérdida de potencia, pero el exponente faltante es `τ/256`.

No hay ninguna exponencial de `H` ni de `J` que quede sin absorber por `n`: los puntos 6 y 7 son exponenciales de potencias de `s`,
y `s^{80} ≤ log n`.

## 7. Tres cambios baratos

**Ninguno baja la altura de la torre.** La altura la fija `D = ∏(2d_i)!`, elegido en Part034–035. Los tres bajan exponentes
dentro del mismo piso. Las variantes que se indican compilan sueltas; **no se reconstruyó la cadena hasta `target`**.

1. **`copies = D·d³` en vez de `D·d⁵` (342).** En `many_copies` la cuenta usa sólo `d³` y después agranda a `d⁵`
   (378–379); `length_bounds` y `reserve_margin` sólo piden `d³ ≤ H`. El largo pasa de `≍ D·d⁶` a `≍ D·d⁴`. Compilan
   `many_copies` y `length_bounds` con `d³`. Afuera vi dos líneas que nombran el exponente: Part034:402–403 y Part035:455;
   `layout_fits` sólo usa que `D` divide a `copies`. Conviene cuando `d = b(L)` crece con `L`; frente a `D` es poco.
2. **`tailCycles = 2(⌈2·log L/l⌉+1)` (531).** `tail_rows` sólo necesita `log(2000k) ≤ 2·log L`, que vale desde
   `log L ≥ log(2000(A+1))`. Compilan `tail_large` y `tail_rows` con esa definición. El factor `(log L)⁴` de `f` pasa a
   `4(log L)²`. `tailCycles` no se nombra fuera de Part029.
3. **Aflojar los exponentes de `power_scale` (1756, 1857) y subir `1/128`.** Con `η = 2/s⁶`, `r = δ = s^{−12}`,
   `u = s^{−14}` y `j ≥ s^{40}` siguen valiendo las cuatro desigualdades de `trial_parameters`, con el mismo error `s^{−4}`:
   compila. A mano, y **sin compilar**, `s^{68}` baja a `s^{43}` y la condición a `s^{46} ≤ log n`. Entonces entra
   `s = k^{1/64}` (`46/64 < 1`), y `control_sizes` pide `L ≥ H^{1024}` en vez de `H^{2048}`. Hay que tocar además
   `1/128` y `80` en Part028:1655–1660 y Part030:49–51, 76 y 457. El error pasa a `k^{−1/16}`, mejor que el `k^{−1/32}` que se consume.

## Qué queda probado

Nada sobre la tasa. Compilan cinco lemas sueltos (script abajo), en Lean contra el proyecto ya compilado, sin
escribir en él, con `propext`, `Classical.choice` y `Quot.sound`: `many_copies`, `length_bounds`, `tail_large`, `tail_rows` y
`trial_parameters`, todos con los exponentes nuevos.

## Qué no

- Para leer se usó un archivo temporal en `/tmp`, fuera de la carpeta del frente; ya está borrado.
- Es una lectura de un agente, sin gate. Los usos hacia adelante salen de `grep` por nombre.
- Las alturas en `n` y los tamaños de `divisor`, `b` y `W` se toman de 28 y 29, que los declaran PARCIAL.
- No se buscó si los cambios de la sección 7 ya estaban propuestos en todos los informes; se miraron 04, 28, 29 y 64.

## Primer paso que falta

`capacity_lower`, `log_space`, `slot_cost` y `power_scale` con los exponentes del cambio 3: sólo está compilada su
parte algebraica.

## Siguiente paso concreto

Copiar la sección `SourceControlPower` (1741–1936) a un archivo propio con `40, 12, 14, 6, 43, 46` en lugar de
`64, 16, 24, 8, 68, 80` y compilarla. Para la tasa rinde más atacar el factorial de Part034:481 que cualquier punto de este archivo.

## Script

`cd ~/howe82 && lake env lean <archivo>`; unos 4 segundos, sólo advertencias de estilo.

```lean
import Conjectures.Erdos.P82.Part029
open Bounty.Regular82 Bounty.Regular82.DirectScale Bounty.Regular82.Packet Real Filter
namespace X159
def copies (D d : ℕ) := D * d^3
def length (D s d : ℕ) := (4*d+2*s)*copies D d
theorem many_copies {M K d D : ℕ} (hd : 1 ≤ d) (h : 2 * need M K ≤ d) (hD : 1 ≤ D)
    {h₀ q : ℕ} (hr : copies D d ≤ q*h₀) (hh : h₀ ≤ 2*d) :
    (M+1)*((M+1)*(2*d)) + K * cap M (2*d) ≤ q ∧
    cap M (2*d) + K * cap M (2*d) ≤ q := by
  have hn : need M K * d ≤ q := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < 2*d by omega)
    calc
      _ = 2 * need M K * d^2 := by ring
      _ ≤ d * d^2 := Nat.mul_le_mul_right _ h
      _ = d^3 := by ring
      _ ≤ copies D d := by simpa [copies] using Nat.mul_le_mul_right (d^3) hD
      _ ≤ q*h₀ := hr
      _ ≤ q*(2*d) := Nat.mul_le_mul_left _ hh
  have hc : cap M (2*d) ≤ (3*M+2)*d := by
    unfold cap
    nlinarith only [Nat.mul_le_mul_left M hd]
  have hkc := Nat.mul_le_mul_left K hc
  unfold need at hn
  constructor
  · nlinarith only [hn,hkc,Nat.zero_le ((3*M+2)*d)]
  · nlinarith only [hn,hkc,hc,Nat.zero_le (2*(M+1)*(M+1)*d)]
theorem length_bounds {D s d : ℕ} (hD : 1 ≤ D) (hd : 1 ≤ d) :
    d^2 ≤ d^3 ∧ d^3 ≤ length D s d ∧ 0 < length D s d := by
  have h₂ : 1 * d^3 ≤ D * d^3 := Nat.mul_le_mul_right _ hD
  have h₃ := Nat.mul_le_mul_right (copies D d) (show 1 ≤ 4*d+2*s by omega)
  have h₄ : 0 < d^3 := by positivity
  unfold length copies at *
  exact ⟨Nat.pow_le_pow_right hd (by decide), by omega, by omega⟩
noncomputable def tailCycles (L l : ℝ) : ℕ := 2 * (⌈2*log L/l⌉₊ + 1)
theorem tail_lower {l : ℝ} (L : ℝ) :
    2 * (2*log L/l) + 2 ≤ (tailCycles L l : ℝ) := by
  unfold tailCycles
  push_cast
  linarith only [Nat.le_ceil (2*log L/l)]
theorem tail_large {l : ℝ → ℝ} (hl : ∀ᶠ L in atTop, 0 < l L ∧ l L ≤ 1)
    (C : ℝ) : ∀ᶠ L in atTop, C ≤ (tailCycles L (l L) : ℝ) := by
  filter_upwards [hl,Real.tendsto_log_atTop.eventually (eventually_ge_atTop C),
    Real.tendsto_log_atTop.eventually (eventually_ge_atTop (1:ℝ))] with L h hc h1
  have h₂ := div_le_div_of_nonneg_left (show 0 ≤ 2*log L by linarith) h.1 h.2
  rw [div_one] at h₂
  linarith only [hc,h1,h₂,tail_lower (l:=l L) L]
theorem tail_rows {A : ℝ} (hA : 0 < A) :
    ∀ᶠ L in atTop, ∀ l : ℝ, 0 < l →
    2*(log (2000*(original A L:ℝ))/l)+1 ≤ (tailCycles L l:ℝ) := by
  filter_upwards [original_bounds hA,eventually_gt_atTop (0:ℝ),
    Real.tendsto_log_atTop.eventually (eventually_ge_atTop (log (2000*(A+1))))] with L hk hl h1
  intro l h
  have hk' : 0 < (original A L:ℝ) := one_pos.trans_le hk.2.2
  have ht : log (2000*(original A L:ℝ)) ≤ 2*log L := by
    apply (Real.log_le_log (by positivity : 0 < 2000*(original A L:ℝ))
      (show 2000*(original A L:ℝ) ≤ 2000*(A+1)*L by linarith only [hk.2.1])).trans
    rw [Real.log_mul (by positivity) hl.ne']
    linarith only [h1]
  linarith only [div_le_div_of_nonneg_right ht h.le,tail_lower (l:=l) L]
open Bounty.Regular82.Control in
theorem trial_parameters {s l : ℝ} {j : ℕ} (hs : 128 ≤ s) (hl : 0 < l) (hl' : l ≤ s)
    (hj : s^40 ≤ (j : ℝ)) :
    4 * (2 / s^6) * l ≤ 1 ∧
    2 * l * (1 / (1 / s^12) + j * (1 / s^14)^2 + 1) ≤ j * (1 / s^14) * (1 / s^12) ∧
    2 * (1 / s^12) + 1 / s^12 ≤ (2 / s^6)^2 ∧
    12 * (2 / s^6) * l ≤ 1 / s^4 := by
  have h : 1 ≤ s := by linarith
  have h0 : 0 < s := by linarith
  have h1 : 1 ≤ s^12 := one_le_pow₀ h
  have h4 : 1 / (1 / s^12) = s^12 := by simp
  refine ⟨?_, ?_, ?_, ?_⟩
  · field_simp <;> linarith only [hl',h0,power_gap hs (show 1 < 6 by decide)]
  · rw [h4]
    set y : ℝ := j / s^28 with hy
    have hy0 : s^12 ≤ y := by
      rw [hy, le_div_iff₀ (by positivity), ← pow_add]; exact hj
    have e1 : (j:ℝ) * (1 / s^14)^2 = y := by rw [hy]; field_simp
    have e2 : (j:ℝ) * (1 / s^14) * (1 / s^12) = y * s^2 := by rw [hy]; field_simp
    rw [e1,e2]
    have hyp : 0 < y := lt_of_lt_of_le (by positivity) hy0
    calc
      _ ≤ 2 * s * (y + y + y) := by gcongr; exact h1.trans hy0
      _ = 6 * (s * y) := by ring
      _ ≤ s * (s * y) := mul_le_mul_of_nonneg_right (by linarith) (by positivity)
      _ = _ := by ring
  · field_simp <;> norm_num
  · field_simp <;> linarith only [hl', h0, power_gap hs (show 1 < 2 by decide)]
end X159
#print axioms X159.many_copies
#print axioms X159.length_bounds
#print axioms X159.tail_large
#print axioms X159.tail_rows
#print axioms X159.trial_parameters
```

ESTADO: PARCIAL — mapa de lectura: el archivo se leyó entero; la tabla cubre 20 filas (22 de sus 108 declaraciones), de ellas 18 de los 78 `theorem`, y otras se citan en las secciones 3 a 7.
