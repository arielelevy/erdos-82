# GATE2 · Hipótesis 4.1 (H) y LLT de una copia (K1)

23/12/2026. Encargo 1 de `review/factory/nube-encargos-2026-12-23.md`, sobre el commit `0def2c9`. Un solo agente, sin
subagentes, por lectura y rehaciendo las cuentas.

**Dictamen: PASA.** No encontré ningún paso que falle. Hay cinco observaciones menores (sección 5); ninguna cambia un enunciado.

## 0. Qué leí y cuán ciega fue la lectura
- **Leído en la fuente:** v2 l. 80–130 y 485–640 (con un recorte de pantalla en la Observación sobre 4.1 y en el enunciado de 4.3,
  que no es de este encargo); H completo; K, convenciones y sección 1; Barvinok–Hartigan (BH), secciones 1.1 a 1.5 con el
  Teorema 1.4; Isaev–McKay (IM), Teoremas 3.3, 4.2, 4.3 y 4.4, Lemas 3.6, 3.8, 4.1 y 4.9, Observación 4.5 y sección 5.1. El
  enunciado del Teorema 4.4 lo cotejé con la página en imagen.
- **Dado por bueno, sin reprobar:** BH 1.4 y su cota `γ₁(δ) ≤ exp(−μ/2+ν)`; IM Teorema 3.3 y las martingalas de su sección 2.
  Las pruebas de IM 4.1, 4.4 y 4.9 las leí por encima; sólo rehíce los pasos que se señalan abajo.
- **Ceguera imperfecta.** No abrí ningún `GATE_*.md` ni `gate_*.py`. Sí vi, antes de empezar, que `AGENTS.md` dice «gate: pasa»
  para H y K, y la línea 4 de la cabecera de K, que dice lo mismo en una frase. No vi argumentos de esos gates.

## 1. Hipótesis 4.1 (informe H)
| Paso | Resultado | Cuenta rehecha |
|---|---|---|
| Rango de `q` | pasa | `μ̄_S = (y−1)p̄`, así que `\|q−p̄\| ≤ 2/(y−1)`, y `\|p̄−p_e\| ≤ 2Lw`. `2/(y−1) ≤ p₀/2` equivale a `y ≥ 1+4/p₀` |
| Matriz de máxima entropía | pasa | Entropía estrictamente cóncava y polítopo simétrico: constante e igual a `q`. Es `(p₀/2)`-tame |
| Determinante | pasa | `Q = q(1−q)[(y−2)I+J]`; autovalores `y−2` (`y−1` veces) y `2y−2` |
| Cota homogénea | pasa | `e^{H(z)}` cancela con `q^{qN}(1−q)^{(1−q)N}`. BH con error relativo `½` pide `y ≥ 2^γ`. De `(q(1−q))^{−y/2} ≥ 2^y`, `(y−2)^{−(y−1)/2} ≥ y^{−(y−1)/2}` y `(2y−2)^{−1/2} ≥ (2y)^{−1/2}` sale el factor `γ₁2^y/(2√(πy))` |
| Cambio de medida | pasa | `P(A_t) = E_q[ℓ1_{A_t}]`; en `A_t` hay `ty/2 = qN` aristas; la ley condicionada es invariante por permutaciones, con marginal `q`. Jensen en el sentido correcto |
| `KL ≤ χ²` y `K` | pasa | `N(8L²w²+8/(y−1)²)/v₀ = (4L²w²y(y−1)+4y/(y−1))/v₀ ≤ (4L²w²y²+8)/v₀` |
| Cierre | pasa | `y ln 2 − ½ln(4πy) + ln γ₁ − K > 0` cuando `yw² → 0` |

