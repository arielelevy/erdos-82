# GATE2 · Nota N: `F(G) ≥ c√n` en el modelo aleatorio

23/12/2026. Encargo 3 de `review/factory/nube-encargos-2026-12-23.md`, sobre el commit `2bd65b8`. Un agente, sin
subagentes, por lectura y rehaciendo las cuentas.

**Dictamen: pasa.** N1 y N2 quedan probados **si valen** H (4.1), K1 (LLT de una copia) y los Lemas 4.8 y 4.9 de la v2;
los dos lemas los rehíce y están bien. `v3_propuesta.tex` prueba lo mismo que N, con las mismas escalas y constantes.
Hay cinco observaciones menores (sección 8). Ninguna rompe un paso. Una, la O1, pide corregir una frase del resumen de v3.

## 0. Qué leí y qué no

- **Leído:** `N_solapamiento_lineal.md`, entera; `K_llt_una_copia.md`, secciones 1 a 4; `I_hipotesis_4_3.md`, del
  enunciado a `Ση⁰ = O(1)`; `H_hipotesis_4_1.md`; v2, Definición 1.2 y l. 480–720; `v3_propuesta.tex`, entero.
- **No abierto:** `GATE_*.md`, `gate_*.py`, `n_controles.py`, `k_controles.py`, los PDF de Barvinok–Hartigan y de
  Isaev–McKay, y el borrador ajeno.
- **Exposición previa, declarada.** `AGENTS.md` se carga solo y dice «pasa». También lo dicen la cabecera de N, su
  sección 8 y la cabecera de v3. No vi los argumentos de ningún gate. No usé esas etiquetas.
- **Dado por bueno, según el encargo:** H y K1 en su rango (`κ ≤ y/32`, `p_e ∈ [δ,1−δ]` arbitrarias), con sus citas.
  K2, K3 y la suma sobre grados los rehíce, porque N los usa fuera del rango original.

## 1. ¿Sobreviven H, K2, K3 y la suma con `κ = Θ(y)` y `yw² = ω²`?

| Paso | Veredicto | Cuenta |
|---|---|---|
| H | Pasa | Con `N = y(y−1)/2` aristas, `Σ(q−p_e)²/v₀ ≤ (4L²w²y(y−1) + 4y/(y−1))/v₀ ≤ (4L²ω²y+8)/v₀ ≤ y/2 + 8/v₀`. Sobra `(ln 2 − ½)y ≈ 0,193y` contra `½ln(4πy) + O(1)` |
| K1 | Se aplica | Pide `κ ≤ y/32` y probabilidades en `[δ,1−δ]`, `δ = p₀/4`. No pide `κ = o(y)` ni `yw² → 0` |
| K3, 1.ª inclinación | Pasa | `‖g‖_∞ ≤ \|Δ_j\| + yLw = \|Δ_j\| + Lω√y ≤ δ₁y + √(v₀y/8) ≤ c₃y` para `y` grande. Deja `p^j ∈ [2δ,1−2δ]` |
| K3, 2.ª inclinación | Pasa si `κ ≤ c₃y` | `g_u = deg_H(u) − Σ_{v∈I}p^j_{uv}`, `\|g_u\| ≤ κ−1` para **todo** `H`. Parte de `[2δ,1−2δ]` y termina en `[δ,1−δ]`: K1 se aplica. Tamaño `Cκ/y` en `I` (`κ·C/y + κ·κ·C/y²`) y `Cκ²/y²` afuera |
| K2, `Ξ` | Pasa | Deja de ser `o(1)`, pero `\|Ξ−Ξ'\| ≤ Cκ/y ≤ Cκ²/(2y)` porque `κ ≥ 2`. También alcanza con `\|Ξ\|,\|Ξ'\| ≤ C` |
| K2, determinante | Pasa | Concavidad en el sentido correcto: `ln det Q − ln det Q' ≤ Tr(Q'^{−1}(Q−Q')) ≤ (C/y)(κ² + Σ\|Δp\|)`, y `Σ\|Δp\| ≤ CyΣδ_u ≤ 2Cκ²`. No usa `κ = o(y)` |
| Identidad | Pasa | Exacta para toda inclinación: `P = e^{Λ_j}P^j` sobre grafos `t_j`-regulares, y las aristas de `E_I` tienen la misma `p_e` en las dos copias |
| Peso de `H` | Pasa | Por arista, `1+(p¹−p)(p²−p)/(p(1−p))`, con `\|p^j−p\| ≤ ½‖η_j‖_∞ ≤ CR_j` |
| Término `κ²L²w²` | Pasa | `= L²ω²·κ²/y ≤ (v₀/8)κ²/y`. Entra en `C₀` |
| Grados centrales | Pasa | `(κ/y)²Δ² ≤ (κ²/y)(log²y/y) ≤ κ²/y` |
| Grados intermedios | Pasa si `C₄c₀² ≤ 1/8` | Ver abajo |
| Grados extremos | Pasa | Desvío de aristas `≥ δ₁y²/2` entre `≤ y²/2` variables: `2e^{−δ₁²y²}` por par, `≤ y²` pares, contra `(2πy)^{−(y−1)}` |

