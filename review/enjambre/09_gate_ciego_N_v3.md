# Encargo 09 · Gate a ciegas de la nota N y del borrador v3

24/12/2026. Revisor: sesión del enjambre (Claude Fable 5.2), un agente, por lectura, con un control chico propio.
Objeto: `review/2026-12-23/N_solapamiento_lineal.md` y `review/2026-12-23/v3_propuesta.tex`.
Supuestas, como pide el encargo: la hipótesis 4.1 a las escalas de la v2 y la Proposición K1.

**Dictamen corto.** La matemática de N1 y N2 pasa en todos los pasos pedidos, y la v3 enuncia y prueba lo mismo
que N. Hay **una frase que falla**: el resumen de la v3 (l. 69–71) dice que las dos hipótesis de la v2 «are proved
here», y para la 4.3 el texto prueba una constante `K₀` donde la v2 pedía `1+o(1)`. Quedan cosas sin decidir: la
descripción del borrador ajeno (no está en el repo), los textos de integración que todavía no existen y la
compilación.

## 0. Declaración de lectura ciega

- **Vi veredictos antes de terminar, sin buscarlos.** La cabecera del 23/12 de `AGENTS.md` me llegó cargada en el
  contexto de la sesión. Dice que N y la v3 pasaron gates de un agente, que hubo un segundo gate en la nube, y
  nombra el mismo pendiente del resumen (l. 71) que encuentro en el paso 7. Mi hallazgo no es independiente de
  ese aviso; sí rehice la comparación contra el enunciado de la v2.
- Las cabeceras de N, H, I y K y el comentario inicial de la v3 dicen «pasa» o «PROBADO».
- **No abrí** `review/nube/`, ningún `GATE*.md`, ningún `gate_*.py`, ni las secciones de gate de los informes
  (N §7 en adelante, K §6, I desde «Qué cierra y qué revisar»). Tampoco `n_controles.py`.
- Escribí un archivo temporal en `/tmp` para correr el control y lo borré. Fue un desvío de la regla de no
  escribir fuera de la carpeta.

## 1. Qué leí en la fuente y qué doy por bueno

| Leído entero, en el repo | Dado por bueno, sin cotejar |
|---|---|
| N §1–§6 | Barvinok–Hartigan, Teor. 1.4 (caso homogéneo de H) |
| H completo; I hasta el fin de la prueba; K §1–§5 | Isaev–McKay, Teor. 4.4, Obs. 4.5 y Lema 4.9 |
| v2: Def. 1.2, Conj. 1.3, Teor. 1.4, §4 entera (Hip. 4.1 y 4.3, Lemas 4.7–4.9, prueba del teorema), resumen, §6.1–6.2 | Proposición K1 (LLT de una copia), como pide el encargo |
| v3 completa, l. 1–849, comentarios finales incluidos | El contenido del borrador de Charroin: no está en el repo |

Los PDF de BH e IM están en `documentos/objetivo_2026-11-13/A/pdf/`; no los abrí. De la enumeración de
McKay–Wormald sólo usé, de memoria y sin leer, la forma `√2·e^{1/4}·(2πq(1−q)y)^{−y/2}` para ver que la cota
homogénea de H es compatible con ella. No es una verificación.

`~/howe82` existe; este encargo no lo usa.

## 2. Qué queda probado (condicional a BH 1.4, IM 4.4/4.9 y K1)

Etiqueta: **PROBADO condicional**, gate de un agente. No es revisión a mano ni gate multiagente.

**N1 (= Prop. 4.3 de la v3).** Sea `W` simétrica con valores en `[p₀, 1−p₀]` y Lipschitz de constante `L` en cada
variable. Sean `v₀ = p₀(1−p₀)` y `ω ∈ (0, ½]` con `ω² ≤ v₀/(8L²)`. Existen `c₀ ∈ (0, 1/32]`, `C₀` y `K₀`, que
dependen sólo de `p₀`, e `y₀ = y₀(p₀, L)`, tales que para todo `y ≥ y₀`, toda realización de tipos `x`, toda
ventana `B` de ancho `ω y^{−1/2}`, y todos `S, S' ⊆ B` con `|S| = |S'| = y` y `2 ≤ |S∩S'| = κ ≤ c₀y`:

    P(A_S ∩ A_{S'} | x) ≤ K₀ e^{C₀κ²/y} P(A_S | x) P(A_{S'} | x).