**Queda probado:** para todo `p₀ ∈ (0,½)`, `L > 0` y `ε ∈ (0,1/8)` existe `n₀(p₀,L,ε)` tal que, para todo `n ≥ n₀`, toda `x`, todo
`S ⊆ B` con `|S| = y` y todo entero `t` con `ty` par y `|t−μ̄_S| ≤ 2`, `P(A_{S,t}|x) ≥ (2πy)^{−(y−1)/2}`. Implica 4.1 con
`c = (2π)^{−1/2}` y cualquier `C > 0`: el `t` de la v2 cumple `|t−μ̄_S| ≤ 2` y el factor de deriva es `≤ 1`. `n₀` depende de `L` y
`ε`, pero `c` y `C` no; es lo que pide la v2.

**Con `w = ωy^{−1/2}` y `ω² ≤ v₀/(8L²)`: también vale.** `4L²w²y²/v₀ = 4L²ω²y/v₀ ≤ y/2` y `ln 2 − ½ = 0,193… > 0`. Alcanza con que
`(ln 2 − ½)y ≥ ½ln(4πy) − ln γ₁ + 8/v₀`, un umbral `y₂(p₀)` que no depende de `L`, `ω`, `x`, `S` ni `t`. El mismo argumento llega
a cualquier `ω² ≤ θ·v₀ln2/(4L²)` con `θ < 1` fijo, con umbral que depende de `p₀` y `θ`.

## 2. Isaev–McKay para `K_y − E_I`, `κ ≤ y/32`
**Lema 4.9, con `A = ½Q`, `D = diag A`: pasa.**
- La forma cuadrática (2) es correcta también para `κ = 1`. `λ_min ≥ y−2κ` si `κ ≥ 1`, e `y−2` si `κ = 0`.
- `‖A−D‖_max ≤ 1/8`; `d_min ≥ ½v_*(31/32)y ≥ (7/16)v_*y`; con `r = 2/(7v_*)`, `r d_min/y ≥ 1/8`.
- `xᵀAx ≥ (15/32)v_*y|x|² ≥ (3/8)v_*y|x|² ≥ γxᵀDx` con `γ = 3v_*`, porque `d_max ≤ y/8`. `γ ≤ 1` porque `v_* < 1/8`.
- `n_⊥ = 0`. Salen (3) y (4) con constantes de `v_*` solamente.

**Teorema 4.4: se cumplen todas las hipótesis.**
| Hipótesis | Resultado | Cuenta |
|---|---|---|
| Inclusión de cajas | pasa | `T U(ρ₁) ⊆ U(‖T‖_∞ρ₁) = Ω` y `T^{−1}Ω ⊆ U(‖T^{−1}‖_∞ρ)`, directo. `ρ₁ ≤ ρ₂` porque `‖T‖_∞‖T^{−1}‖_∞ ≥ 1` |
| (a) | pasa | `ρ₁ ≥ c log y`, con exponente `½+ε = 1` |
| (b) gradiente | pasa | `\|f_j\| ≤ C y ρ² = C log²y`; producto `C log³y/√y` |
| (b) hessiana | pasa | Diagonal `Cyρ`, `y` términos fuera de `Cρ`: suma por fila `C√y log y`; producto `C log²y·y^{−1}·√y log y` |
| (b) cota `2/3` | pasa | Para `y ≥ y₁(p₀)`. Leí `2/3` en la imagen; la extracción de texto lo rompe |
| (c), (c)(i) | pasa | `g = ℜf = Q₄`; `T U(ρ₂) ⊆ U(Cρ)`; `\|g_j\| ≤ C log³y/√y`; producto `C log⁴y/y`, así que `φ₂³ = C log⁸y/y` |
| (d) | pasa | `\|s_e\| ≤ √2\|x\|` y `\|x\|³+\|x\|⁴ ≤ Ce^{\|x\|²}`; `c₂ = 8/(3v_*)`, `c₃ = 3` para `y ≥ C` |
| Finitud | pasa | `f`, `g` polinomios; `h` acotada en `Ω` |

También rehíce el paso de IM que usa el `2/3`: con `α, Δ ≤ φn^{−1/3}`, el exponente del Teorema 3.3(b) es a lo sumo
`φ³(1/3 + (15/16)(2/3)) < φ³`.

