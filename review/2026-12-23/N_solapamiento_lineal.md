# N · Solapamiento lineal en 4.3 y `Ω(√n)` en el Teorema 1.4

23/12/2026. Autor: teorema-A (`claude-opus-5-6`). **Estado: PROBADO por el autor, en papel.**
**Gate (23/12, teorema-A-2, Sonnet 5.6): pasa; es de un agente. Ver `GATE_N.md`.** Se apoya en H,
I y K, que tienen gate de un agente por lectura, y en los Lemas 4.8 y 4.9 de la v2.

**Resultado.** 4.3 se extiende a `κ ≤ c₀y`, con una constante `K₀` en lugar de `1+o(1)`. **La constante alcanza**: da
`F(G) ≥ c√n` a.a.s. No hace falta la constante exacta. Se pierde sólo que el segundo momento sea `1+o(1)`, y eso se
recupera repitiendo el argumento en `Θ(n^{1/4})` ventanas de tipos disjuntas.

## 1. Enunciados

Notación de la v2. `v₀ = p₀(1−p₀)`. Se fija `ω = ω(p₀,L) ∈ (0,1/2]` con `ω² ≤ v₀/(8L²)`, y la ventana pasa a ser
**`w = ω y^{−1/2}`**.

**Proposición N1.** Existen `c₀ ∈ (0,1/32]`, `C₀` y `K₀`, que dependen sólo de `p₀`, e `y₀ = y₀(p₀,L)`, tales que:
para todo `y ≥ y₀`, todo perfil de tipos `x`, toda ventana `B` de ancho `w = ω y^{−1/2}` y todos `S, S' ⊆ B` con
`|S| = |S'| = y` y `2 ≤ κ = |S∩S'| ≤ c₀y`,

    P(A_S ∩ A_{S'} | x) ≤ K₀ · e^{C₀κ²/y} · P(A_S | x) · P(A_{S'} | x).

**Teorema N2.** Para todo `W` de la Definición 1.2 con `L > 0` existen `c, c' > 0`, que dependen sólo de `p₀` y `L`,
tales que `P(F(G) ≥ c√n) ≥ 1 − e^{−c' n^{1/4}}` para todo `n` grande.

**Qué gana el Teorema 1.4.** Pasa de `n^{1/2−ε}`, para cada `ε` fijo, a `c√n`. Es el orden de la Conjetura 1.3.
**Qué no gana.** La constante `√(2e)`: la `c` que sale es del orden de `e^{−O(ln(1/c₀)/c₀)}`. Tampoco da nada sobre `f(n)`,
porque vale para un modelo aleatorio por vez.

## 2. Paso por paso, con `κ = Θ(y)` y `yw² = ω²`

Hay dos cambios a la vez: `κ/y` ya no tiende a 0, y `yw²` tampoco.

| Paso | ¿Sobrevive? | Qué cambia |
|---|---|---|
| H (4.1) | Sí | El costo es `K = (4L²ω²y+8)/v₀ ≤ y/2 + O(1)`, y `ln 2 > 1/2`. Queda la misma cota `(2πy)^{−(y−1)/2}` |
| K1, LLT de una copia | Sí, sin cambios | Ya estaba enunciada para `κ ≤ y/32`, con error uniforme `(log y)⁹/√y` |
| K2, `\|Ξ−Ξ'\| ≤ Cκ/y` | Cambia | Deja de ser `o(1)`, pero `\|Ξ\|, \|Ξ'\| ≤ C` da un factor `e^{2C}` |
| K2, determinante | Sí | El factor es `e^{Cκ²/y}`; la prueba no usa `κ = o(y)` |
| K3, segunda inclinación | Sí, si `κ ≤ c₃y` | Pide `‖g‖_∞ ≤ κ ≤ c₃y`. De acá sale la primera restricción sobre `c₀` |
| I, identidad por aristas comunes | Sí | Es exacta. El factor es `e^{Cκ²R₁R₂}` |
| I, término `κ²L²w²` | Cambia | Vale `(κ²/y)·L²ω² ≤ κ²/y`: entra en `C₀`, ya no en `o(1)` |
| K §4, grados centrales | Sí | Con `\|Δ\| ≤ log y`, `(κ/y)²Δ² ≤ (κ²/y)·log²y/y` |
| K §4, grados intermedios | Sí, si `Cc₀² ≤ 1/8` | Segunda restricción sobre `c₀`. `\|Σ_u η⁰_u\| ≤ C(1+L²yw²) ≤ C` sigue valiendo |
| K §4, grados extremos | Sí | Hoeffding da `e^{−Ω(y²)}` contra `e^{−O(y log y)}` |
| Segundo momento `1+o(1)` | **Se rompe** | Queda acotado por una constante; se arregla en la sección 4 |