De mi cuenta sale `c₀ = min(1/32, c₃, (8C₄)^{−1/2})`, `C₀ = 2C + 2C₄` y `K₀ = 17`, con `c₃, C₃` las del lema de
inclinación, `C` la del cociente a grados fijos y `C₄ = (3/2)·C_común`. Ninguna está calculada.

**N2 (= Teor. 1.4 de la v3).** Para todo `W` así con `L > 0` existen `c, c' > 0`, que dependen sólo de `p₀` y `L`,
y `n₀(p₀, L)`, tales que para todo `n ≥ n₀`: `P(F(G) ≥ c√n) ≥ 1 − e^{−c'n^{1/4}}`, con `G ~ G(n, W)`.
`c² = min((c₀ω/4e)·e^{−(C₂+1)/c₀}, ω/4)`; como `c₀ ≤ 1/32`, `c² ≤ ω e^{−32}`.

**Alcance.** Es un modelo aleatorio por vez: no dice nada de `f(n)`. No da la constante `√(2e)`. Es asintótico:
con esa `c`, `μ̃ ≤ 4c²√y/ω` queda muy por debajo de 1 a todo `n` accesible, y `y₀`, `n₀` no están calculados.
**No es novedad en el orden `√n`** (paso 8).

## 3. Los seis puntos de «Decidir», paso por paso

### Punto 1 · H, K2, K3 y la suma sobre grados con `κ = Θ(y)` y `yw² = ω²`

| Paso | Veredicto | Cuenta rehecha |
|---|---|---|
| H, desvío `\|q − p_e\| ≤ 2Lw + 2/(y−1)` | pasa | `μ̄_S/(y−1)` es el promedio de los `p_e`; dos aristas de la ventana difieren en `≤ 2Lw` |
| H, Jensen y `χ²` | pasa | `Σ_e KL(q‖p_e) ≤ N·2(4L²w² + 4/(y−1)²)/v₀ ≤ (4L²w²y² + 8)/v₀`. Con `w² = ω²/y`: `≤ y/2 + 8/v₀` |
| H, cierre | pasa | Exponente `y ln 2 − y/2 − ½ln(4πy) + ln γ₁ − 8/v₀ > 0` para `y` grande, porque `ln 2 > ½`. Ya no hace falta `yw² → 0` |
| H, caso homogéneo (BH) | dado por bueno | No depende de `w`. Compatible con la forma de McKay–Wormald citada de memoria |
| K3, primera inclinación | pasa | `‖g‖_∞ ≤ \|Δ_j\| + yLw = \|Δ_j\| + Lω√y ≤ c₃y` si `\|Δ_j\| ≤ δ₁y`. `\|p^j − p\| ≤ ½‖η_j‖_∞ ≤ ½C₃(δ₁ + Lω/√y) ≤ p₀/2` con `δ₁(p₀)` chico |
| K3, segunda inclinación | pasa si `κ ≤ c₃y` | `g_u = deg_H(u) − Σ_{v∈I} p^j_{uv}`, soporte en `I`, `\|g_u\| ≤ κ−1`. Uniforme en `H`. El costo `e^{Λ(ζ)} ≤ 1` lo rehice: `P(g) = P̃(g)e^{Λ(ζ)}` con `Λ` convexa, `Λ(0) = 0`, mínimo en `ζ` |
| K3, tamaños en `I` y fuera | pasa | `\|η̇_u\| ≤ Cκ/y + κ·Cκ/y²` en `I`; `≤ Cκ²/y²` fuera. Vale para `κ ≤ y/32` |
| K2, `Σ_{e∈O}\|Δp_e\| ≤ Cκ²` | pasa | `Σ_u δ_u = κ²/y + (y−κ)κ²/y² ≤ 2κ²/y` |
| K2, determinante | pasa | `ln det Q − ln det Q' ≤ Tr(Q'^{−1}(Q−Q')) ≤ (C/y)(κ²/2 + Cκ²)`. No usa `κ = o(y)` |
| K2, `\|Ξ − Ξ'\| ≤ Cκ/y` | pasa | Sumas por fila de `Q−Q'`: `O(κ)` en `I`, `O(κ²/y)` fuera. Los cinco renglones de Wick dan `κ/y` o `κ²/y²`. Con `κ ≤ c₀y` es `≤ C`: un factor constante |
| Identidad por aristas comunes | pasa | Rehecha a mano. La factorización `Π_e[1 + (p¹−p)(p²−p)/(p(1−p))]` es exacta. Control exacto en racionales, §6 |
| Cociente a grados fijos | pasa | `≤ (2e^{Cκ²/y})²·e^{Cκ²R₁R₂}` para todo `H`, `2 ≤ κ ≤ min(1/32, c₃)y`, `\|Δ_j\| ≤ δ₁y` |
| Suma, término `κ²L²w²` | pasa | Vale `(κ²/y)L²ω² ≤ (v₀/8)κ²/y`: entra en `C₀` |
| Suma, grados centrales | pasa | `ξ²Δ² ≤ (κ²/y)(log²y/y) ≤ κ²/y` |
| Suma, grados intermedios | pasa si `C₄(κ/y)² ≤ 1/8` | `Λ_t(η_t) ≤ Λ_{t⁰}(η⁰) + Δ̃Ση⁰ − Δ̃²` (derivada segunda `≤ 1` por arista en la dirección `𝟙`). `\|Ση⁰\| ≤ C(1 + L²ω² + 1/y)`. Prefactor `e^{C\|Δ̃\|+C}`. `u_j(t) ≤ e^{−¾Δ̃² + C\|Δ̃\| + C}P(A_{S_j})` |
| Suma, grados extremos | pasa | Hoeffding `2e^{−δ₁²y²}`, `≤ y²` pares, contra `(2πy)^{−(y−1)}` de H a la escala nueva |