**Grados intermedios, rehechos.** En `η⁰+α𝟙`, `α = −2Δ̃/y`: la derivada segunda es `≤ ¼·4·y(y−1)/2`, así que el
término cuadrático es `≤ ¼α²y² = Δ̃²`; el lineal es `−2Δ̃²`. Queda `−Δ̃² + Δ̃Ση⁰`.

`|Ση⁰| ≤ C` **sigue valiendo**, y era lo más expuesto al cambio de escala. La cuenta es
`(y−1)v̄|Ση⁰| ≤ y/2 + Cy²R²`, con `R = Lw+1/y` y `yR² ≤ 2(L²ω²+1/y) ≤ v₀/4+2/y`: queda acotado, aunque ya no tienda a 0.

El prefactor cambia a lo sumo `e^{C|Δ̃|+C}`. Con `Δ² ≤ 2Δ̃²+2` y `C₄(κ/y)² ≤ 1/8` queda `e^{−¾Δ̃²+C|Δ̃|+C}`, cuya suma
sobre `|Δ̃| ≥ log y − 1` es `o(1)`. La suma doble se factoriza y cubre también los pares mixtos (uno central y otro
intermedio).

## 2. Constantes y orden de elección

Orden real de dependencias, sin círculo:

    p₀ → δ, v_*, C de (3)–(4) → c₃, C₃ → δ₁ → C₄ (la de (κ/y)²Δ²) → c₀ = min(1/32, c₃, (8C₄)^{−1/2}) → C₀, K₀, A
    C₁ es del Lema 4.8 (sólo p₀) → C₂ = C₂(C₁, c₀)
    (p₀,L) → ω,   y (c₀, C₂, ω) → c

- **No circular:** la cota (Gj) se prueba para todo `κ ≤ min(1/32,c₃)y`, **antes** de elegir `c₀`. Achicar `c₀` después
  no cambia `C₄`.
- **Independencia de `L`:** `L` entra sólo por `Lw√y = Lω ≤ √(v₀/8)`. `c₀`, `C₀`, `K₀`, `A`, `C₂` y `K'` dependen sólo
  de `p₀`. `c` y `c'` dependen de `p₀` y `L`, por `ω`.

## 3. Los `ln y` en `c₀y < κ ≤ y`

Rehecho sin usar la conclusión. Del Lema 4.8 y H, `ρ̄ ≤ y(C₁/√κ)^{y−κ}(2πy)^{(y−1)/2}`. Con `y−κ ≥ 0`, `C₁ ≥ 1` y
`ln κ ≥ ln y − ln(1/c₀)`:

    ln ρ̄ ≤ ln y + (y−κ)[ln C₁ + ½ln(1/c₀)] − ½(y−κ)ln y + ½(y−1)ln y + ½(y−1)ln 2π
         ≤ (κ/2)ln y + ½ln y + y[ln C₁ + ½ln(1/c₀) + ½ln 2π]
         ≤ (κ/2)ln y + C₂y      si ½ln y ≤ y/10.

El `½ln y` que sobra entra en el `0,1` de `C₂`. Del Lema 4.9 y `μ̃ ≤ (4c²/ω)√y`:

    ln h ≤ κ(1 + ln(μ̃/(c₀y))) ≤ κ[ln(4ec²/(c₀ω)) − ½ln y] ≤ −κ(C₂+1)/c₀ − (κ/2)ln y.