**Uniformidad.** `I`, `p` y `d` entran sólo por `κ ≤ y/32`, `p_e ∈ [δ,1−δ]` y `d = ` media. Toda constante sale de `v_* = δ(1−δ)`, con
`δ = p₀/4`. La constante de IM depende sólo de `c₁, c₂, c₃, ε`. Los desarrollos de Taylor son uniformes porque
`1+p(e^{is}−1)` no se anula para `|s| ≤ 1`, y los cumulantes `v`, `v(1−2p)`, `v(1−6v)` son los correctos.

## 3. Cola fuera de la caja (1.3): completa
- **(i) pasa.** `|G| ≤ e^{−v_*F}`; `det Q ≤ (y/4)^y`. Relativo a la referencia: `exp(O(y) + ½y log y − v_*c₂y log²y)`.
- **(ii) pasa.** `2F ≥ a²−2a−C₀²` y `C₀ > 0` dan `a−C₀ ≤ (2F+2a)/(a+C₀) ≤ (2F+2a)/a`. Con `y/a ≤ 32/31`,
  `6K₀²c₂y·(y/a) ≤ (192/31)y/110`. Total `≤ 0,0876y + O(y/log²y) < y/8`.
- **(iii) pasa.** `sinc` decrece hasta `s = 3π/2`, y ahí el cociente vale `0,04503 > 1/25`. En `N–N`, `s²/12 ≤ ρ_s²/3`. Al quitar
  las aristas internas de `M` se pierden `≤ 2(m−1)|θ_M|²`; con `2κ+2m ≤ 5y/16`, `q ≥ (v_*/50)y|θ|² = c₁y|θ|²`.
- **Mínimo de `q` en `θ_N`: pasa.** Para `θ_M` fijo, el mínimo es `≥ c₁y|θ_M|²` porque (6) vale para todo `θ_N`. La parte cuadrática
  en `θ_N` domina a `½(1−ρ_s²/3)Q_N`, y la integral gaussiana completa no depende de dónde caiga el mínimo.
- **(iv) pasa.** Fischer más Hadamard; `Q_NN − Q_N` diagonal con entradas `≤ m/4`; `Tr Q_N^{−1} ≤ 2/v_*`. Para `κ = 0` va la
  observación 2.
- **(v) pasa.** `M ≠ ∅` porque `K₀ > 1`. Elegir `M`, la coordenada grande, el volumen `(2π)^m` y `(y/4)^{m/2}` dan
  `m(Cy^{3/2})^m`. La serie tiene razón `O(y^{3/2}e^{−c₁²log²y}) → 0`.
- **Elección de `ρ_s`: pasa y es necesaria.** `yρ_s² = c₁log²y`, así que linealizar cuesta `c₁log²y/6·(1+o(1)) ≤ c₁log²y/5`,
  menos que la ganancia `c₁log²y` de una sola coordenada por encima de `ρ`. Con `ρ_s = ρ` la pérdida sería `log²y/6`, mayor
  que `c₁log²y`, y el argumento no cerraría.

Los casos (i) y «`F` chico, `1 ≤ m ≤ y/8`» cubren todo `{C₀>0}∖Ω`.

## 4. Dos picos, factor 2 y error
- **Dos picos: pasa.** `θ ↦ θ+π𝟙` conserva `G` exactamente (`Σd` par) e intercambia `{C₀>0}` con `{C₀<0}`; `{C₀=0}` es nulo. La
  integral es el doble de la de `{C₀>0}`, y ahí la cola descarta cualquier masa fuera de `Ω`. El 2 es correcto y no hay otro pico.