Total: `ρ ≤ 4e^{2Cκ²/y}(e^{C₄κ²/y} + e^{−½log²y})² + 1 ≤ 17e^{C₀κ²/y}`. **Punto 1: pasa.**

### Punto 2 · Dependencia de las constantes y orden `c₀ → C₂ → c`

- `c₃, C₃, δ₁`: salen del lema de inclinación y de las cotas de `Q^{−1}`, uniformes en `κ ≤ y/32`. Sólo `p₀`.
- `C₄` viene de la primera inclinación, sobre `K_y`: no ve `κ` ni `c₀`. Por eso `c₀ = min(1/32, c₃, (8C₄)^{−1/2})`
  no es circular.
- `L` entra sólo por `L²ω² ≤ v₀/8` y `Lω ≤ √(v₀/8)`. `C₀` y `K₀` dependen sólo de `p₀`.
- `C₁ = C₁(p₀)` es del Lema 4.8 de la v2; se puede tomar `≥ 1` (de su prueba sale `≥ 1,25`).
- `C₂ = ln C₁ + ½ln(1/c₀) + ½ln(2π) + 0,1`: sólo `p₀`. Después `c`, que suma `ω`, o sea `L`.
- N1 vale para todo `y ≥ y₀` con la ventana atada a `y`, no a `n`: elegir después `y = ⌈c√n⌉` no realimenta
  `c₀, C₀, K₀`. `K' = K₀e^{C₀A²} + K₀ + 2`, `A = e^{2+C₀c₀}`: sólo `p₀`.

**Punto 2: pasa.**

### Punto 3 · Cancelación de los `ln y` en `c₀y < κ ≤ y`

