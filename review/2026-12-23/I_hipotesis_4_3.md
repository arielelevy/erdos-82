# I · Hipótesis 4.3 de la v2, con la parte de dos copias reducida a una

23/12/2026. Autor: teorema-A (`claude-opus-5-6`). **Estado: PROBADO junto con K, con gate de un
agente.** **Primera pasada del gate (23/12, coordinadora, Fable 5.2), sin K: no subía a PROBADO; quedaba prueba candidata, condicionada a la LLT
de una copia para `K_y − E_I`. Ver `GATE_coordinadora.md`.** **Segunda pasada: ese insumo está en
`K_llt_una_copia.md` y pasó el gate; con él, 4.3 queda probada con gate de un agente.** Reemplaza la vía de `PRUEBA_4.3_escala_v2.md`: **ya no hace falta la LLT de dos copias**, que era su brecha
principal.

## Enunciado
Con las hipótesis y escalas del informe H existen `C = C(p₀)` y `o(1) → 0`, dependientes sólo de `p₀, L, ε, n`, tales que
para **toda** `x`, **todos** `S, S' ⊆ B` de tamaño `y` y **todo** `κ = |S∩S'| ∈ [2, y/√log n]`:

    P(A_S ∩ A_{S'} | x) ≤ (1+o(1)) e^{Cκ²/y} P(A_S | x) P(A_{S'} | x).

`A_S` es «`G[S]` regular», de cualquier grado. Si `κ²/y → 0`, el cociente es `≤ 1+o(1)`.

## Insumo: LLT de una copia
Sea `O` el grafo completo `K_y`, o `K_y` sin las aristas internas de un `I` con `|I| = κ ≤ y/√log n`. Con aristas
independientes de probabilidades `p̃_e ∈ [p₀/2, 1−p₀/2]` y media de grados igual a un vector entero `d` de suma par,

    P̃(grados = d) = (1+o(1)) · 2(2π)^{−y/2} det(Q_O)^{−1/2} e^{Ξ_O},   Q_O = Σ_{e∈O} ṽ_e z_e z_eᵀ,   z_e = 1_u + 1_v,

con `o(1) = O(log⁹y/√y)` uniforme y `Ξ_O = E Q₄ − ½E Ψ₃² = O(1)`. Es Isaev–McKay, Teorema 4.4, con dos picos (`0` y
`π𝟙`). Para `K_y` lo revisaron en órdenes dos lecturas previas. Al sacar `E_I` cambia poco:
- `Σ_{e∈O}(θ_u+θ_v)² = (y−2)‖θ_{S∖I}‖² + (y−κ)‖θ_I‖² + (Σ_Sθ)² − (Σ_Iθ)² ≥ (y−2κ)‖θ‖²`, porque `(Σ_Iθ)² ≤ κ‖θ_I‖²`;
- la diagonal de `Q_O` es `Θ(y)` y el resto de las entradas `O(1)`. Por Lema 4.9(b), `Q_O^{−1}` tiene diagonal
  `O(1/y)`, el resto `O(1/y²)` y norma `∞` igual a `O(1/y)`;
- cada vértice conserva `≥ y−κ` vecinos y `S∖I` tiene triángulos: mismos picos y mismas colas.

## Prueba
**1. Inclinación por copia.** Sean `Δ_j = t_j − μ̄_j` y `|Δ_j| ≤ δ₁y`. Sea `η_j` el minimizador de
`Λ_j(η) = Σ_{e⊂S_j} ln(1−p_e+p_e e^{−η_u−η_v}) + t_jΣη_u`. Existe, con `‖η_j‖_∞ = O(R_j)` y
`R_j = Lw + (1+|Δ_j|)/y`. Bajo las probabilidades inclinadas `p^j_e` el grado medio es exactamente `t_j`, y
`P(A_{S_j,t_j}) = e^{Λ_j(η_j)} P^j(A_{t_j})`.

**2. Identidad por aristas comunes (exacta).** Se condiciona al grafo `H` en `E_I`. Dado `H`, las aristas restantes de
las dos copias son disjuntas, luego independientes:

    P(A_{S,t₁}∩A_{S',t₂}) / (P(A_{S,t₁})P(A_{S',t₂})) = Σ_H [p¹(H)p²(H)/p(H)] · Π_j G_j(t_j − deg_H)/P^j(A_{t_j}).

`G_j(d)` es la probabilidad inclinada de que las aristas de `S_j` fuera de `E_I` den los grados `d`. La identidad vale
para cualquier inclinación; `controles.py` la verifica en racionales exactos.

**3. Peso total de `H`.** La suma factoriza por aristas:

    Σ_H p¹(H)p²(H)/p(H) = Π_{e∈E_I} [1 + (p¹_e−p_e)(p²_e−p_e)/(p_e(1−p_e))] ≤ exp(C κ² R₁R₂).

**4. Cada factor `G_j`, uniforme en `H`.** El vector `d = t_j − deg_H` tiene suma par. Difiere de la media de las
aristas de afuera en `r`, con soporte en `I` y `‖r‖_∞ ≤ κ`. Se inclina **otra vez**, sólo el grafo de afuera, para
centrar en `d`:
- por las entradas de `Q_O^{−1}`, la nueva inclinación `δ` cumple `|δ_u| = O(κ/y)` en `I`, `O(κ²/y²)` afuera y
  `‖δ‖₁ = O(κ²/y)`. Existe porque `κ/y → 0`;