- **Prefactor: pasa.** `(2π)^{−y}·2·π^{y/2}·2^{y/2}det(Q)^{−1/2} = 2(2π)^{−y/2}det(Q)^{−1/2}`.
- **Exponente: pasa.** Por Isserlis, `|E Q₄| ≤ C`; `Var Ψ₃ ≤ C` (pares con vértice común `y³·y^{−3}`, disjuntos `y⁴·y^{−4}`);
  `Var Q₄ ≤ C/y` (`y³·y^{−4}` y `y⁴·y^{−6}`). Impar por par da 0. La seudovarianza es
  `Var Q₄ − Var Ψ₃ − 2i Cov(Ψ₃,Q₄)`, de donde `E f + ½V f = Ξ + ½Var Q₄ = Ξ + O(1/y)`.
- **Error: pasa.** `φ₁³ = C log⁹y/√y` manda; `φ₂³ = C log⁸y/y`, `sup|e^h−1| ≤ C log⁵y/√y` y `e^{−ρ₁²/2} = e^{−c log²y}` son menores;
  `e^{½Var ℑf} ≤ C`, y el factor final es 1 porque `g = ℜf`. La cola entra relativa a `e^Ξ ≥ e^{−C}`. **`C` depende sólo de `p₀`.**

**Queda probado (K1):** para todo `p₀ ∈ (0,½)` existen `C, y₁`, que dependen sólo de `p₀`, tales que la fórmula vale con
`|K| ≤ C(log y)⁹/√y` para todo `y ≥ y₁`, todo `I` con `κ ≤ y/32`, toda familia `p_e ∈ [p₀/4, 1−p₀/4]` en `O` y todo `d` entero de
suma par igual al vector de grados medios. K1 no prueba que exista esa inclinación para un `d` dado; eso es de la sección 3 de K.

## 5. Observaciones menores
1. **H puede prescindir de BH.** K1 con `κ = 0` y `p_e ≡ q ∈ [p₀/2, 1−p₀/2]` da la misma fórmula homogénea, con `e^Ξ ≥ e^{−C(p₀)}`.
   Así el resultado depende sólo de IM. Es una segunda vía, no un arreglo necesario.
2. **`κ = 0` en 1.3.** En (iii) y (iv) hay que leer `y−2` donde dice `y−2κ`, e `y−m−2` donde dice `y−m−2κ`. K lo avisa sólo en 1.1. Todas
   las cotas finales siguen valiendo.
3. **Umbral enorme.** (v) necesita `c₁²log y ≳ 3/2`, y `c₁ = v_*/50 < 0,0022`. Con estas constantes `log y₁` supera `3·10⁵`. No
   afecta el enunciado asintótico, pero K1 no se puede invocar como cota rigurosa a tamaños de cómputo.
4. **Cita de la Observación 4.5.** En IM dice `Ω ⊆ U(ρ₂‖T^{−1}‖_∞^{−1})`. K la usa bien, y la inclusión es de una línea.
5. **Números de línea.** Las citas `l. …` de K corresponden a un `.txt` que no está en el repo. No las pude cotejar; ubiqué todo por el
   número de teorema en el PDF.

## 6. Control numérico (optativo; no prueba nada asintótico)
Programa propio, sin importar los del repo ni leerlos. Probabilidades exactas por programación dinámica.
- **K1**, `y = 6…10`, `κ = 0, 2, 3`, `p_e` heterogéneas entre `0,19` y `0,85`: exacto/fórmula entre `0,958` y `0,984`. Confirma el factor 2 y
  el signo de `Ξ`. Los casos con `κ > 0` están fuera de `κ ≤ y/32`.
- **H, caso homogéneo**, `y = 8…20`: exacto/(gauss·`e^Ξ`) sube de `0,952` a `0,985` cerca de densidad `½`; siempre queda por encima de
  `(2πy)^{−(y−1)/2}`.
- **Álgebra de (2), (6) y (iv)**: 400 casos al azar con `64 ≤ y < 110`, sin violaciones.

## 7. Qué no cubre
Hipótesis 4.3, secciones 2 a 4 de K, nota N y las pruebas internas de BH 1.4 e IM 3.3.

ESTADO: PASA