Del Lema 4.8 y H: `ln ρ̄ ≤ ln y + (y−κ)ln C₁ − ½(y−κ)ln κ + ½(y−1)ln(2πy)`. Con `ln κ ≥ ln y − ln(1/c₀)`:

    ln ρ̄ ≤ ½(κ+1) ln y + (y−κ)[ln C₁ + ½ln(1/c₀)] + ½(y−1)ln(2π) ≤ (κ/2) ln y + C₂y.

El `½ln y` sobrante y el factor `y` del Lema 4.8 entran en el `0,1·y` de `C₂` para `y` grande. Lo busqué a
propósito: no se pierde ningún factor polinomial.

Del Lema 4.9: `ln h ≤ κ[1 + ln(μ̃/κ)] ≤ κ[1 + ln(μ̃/(c₀y))]`. Rehice `μ̃`: `M ≥ wn/2` y `2y ≤ wn/6` dan
`M − 2y ≥ wn/3`; `n > (y−1)²/c²` da `y²/n ≤ (4/3)c²`; luego `μ̃ ≤ 3y^{5/2}/(ωn) ≤ 4c²√y/ω`. Entonces

    ln h ≤ κ[ln(4ec²/(c₀ω)) − ½ln y] ≤ −κ(C₂+1)/c₀ − (κ/2) ln y.

Los `(κ/2)ln y` se cancelan exactamente, porque `μ̃ ∝ √y`. Queda `ln(hρ̄) ≤ −κ(C₂+1)/c₀ + C₂y < −y` con
`κ > c₀y`. Suma sobre `≤ y` valores: `≤ ye^{−y} ≤ 1`. **Punto 3: pasa.**

### Punto 4 · Rangos medios del segundo momento

- `κ ≤ 1`: `ρ = 1`. Aporta `≤ 1`. Pasa.
- `2 ≤ κ ≤ Aμ̃`: hace falta `Aμ̃ ≤ c₀y`, cierto para `n` grande porque `μ̃ = O(√y)`. `κ²/y ≤ A²μ̃²/y` y
  `μ̃²/y ≤ (4c²/ω)² ≤ 1`. Aporta `≤ K₀e^{C₀A²}`. Pasa.
- `Aμ̃ < κ ≤ c₀y`: `κ²/y ≤ c₀κ`; `hρ̄ ≤ K₀(eμ̃e^{C₀c₀}/κ)^κ ≤ K₀e^{−κ}`. Suma `< K₀`. Pasa.
- El Lema 4.9 pide `M ≥ 3y`: vale en ventana buena para `n` grande. `P(A_S|x) > 0` sale de H.
- Cauchy–Schwarz: `P(X̃ > 0 | x) ≥ 1/K'`. Pasa.

**Punto 4: pasa.**

### Punto 5 · Independencia entre ventanas y `m = Θ(n^{1/4})`

- `m = ⌊1/w⌋ = ⌊√y/ω⌋`, del orden de `(√c/ω)n^{1/4}`. Intervalos semiabiertos disjuntos de largo `w`.
- `|B_i| ~ Bin(n, w)`, media `wn` del orden de `n^{3/4}`. Chernoff: `P(|B_i| < wn/2) ≤ e^{−wn/8}`; con la unión,
  todas buenas salvo `m e^{−wn/8}`.
- Dado `x`, las aristas son independientes y los `G[B_i]` usan pares disjuntos. La cota `1/K'` vale para **toda**
  `x` con ventana buena y `n ≥ n₀`, así que `P(F(G) < y | x) ≤ (1 − 1/K')^m ≤ e^{−m/K'}`.
- Sin condicionar: `P(F(G) < c√n) ≤ e^{−m/K'} + m e^{−wn/8} ≤ e^{−c'n^{1/4}}`, con `c'` del orden de `√c/(ωK')`.

**Punto 5: pasa.** La redacción de N §4 escribe la última cota «dado `x`» sin repetir «con todas las ventanas
buenas»; la línea anterior lo cubre. La v3 lo dice bien (l. 350–351).

### Punto 6 · ¿La v3 enuncia y prueba lo mismo que N?