Los `(κ/2)ln y` se cancelan **exactamente**. Como `κ > c₀y`, queda `≤ −(C₂+1)y + C₂y = −y`. Suma `≤ ye^{−y}`.

Busqué factores perdidos y no hay:
- **Redondeo de `y`:** `y²/n ≤ (4/3)c²` para `n` grande. Con `M−2y ≥ wn/3` da justo `μ̃ ≤ 4y²·y^{1/2}/(4ωn/3) ≤ 4c²√y/ω`.
- **Ventana con pocos tipos:** el `½` de `M ≥ wn/2` está dentro de esa cuenta.
- **`κ = y`:** el Lema 4.8 con `(·)⁰ = 1` da `ρ̄ ≤ y/P`, y la cuenta lo cubre.
- **`g = 2ω`:** `c₀g/8e = c₀ω/4e` y `g/8 = ω/4`. N y v3 coinciden.

## 4. Rangos medios del segundo momento

- **`κ ≤ 1`:** aristas disjuntas, `ρ = 1`, aporte `≤ 1`.
- **`2 ≤ κ ≤ Aμ̃`:** `μ̃²/y ≤ (4c²/ω)² ≤ 1` por `c² ≤ ω/4`. Aporte `≤ K₀e^{C₀A²}`. Como `μ̃ = O(√y)`, `Aμ̃ < c₀y` para
  `n` grande y N1 se aplica.
- **`Aμ̃ < κ ≤ c₀y`:** `e^{C₀κ²/y} ≤ e^{C₀c₀κ}`, y `(eμ̃e^{C₀c₀}/κ)^κ ≤ e^{−κ}` por `A = e^{2+C₀c₀}`. Aporte `≤ K₀`.

Los cuatro rangos cubren `0 ≤ κ ≤ y` sin huecos. `K' = K₀e^{C₀A²}+K₀+2` y Cauchy–Schwarz da `P(X̃>0 | x) ≥ 1/K'`.

## 5. Ventanas disjuntas y probabilidad

- `m = ⌊1/w⌋`, `w = ωy^{−1/2} = Θ(n^{−1/4})`, luego `m = Θ(n^{1/4})` y `mw ≤ 1`: los intervalos entran en `[0,1]`.
- `|B_i|` es binomial de media `wn = Θ(n^{3/4})`. No son independientes entre sí, pero sólo se usa la cota de la unión.
- Dado `x`, las `B_i` son disjuntas y fijas. Los `G[B_i]` usan aristas distintas, que son independientes dado `x`. La
  cota `1/K'` vale para **cada** `x` con ventanas buenas, así que el producto es legítimo.
- `P(F(G) < c√n) ≤ me^{−Ω(n^{3/4})} + (1−1/K')^m ≤ e^{−c'n^{1/4}}`, con `c'` algo menor que el límite de
  `m/(K'n^{1/4})`.

## 6. Enunciados que quedan probados, con cuantificadores

Condicionales a H y K1.

- **N1.** Para todo `p₀ ∈ (0,½)` existen `c₀ ∈ (0,1/32]`, `C₀` y `K₀` que dependen sólo de `p₀`, tales que para todo
  `L > 0`, toda `W` de la Definición 1.2 con esos `p₀` y `L`, y `ω ∈ (0,½]` con `ω² ≤ v₀/(8L²)`, existe `y₀` tal que:
  para todo `y ≥ y₀`, **todo** `x`, toda ventana `B` de ancho `ωy^{−1/2}`, **todos** `S,S' ⊆ B` de tamaño `y` y todo
  `2 ≤ κ ≤ c₀y`, `P(A_S∩A_{S'}|x) ≤ K₀e^{C₀κ²/y}P(A_S|x)P(A_{S'}|x)`.
- **N2.** Para todo `p₀` y todo `L > 0` existen `c, c' > 0` y `n₀`, que dependen sólo de `(p₀,L)`, tales que para toda
  `W` con esos parámetros y todo `n ≥ n₀`, `P(F(G) ≥ c√n) ≥ 1 − e^{−c'n^{1/4}}`.

No da la constante `√(2e)`, no calcula `c` y no dice nada de `f(n)`. No opino sobre novedad ni atribución.

## 7. ¿v3 enuncia y prueba lo mismo que N?