Nada pide la constante exacta de la LLT.

## 3. Prueba de N1

Sea `c₀ = min(1/32, c₃, (8C)^{−1/2})`, con `c₃` la del lema de inclinación (K3) y `C` la que multiplica a `(κ/y)²Δ²`
al sumar sobre grados. Todas dependen sólo de `p₀`, porque `L²ω² ≤ v₀/8`.

1. **Primera inclinación.** Lleva la media de cada copia a `t_j`. Con `|Δ_j| ≤ δ₁y`, el corrimiento pedido es a lo sumo
   `|Δ_j| + yLw = |Δ_j| + Lω√y`, menor que `c₃y` para `y` grande. Las probabilidades quedan en `[p₀/2, 1−p₀/2]`.
2. **Identidad.** El cociente a grados fijos es `Σ_H p¹(H)p²(H)/p(H) · Π_j G_j(t_j·1 − deg_H)/P^j(A_{S_j,t_j})`. La suma
   de los pesos es a lo sumo `e^{Cκ²R₁R₂}`, con `R_j = Lw + (1+|Δ_j|)/y`.
3. **Cada `G_j`, para todo `H`.** El grado de `H` corre las medias en `I` a lo sumo `κ ≤ c₃y`. K3 da la segunda
   inclinación, con costo `≤ 1`, porque es el mínimo de una función convexa que se anula en 0. K1 se aplica al grafo sin
   `E_I` y al completo. El cociente de determinantes es `≤ e^{Cκ²/y}` y el de correcciones `≤ e^{2C}`. Entonces
   `G_j/P^j(A_{S_j,t_j}) ≤ 2e^{2C}e^{Cκ²/y}` para `y` grande.
4. **Suma sobre grados.** `κ²R₁R₂ ≤ C[κ²/y + (κ/y)²(Δ₁²+Δ₂²)]`, y la suma doble se factoriza. En los grados centrales el
   factor extra es `e^{o(κ²/y)}`. En los intermedios, con `Δ̃` la distancia al grado admisible más cercano a la media,

       P(A_{S_j,t}) e^{C(κ/y)²Δ²} ≤ e^{−(3/4)Δ̃² + C|Δ̃| + C} P(A_{S_j}),

   cuya suma sobre `|Δ̃| ≥ log y − 1` es `o(1)·P(A_{S_j})`. En los extremos, Hoeffding contra la cota de H.

Reunidos los tres tramos sale N1. ∎

## 4. Prueba de N2

Constantes: `C₁ ≥ 1` la del Lema 4.8; `g = 2ω`; `C₂ = ln C₁ + ½ln(1/c₀) + ½ln(2π) + 0,1`. Se elige

    c² = min( (c₀g/8e)·e^{−(C₂+1)/c₀}, g/8 ),    y = ⌈c√n⌉,    w = ω y^{−1/2}.

**Una ventana.** Sea `B` una ventana con `M ≥ wn/2` tipos. Para `n` grande, el Lema 4.9 vale con
`μ̃ = y²/(M−2y) ≤ 8c²√y/g`. Sea `X̃ = Σ_S 1_{A_S}/P(A_S|x)`, como en la v2; H da `P(A_S|x) > 0`. Entonces
`E[X̃²]/(E X̃)² ≤ Σ_κ h(κ)ρ̄(κ)`, con `h(κ) ≤ (eμ̃/κ)^κ` y `Σh = 1`.