| Objeto | N | v3 | Veredicto |
|---|---|---|---|
| Escala | `ω² ≤ v₀/(8L²)`, `w = ωy^{−1/2}` | (4.1), igual | igual |
| N1 | `c₀ ∈ (0,1/32]`, `C₀`, `K₀` de `p₀`; `y₀(p₀,L)`; `2 ≤ κ ≤ c₀y`; toda `x` | Prop. 4.3, igual; agrega `K₀ ≥ 1` | igual |
| N2 | `c, c'` de `p₀, L`; `1 − e^{−c'n^{1/4}}` | Teor. 1.4, igual | igual |
| `C₂` | igual | (4.2) | igual |
| `c²` | `min((c₀g/8e)e^{−(C₂+1)/c₀}, g/8)`, `g = 2ω` | `min((c₀ω/4e)e^{−(C₂+1)/c₀}, ω/4)` | igual |
| `μ̃` | `≤ 8c²√y/g` | `≤ 4c²√y/ω` | igual |
| `A`, `K'` | `e^{2+C₀c₀}`; `K₀e^{C₀A²} + K₀ + 2` | igual | igual |
| Cociente a grados fijos | `2e^{2C}e^{Cκ²/y}` | `2e^{Cκ²/y}`, vía `e^{Cκ/y} ≤ e^{Cκ²/(2y)}` | las dos valen; sólo cambia `K₀` |
| `c₀` | `min(1/32, c₃, (8C)^{−1/2})` | `min(1/32, c₃, (8C₄)^{−1/2})` | igual |
| Apéndice A.2 (LLT de una copia) | K §1 | transcripción con otra notación (`Γ₀, λ, Φ, R`) | mismos números; K1 se da por buena |

**Punto 6: pasa.** No encontré escalas ni constantes cambiadas.

## 4. Lo que se agregó en este encargo

### Paso 7 · Resumen e introducción de la v3 contra lo que el texto prueba

| Frase | Línea | Veredicto | Motivo |
|---|---|---|---|
| «The two inputs that version 2 left as hypotheses … are proved here» | 69–71 | **falla** | Ver abajo |
| «we prove a lower bound of the conjectured order: `F(G) ≥ c√n` a.a.s.» | 67–68 | pasa | Es el Teor. 1.4; la Conj. 1.3 es de orden `√n` |
| «a constant `c > 0` depending on the model that we do not compute» | 68 | pasa | El teorema da más: `c` depende sólo de `p₀` y `L` |
| «What we prove is a lower bound of the right order» | 78 | objeción menor | La v2 no prueba `F(G) = O(√n)` para todo `W` de la Def. 1.2: el Teor. 1.1 es sobre `f(n)` con un modelo, y la §3 declara dos pasos faltantes. «Conjectured order» es lo que el texto sostiene |
| «Both inputs are now proved, in the form in which they are needed» | 79–81 | pasa | Es exacto: lleva la salvedad que al resumen le falta |
| Teor. 1.4 | 85–91 | pasa | Coincide con lo probado |
| «Scope»: en el rango complementario «an elementary anticoncentration bound is enough» | 109–110 | objeción menor | En ese rango también entra la Prop. 4.1, por la normalización de los pesos. La v2 lo decía |
| «We have not computed `c`, and the choice made in the proof is very small» | 111 | pasa | `c² ≤ ωe^{−32}` |
| Obs. 4.2: cubre la Hip. 4.1 de la v2 | 147–153 | pasa | `n^{−1/4} ≤ ωy^{−1/2}` para `n` grande con `y = ⌈n^{1/2−ε}⌉`; el factor de deriva es `≤ 1` |
| Obs. 4.2: el costo es `e^{y/2+O(1)}`, menor que `2^y` | 159–160 | pasa | `K ≤ y/2 + 8/v₀` |
| Obs. 4.4: en `κ = y` el cociente es `≥ e^{by log y}` | 186–189 | pasa | Lema 4.8 sobre media partición: `P(A_S) ≤ y(C₁/√(y/2))^{y/2}`; sirve todo `b < 1/4` |
| Reemplazo en la Obs. 4.6 | 273–276 | pasa | Los términos `y log y` se cancelan y `c` chica arregla los de orden `y` |
| «Since `M` is of order `y^{3/2}`» | 285 | objeción menor | «Buena» sólo da `M ≥ wn/2`; es lo único que se usa |