**Sí.** Cotejé Teorema 1.4, Proposiciones 4.1, 4.3 y 4.5, la prueba del teorema y el Apéndice A contra N, H, I y K.

- **Escalas:** `w = ωy^{−1/2}`, `y = ⌈c√n⌉`, `m = ⌊1/w⌋` y `M ≥ wn/2` son iguales.
- **Constantes:** `C₂`, `c²`, `A` y `K'` son iguales a los de N, con `g = 2ω`. El orden `c₀, C₂, c` está escrito.
- **`c₀`:** v3 nombra aparte `C₄`, la constante de `(κ/y)²Δ²`. Es más claro que la `C` genérica de N.
- **Corrección `Ξ`:** N la absorbe en `e^{2C}` y v3 en `e^{Cκ²/y}`. Las dos valen.
- **Proposición 4.5 (nueva en v3):** correcta. `M/y ≥ ω√y/(2,4c²)` da `ln E[X|x] ≥ y ln(ω/(2,4√(2π)c²))`. Basta
  `c² ≤ ω/16,4`, y `c² ≤ ωe^{−32}`.
- **Apéndice A.2:** transcribe K §1 sin cambios de constantes que haya detectado. No lo dictamino: es del encargo 1.

## 8. Observaciones menores

- **O1 (v3, resumen).** Dice que las dos entradas que la v2 dejó como hipótesis «are proved here». Para la 4.3 no es
  literal: v3 prueba `K₀` donde la hipótesis pide `1+o(1)`. La introducción («in the form in which they are needed») y
  la Observación 4.4 lo dicen bien. Conviene llevar esa salvedad al resumen.
- **O2 (N y v3).** `y₀(p₀,L)` puede tomarse sólo de `p₀` en N1 y en 4.1, porque `Lw ≤ √(v₀/(8y))`. No es un error: el
  enunciado actual es más débil. `n₀` sí depende de `L`.
- **O3 (N, sección 4).** Escribe `P(F(G)<y|x) ≤ …` sin repetir «si todas las ventanas son buenas». v3 lo pone.
- **O4 (N, sección 3, paso 3).** No dice que la segunda inclinación deja las probabilidades en `[δ,1−δ]`, que es lo que
  K1 pide cuando la inclinación es de orden constante. Es cierto por K3, y v3 lo dice en el Lema A.3.
- **O5 (alcance).** Con `c² ≤ (c₀ω/4e)e^{−(C₂+1)/c₀}` y `c₀ ≤ 1/32`, `c` es tan chica que el teorema es vacuo para
  todo `n` accesible. Es asintótico y v3 ya avisa que `c` es muy chica.

## 9. Controles propios

Chicos, en segundos, fuera del repo. **No prueban órdenes ni asintótica.**

1. **Identidad por aristas comunes**, en racionales, con `p_e` e inclinaciones al azar, contra enumeración de la unión de
   las dos copias: `(y,κ,t₁,t₂) = (4,2,1,2), (4,3,2,1), (4,3,1,1), (5,4,2,2)`. Igualdad exacta en los cuatro casos, y
   también en el peso de `H`.
2. **Inclinaciones con la ventana saturada** (`p₀ = 0,2`, `L = 1`, tipos en los dos extremos, `y = 64…512`):
   - `|Ση⁰| ≤ 0,86`, sin crecimiento sostenido;
   - `Λ_t(η_t) − Λ_{t⁰}(η⁰) − Δ̃Ση⁰ + Δ̃² ≤ 0` en los 12 casos;
   - con `κ/y = 1/32, 1/16, 1/8` y `H` vacío o completo, el costo de la segunda inclinación es siempre `≤ 0`, y
     `½ln(det Q/det Q')` queda entre `0,18` y `1,04` veces `κ²/y`.
3. **Cuarto rango**, con `c₀`, `C₁` y `ω` inventadas y `y = 200…200000`: el máximo de `ln(hρ̄)/y` queda entre `−1,84` y
   `−1,18`, sin deriva en `ln y`. Como contraste, sin el factor `e^{−(C₂+1)/c₀}` en `c²` da entre `+2,8` y `+4,3`: la
   cota falla, o sea que el factor hace falta. El valor también se estabiliza en `y`, como debe si los `ln y` se cancelan.

No compilé v3: no hay `pdflatex` en esta máquina.

ESTADO: PASA