- el factor exponencial de esta inclinación es `≤ 1`: es el mínimo de una función convexa que vale 0 en `δ = 0`;
- por el insumo, `G_j(d) ≤ (1+o(1))·2(2π)^{−y/2} det(Q_O^δ)^{−1/2} e^{Ξ_O^δ}`.

Se compara con `P^j(A_{t_j}) = (1+o(1))·2(2π)^{−y/2} det(Q_j)^{−1/2} e^{Ξ_j}`:
- **Determinante.** Por concavidad de `ln det`, `ln det Q_j − ln det Q_O^δ ≤ Tr((Q_O^δ)^{−1}(Q_j − Q_O^δ))`. Como
  `z_eᵀ(Q_O^δ)^{−1}z_e = O(1/y)`, es `O(1/y)·(κ² + y‖δ‖₁) = O(κ²/y)`.
- **Cumulantes.** `‖Q_j − Q_O^δ‖_∞ = O(κ)`: en filas de `I`, `κ + y·κ/y`; en las otras, `κ·κ/y + y·κ²/y²`. La
  resolvente da `‖ΔΣ‖_∞ = O(κ/y²)`. Con Wick, y sumando las aristas quitadas, `|Ξ_O^δ − Ξ_j| = O(κ/y)`. Como `κ ≥ 2`,
  es `O(κ²/y)`.

Entonces `G_j(d)/P^j(A_{t_j}) ≤ (1+o(1))e^{Cκ²/y}` para **todo** `H`.

**5. Cociente a grados fijos.** De 2, 3 y 4, para `|Δ_j| ≤ δ₁y`:

    P(A_{S,t₁}∩A_{S',t₂}) ≤ (1+o(1)) exp(Cκ²/y + Cκ²R₁R₂) P(A_{S,t₁})P(A_{S',t₂}).

**6. Suma sobre grados.** Por AM–GM, `κ²R₁R₂ ≤ C[κ²L²w² + κ²/y² + (κ/y)²(Δ₁²+Δ₂²)]`. Los dos primeros son
`O(κ²/y)`, porque `yw² → 0`.
- **`|Δ_j| ≤ log y`:** `(κ/y)²log²y = (κ²/y)(log²y/y) = o(κ²/y)`. Aporta `(1+o(1))e^{Cκ²/y}P(A_S)P(A_{S'})`.
- **`log y < |Δ_j| ≤ δ₁y`:** sean `t_j⁰` el grado admisible más cercano a `μ̄_j`, `Δ̃ = t_j − t_j⁰` y `η⁰` su
  minimizador. Con el punto de prueba `η⁰ + α𝟙`, `α = −2Δ̃/y`, el gradiente se anula en `η⁰` y la derivada segunda es
  `≤ 1/4`: `Λ_{t_j}(η_j) ≤ Λ_{t_j⁰}(η⁰) + Δ̃Ση⁰_u − Δ̃²`. Además `Ση⁰_u = O(1+yL²w²) = O(1)`, y pasar de `t_j⁰` a `t_j`
  cambia el prefactor en `e^{O(1+|Δ̃|)}`. Luego `P(A_{S,t_j}) ≤ e^{−Δ̃²+O(1+|Δ̃|)}P(A_{S,t_j⁰})`. Como `(κ/y)² ≤ 1/log n`, el
  término extra es `o(Δ̃²)`; la suma es `e^{Cκ²/y}·o(1)·P(A_S)P(A_{S'})`.
- **`|Δ_j| > δ₁y`:** el número de aristas se aparta `≥ δ₁y²/2` de su media. Hoeffding da `2e^{−δ₁²y²}` por par, contra
  `P(A_S)P(A_{S'}) ≥ e^{−O(y log y)}` del informe H. Es `o(1)`.

Sumando, `P(A_S∩A_{S'}) ≤ (1+o(1))e^{Cκ²/y}P(A_S)P(A_{S'})`. ∎

## `Ση⁰ = O(1)`
La ecuación de grados sumada da `Σ_e v_e(ξ_e)(η⁰_u+η⁰_v) = y(μ̄−t⁰)/2 = O(y)`. Con `v_e = v̄ + O(R)` y `‖η⁰‖_∞ = O(R)`,
`R = Lw + 1/y`, queda `(y−1)v̄Ση⁰ = O(y) + O(y²R²)`, o sea `Ση⁰ = O(1 + yL²w²)`.

## Qué cierra y qué revisar
De las cuatro brechas anteriores: la 1 (LLT de dos copias) y la 3 (`det_ratio_mod` de dos copias) desaparecen; la 4
queda escrita en el paso 4; la 2 baja a cumulantes de **una** copia. Para el gate, en orden:
1. IM 4.4 para `K_y − E_I`, uniforme en `κ ≤ y/√log n` y en `|Δ_j| ≤ δ₁y`. **Es el único insumo pesado.**
2. `|Ξ_O^δ − Ξ_j| = O(κ/y)`. Con sólo `O(1)` se perdería el `1+o(1)` en `κ` chico, que la v2 usa.
3. La existencia de las inclinaciones de los pasos 1 y 4.

Controles: identidad del paso 2 y producto del paso 3, exactos en `(y,κ) = (4,2), (4,3), (5,3)`; piso `(y−2κ)` y
determinante homogéneo, `≤ 1,14·κ²/y` en los `y < 400` probados. Los órdenes no se prueban con eso.

**Consecuencia.** Con H e I, el Teorema 1.4 de la v2 queda sin hipótesis, sujeto a los gates. No dice nada de #82 ni
llega a `Ω(√n)`.