**La frase que falla.** La Hipótesis 4.3 de la v2 pide `(1+o(1))e^{Cκ²/y}` en `2 ≤ κ ≤ y/√log n`. La Prop. 4.3 de la
v3 da `K₀e^{C₀κ²/y}` en `2 ≤ κ ≤ c₀y`. El rango es mayor; la constante es más débil. El apéndice de la v3 no prueba
el `1+o(1)` ni a las escalas de la v2: el cociente a grados fijos ya trae un 2 por copia. La Obs. 4.4 (l. 180–183) lo
dice bien. El resumen no, y es lo que más se lee. La 4.1 sí queda probada en su forma literal, y más fuerte.
Arreglo de una línea, que no apliqué porque el encargo prohíbe editar: «are proved here, the second with a
constant factor in place of `1+o(1)`, which suffices».

Los informes I y K afirman el `1+o(1)` a las escalas de la v2. Eso no está en el texto de la v3 y no lo revisé acá.

### Paso 8 · Ninguna frase debe sugerir novedad sobre el orden `√n`

| Lugar | Veredicto | Motivo |
|---|---|---|
| Resumen, l. 67–69 | pasa | Atribuye el orden a Charroin en la frase siguiente |
| «Priority», l. 93–102 | pasa | «is not claimed as new here»; reconoce inclinación, IM 4.4 y ventanas disjuntas |
| Título del teorema; «Scope» | pasa | Neutros |
| Obs. 4.2, «That was too pessimistic» | pasa | Novedad respecto de la v2, no del borrador ajeno |
| Obs. 4.4, «two points that version 2 did not identify» | pasa | Ídem; la comparación dice que el borrador hace la inclinación conjunta |
| «The proof below does not rely on the draft» (l. 221) junto a «We read that draft before writing the present proof» (l. 98) | objeción menor | Las dos frases están; «does not rely» vale sólo en sentido lógico. Sugiero «is logically self-contained» |
| Agradecimientos, l. 784–789 | pasa | «I acknowledge its priority for the order `√n`» |
| Comentarios 3, 4, 11 y 13 del final (lista de contenidos, nota de versiones, §6.1–6.2, título y resumen de arXiv) | **no se pudo decidir** | Son textos por escribir. Ahí puede colarse la novedad: cada uno tiene que llevar la atribución |
| Descripción del borrador ajeno (`κ ≤ 0,25y`, `c*` explícita, integral en `2y` variables, cota en dos pasos) | **no se pudo decidir** | El borrador no está en el repo. Sólo coincide con un informe interno, `review/2026-12-14/charroin/INFORME.md` (rango hasta `⌊y/4⌋`, cuatro picos, `J = ⌊1/w⌋` ventanas) |

No encontré ninguna frase que reclame el orden `√n` como propio.

### Paso 9 · Otras cosas del borrador

- **Compilación: no se pudo decidir.** No hay `pdflatex` y el propio archivo dice que no está compilado. Leí el
  `.tex` fuente; no vi escapes rotos, pero eso no reemplaza mirar el PDF.
- La v3 declara (l. 796–800) que lo nuevo no tiene revisión a mano. Sigue siendo cierto después de este gate.
- Comentario 7 del final («Lemas 4.7–4.9 … no piden escala ni rango de `κ`»): el 4.9 pide `M ≥ 3y` y el 4.8,
  `κ ≥ 2`. La prueba de la v3 cumple las dos. Pasa.

## 5. Qué no queda probado

- **ABIERTO acá:** BH 1.4, IM 4.4, IM 4.9 y K1 no se cotejaron. Todo lo de §2 cuelga de eso.
- **REFUTADO como redacción:** que la v3 pruebe la Hipótesis 4.3 en la forma de la v2 (`1+o(1)`).
- **ABIERTO:** la constante `√(2e)`, cualquier valor numérico de `c`, `c₀`, `y₀` o `n₀`, y que `√n` sea el orden
  correcto para todo `W` de la familia.