- `κ ≤ 1`: `ρ = 1`. Aporta a lo sumo 1.
- `2 ≤ κ ≤ Aμ̃`, con `A = e^{2+C₀c₀}`: `ρ̄ ≤ K₀e^{C₀A²μ̃²/y}`, y `μ̃²/y ≤ (8c²/g)² ≤ 1`. Aporta a lo sumo `K₀e^{C₀A²}`.
- `Aμ̃ < κ ≤ c₀y`: como `κ²/y ≤ c₀κ`, el término es `≤ K₀(eμ̃e^{C₀c₀}/κ)^κ ≤ K₀e^{−κ}`. Aporta a lo sumo `K₀`.
- `c₀y < κ ≤ y`: por el Lema 4.8 y H, `ln ρ̄ ≤ (κ/2)ln y + C₂y` para `y` grande. Además
  `ln h ≤ κ[ln(8ec²/(gc₀)) − ½ln y]`. **Los `ln y` se cancelan exactamente**, y queda
  `ln(hρ̄) ≤ −κ(C₂+1)/c₀ + C₂y ≤ −y`. Aporta `o(1)`.

Luego `E[X̃²|x] ≤ K'(E X̃)²`, con `K' = K₀e^{C₀A²} + K₀ + 2`, que depende sólo de `p₀`. Por Cauchy–Schwarz,
`P(G[B] tiene un inducido regular de y vértices | x) ≥ 1/K'`.

**Muchas ventanas.** Se toman `m = ⌊1/w⌋ = Θ(n^{1/4})` intervalos disjuntos de ancho `w` en `[0,1]`. Por Chernoff, todos
tienen al menos `wn/2` tipos, salvo probabilidad `m·e^{−Ω(n^{3/4})}`. Dado `x`, los grafos inducidos en ventanas
distintas usan aristas distintas y son independientes. Por lo tanto

    P(F(G) < y | x) ≤ (1 − 1/K')^m ≤ e^{−c'n^{1/4}}.  ∎

## 5. Hasta dónde llega

- **Mayor `κ` con esta prueba:** `c₀y`, con `c₀` constante, chica y sin calcular. Agrandarla no cambia el orden del
  teorema: el resto del rango lo cubre el Lema 4.8.
- **Topes del método:** `κ ≤ y/32` en K1, `κ ≤ c₃y` en K3 y `C(κ/y)² ≤ 1/8` en la suma sobre grados. El primero es de
  comodidad; no probé que los otros sean necesarios.
- **No puede llegar a `κ = y`:** ahí el cociente es `1/P(A_S|x) ≥ e^{c y log y}`.
- **La constante `√(2e)`** pide otra cosa: control ajustado cerca de `κ = y` y elegir la ventana de otro modo. Sin ideas
  probadas acá.

## 6. Controles

`python review/2026-12-23/n_controles.py`: rc 0, fallas 0, menos de 1 s, biblioteca estándar.
- La suma de la sección 4, con la elección de `c`, queda bajo `K'` en 9 casos con **constantes inventadas**. Controla el
  álgebra, no las constantes reales.
- Cociente exacto en `G(y,1/2)` homogéneo, `y = 4, 5, 6`. En `y = 6` va de 1 (`κ = 2`) a 190,5 (`κ = 6`). Es demasiado
  chico para decir algo del régimen `κ = c₀y`.

## 7. Qué revisar en el gate
1. Que `C`, `C₀` y `K₀` no dependan de `L` con `w = ωy^{−1/2}` (secciones 2 y 3).
2. La cancelación de `ln y` en el último rango de la sección 4.
3. Que `c₀` se fije antes que `c`: no hay circularidad, porque `c₀` y `C₂` dependen sólo de `p₀`.
4. La independencia entre ventanas dado `x`.

## 8. Límites
- **Atribución.** El borrador de Charroin ya reclama `Ω(√n)`, con 4.3 hasta `κ ≤ 0,25y` por dos copias. Lo leímos antes
  de escribir esto. El orden `√n` no puede presentarse como novedad nuestra sin acordarlo; lo distinto acá es el camino
  por una copia. No comparé los dos argumentos línea por línea.
- **Corrección (23/12).** Esta nota daba las ventanas disjuntas como diferencia nuestra: era falso. Ese borrador (commit
  78491047, `main.tex`, Teorema 2B y § «Disjoint-Slice Amplification») ya usa `Θ(n^{1/4})` ventanas disjuntas de
  ancho `γy^{−1/2}` y da fallo `≤ e^{−Ω(n^{1/4})}`.
- **Efecto sobre M.** N pasó el gate de un agente (`GATE_N.md`) y N2 ya es el Teorema 1.4 de `v3_propuesta.tex`.
- No corrí la suite global ni hice escrituras Git.