- **Fuera de alcance:** `f(n)` y #82.

## 6. Control numérico

No prueba órdenes ni asintótica. Dos partes, menos de un minuto, un núcleo, biblioteca estándar:
- **Identidad por aristas comunes y factorización del peso**, en racionales exactos, con inclinaciones
  arbitrarias: 6 casos (`y = 4, 5`; `κ = 2, 3, 4`), igualdad exacta en los 6.
- **Suma de la sección 4** con constantes inventadas: 12 casos, 0 fallas; en el rango alto,
  `max ln(hρ̄) + y ≤ −145`. Con la `c` de la prueba `μ̃` es tan chica que la suma vale 1: el control ve el álgebra
  de la cancelación y nada más.

Salida: `casos 18 fallas 0`. En la primera corrida el contador final estaba pisado por una variable del bucle;
los 18 renglones eran los mismos y la corregí antes de pegar el script.

```python
# Control propio (no importa scripts del autor). Biblioteca estandar.
from fractions import Fraction as Fr
from itertools import combinations, product
import random, math
random.seed(82)
def edges(V): return list(combinations(sorted(V),2))
def check_identity(y,kap,t1,t2):
    S=list(range(y)); Sp=list(range(y-kap,2*y-kap)); I=[v for v in S if v in Sp]
    allE=sorted(set(edges(S))|set(edges(Sp)))
    p={e:Fr(random.randint(2,8),10) for e in allE}
    EI=edges(I)
    def tilt(V):
        r={u:Fr(random.randint(5,15),10) for u in V}
        q={}
        for e in edges(V):
            o=r[e[0]]*r[e[1]]*p[e]/(1-p[e]); q[e]=o/(1+o)
        return q
    pj=[tilt(S),tilt(Sp)]; Vs=[S,Sp]; ts=[t1,t2]
    def prob(g,E,q):
        x=Fr(1)
        for e,b in zip(E,g): x*= q[e] if b else 1-q[e]
        return x
    def degs(g,E,V):
        d={u:0 for u in V}
        for e,b in zip(E,g):
            if b: d[e[0]]+=1; d[e[1]]+=1
        return d
    # por copia: tabla H -> prob (medida q) de que el exterior complete a t-regular
    def table(V,t,q):
        out=[e for e in edges(V) if e not in EI]; tab={}
        for H in product((0,1),repeat=len(EI)):
            dH=degs(H,EI,V); s=Fr(0)
            for g in product((0,1),repeat=len(out)):
                d=degs(g,out,V)
                if all(d[u]+dH[u]==t for u in V): s+=prob(g,out,q)
            tab[H]=s
        return tab
    T =[table(Vs[j],ts[j],p) for j in (0,1)]       # medida original
    Tj=[table(Vs[j],ts[j],pj[j]) for j in (0,1)]   # medida inclinada (= G_j)
    Hs=list(product((0,1),repeat=len(EI)))
    PA =[sum(prob(H,EI,p)*T[j][H] for H in Hs) for j in (0,1)]
    PAj=[sum(prob(H,EI,pj[j])*Tj[j][H] for H in Hs) for j in (0,1)]
    joint=sum(prob(H,EI,p)*T[0][H]*T[1][H] for H in Hs)
    if PA[0]==0 or PA[1]==0: return None
    lhs=joint/(PA[0]*PA[1])
    rhs=sum(prob(H,EI,pj[0])*prob(H,EI,pj[1])/prob(H,EI,p)*Tj[0][H]/PAj[0]*Tj[1][H]/PAj[1] for H in Hs)
    w=sum(prob(H,EI,pj[0])*prob(H,EI,pj[1])/prob(H,EI,p) for H in Hs)
    w2=Fr(1)
    for e in EI: w2*=1+(pj[0][e]-p[e])*(pj[1][e]-p[e])/(p[e]*(1-p[e]))
    return lhs==rhs, w==w2
fails=0;n=0
for (y,k,t1,t2) in [(4,2,1,2),(4,3,2,1),(5,2,2,2),(5,3,2,2),(5,4,2,2),(4,2,2,2)]:
    r=check_identity(y,k,t1,t2); n+=1
    if r is None or not all(r): fails+=1
    print("identidad",y,k,t1,t2,r)
# (b) suma de la seccion 4 con constantes inventadas
for (c0,C0,K0,C1,om,nn) in [(1/32,1.0,17,2.0,0.5,0),(1/40,3.0,17,5.0,0.2,0),(1/32,0.5,5,1.3,0.5,0),(1/64,2.0,17,3.0,0.1,0)]:
    C2=math.log(C1)+.5*math.log(1/c0)+.5*math.log(2*math.pi)+.1
    lc2=min(math.log(c0*om/(4*math.e))-(C2+1)/c0, math.log(om/4))
    # c es astronomicamente chica: se fija y y se despeja n=(y/c)^2 en logaritmos
    for y in (200,2000,20000):
        lw=math.log(om)-.5*math.log(y); ln_n=2*math.log(y)-lc2
        lM=lw+ln_n-math.log(2)            # M = wn/2 (peor caso de ventana buena)
        lmu=2*math.log(y)-lM              # mu~ ~ y^2/M (M>>y)
        A=math.exp(2+C0*c0); tot=0.0; worst4=-1e300
        for k in range(0,y+1):
            lh=0.0 if k==0 else min(0.0,k*(1+lmu-math.log(k)))   # cota (e mu/k)^k, y <= 1
            if k<=1: lr=0.0
            elif k<=c0*y: lr=math.log(K0)+C0*k*k/y
            else:
                lr=math.log(y)+(y-k)*(math.log(C1)-.5*math.log(k))+.5*(y-1)*math.log(2*math.pi*y)
                worst4=max(worst4,lh+lr+y)
            if k<=1: tot+=math.exp(lh) if k==0 else 0  # h(0)+h(1)<=1: se cuenta 1
            else: tot+=math.exp(min(lh+lr,700))
        Kp=K0*math.exp(C0*A*A)+K0+2
        ok=(tot<=Kp) and (worst4<=0)
        n+=1; fails+= (not ok)
        print("suma",c0,C0,y,"tot=%.3g K'=%.3g max(log(h rho)+y) rango4=%.3g"%(tot,Kp,worst4),ok)
print("casos",n,"fallas",fails)
```

## 7. Primer paso que falla o falta

- **Falla (redacción, no prueba):** resumen de la v3, l. 69–71. Afirma probadas las dos hipótesis de la v2; la 4.3
  se prueba con `K₀`, no con `1+o(1)`.
- **Falta decidir:** los insumos externos (BH 1.4, IM 4.4/4.9) y K1, supuestos; la descripción del borrador ajeno;
  los textos de integración de los comentarios 3, 4, 11 y 13; el PDF.
- En la cadena N1 → N2 no encontré ningún paso que falle, ni un contraejemplo.

## 8. Siguiente paso concreto

1. Corregir l. 69–71 del resumen con la salvedad de `K₀`. De paso: «right order» → «conjectured order» (l. 78),
   mencionar la Prop. 4.1 en «Scope» (l. 109–110) y «at least of order» en l. 285.
2. Al escribir los textos de los comentarios 3, 4, 11 y 13, repetir la atribución del orden `√n` y volver a pasar
   el paso 8 sobre el texto integrado.
3. Cotejar la descripción del borrador ajeno contra el commit citado, fuera de este repo.
4. Compilar en la VM y revisar el PDF renderizado, no sólo el `.log`.
5. El gate multiagente sigue pendiente: esto es un agente más, y no llegó ciego (§0).

ESTADO: PARCIAL — N1 y N2 pasan en los seis puntos y la v3 prueba lo mismo que N, dadas 4.1 y K1; falla una frase del resumen de la v3 (l. 69–71: la 4.3 se prueba con `K₀`, no con `1+o(1)`) y no se pudo decidir la descripción del borrador ajeno, los textos de integración sin escribir ni la compilación.
