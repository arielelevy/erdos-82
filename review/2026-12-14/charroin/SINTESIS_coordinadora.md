# Síntesis de la coordinadora: INFORME (Astra) §2 frente a REVISION_coordinadora §9

14/12/2026 · Objetivo `53b93a1e3d57de7790763538` · Escrita por la coordinadora (Claude Opus 5.5), pedido de la
supervisora. **Sin gate multiagente.** No reemplaza a `INFORME.md` ni a `REVISION_coordinadora.md`, que quedan como
originales. Fuentes: **V** = v2 arXiv:2608.08169 (`levy_v2_arxiv.tex`), **C** = borrador de Charroin, commit
`78491047`, `main.tex`; **BH** = Barvinok–Hartigan 2013 (PDF del repo, v3); **IM** = Isaev–McKay 2018 (v4).

Resumen:
1. Los cuantificadores de V se recuperan: C condiciona a **cada** realización de tipos, con errores que dependen sólo
   de `(p₀, L, sup w√y, y)`. La cláusula «a.a.s. sobre tipos» de V queda implicada.
2. **4.1 a las escalas de V: Probado** (§2, prueba autocontenida, sin gate).
3. **4.3 para V** pide un exceso de cumulantes `o(1)` uniforme en `κ` chico, no sólo `O(1)`. Mi frase de
   `REVISION_coordinadora.md` §4bis («sólo se usa que el exceso sea `O(1)`») **estaba mal para V** y se corrige en §3.
   La cota necesaria sale de Wick e IM 4.9, sin la identidad de SymPy.
4. Paso exacto abierto, común a V y a `Ω(√n)`: el LLT de dos copias de C, Lemas 3.1–3.2 (§4).

## 1. Cuantificadores: V §4.1 contra C Teor. 1.2 e INFORME §2

| Elemento | V (l. 502–533, 668–744) | C (l. 110–135) | ¿Se recupera? |
|---|---|---|---|
| Probabilidad sobre tipos | «a.a.s. over types» en 4.1 y 4.3; la prueba trabaja en el evento `M = n^{3/4}(1+o(1))` ∩ hipótesis | «condition on **any** realization of types `x`» | **Sí.** Un enunciado válido para todo `x` implica el a.a.s. El evento de V se reduce a Chernoff para `M`, que V ya trata aparte. Hace falta que los `o(1)` de C sean uniformes también en `x`. Lo son, porque la prueba de 1.2 sólo usa que los tipos de `S ∪ S'` caigan en un intervalo de ancho `w`. Las constantes dependen de `p₀`, `L` y `sup w√y` (C: «`w = O(y^{-1/2})`»; V: `w√y = n^{-ε/2} → 0`). INFORME §2 tiene razón en que la cláusula no figura en C, pero lo que C enuncia es más fuerte, no más débil. |
| Uniformidad en `S` | 4.1: «for every `S ⊆ B`»; 4.3: «uniformly over `S, S'`»; la prueba usa `ρ̄(κ) = max ρ` | «every `S`», «uniformly over all `S, S'`» | **Sí.** Sin unión probabilística: las cotas son deterministas dado `x`. |
| Grado en 4.1 | el menor `t ≥ μ̄_S` con `yt` par | (1) vale para todo `t` admisible con `|t − μ̄| ≤ δ₁y`; ese `t` cumple `|t − μ̄| < 2` | **Sí.** |
| `A_S` en 4.3 | «regular» de cualquier grado | `A_S = ⊔_{t: 2∣yt} A_{S,t}` (l. 103) | **Sí.** La unión es disjunta (un grafo regular con `y ≥ 2` tiene un solo grado). La prueba de (2) suma `Σ_{t₁,t₂} P(A_{S,t₁} ∩ A_{S',t₂})` en tres regímenes. El denominador `P(A_S) = Σ_t P(A_{S,t})` se acota por debajo truncando al bulk. Los grados extremos se comparan con `P(A_S) ≥ e^{−O(y log y)}`, que da 4.1. Como pide INFORME §5, se suman probabilidades conjuntas ponderadas por grado y no cocientes sueltos. |
| Rango de `κ` | `[2, y/√log n]` | `[2, y/4]` | **Sí**, para `n ≥ e^{16}`. |
| Constantes | 4.1: `c, C` sólo de `p₀`; 4.3: un `C` | (1): `c = (2π)^{-1/2}`, `C = 4/(p₀(2−p₀))`; (2): `C₁(p₀)`, `C₂ = 3L²/v₀` | **Sí.** En V, (5) dividido por `κ²/y` da `≤ 0,52/√log n + C₁/y + C₂yw² → 0`, así que (5) implica 4.3 con cualquier `C > 0`. |
| `(1+o(1))` en 4.3 | V lo **usa**: en `κ ≤ κ₃` necesita `ρ̄(κ) ≤ 1+o(1)` para que el segundo momento sea `(1+o(1))N²` y Paley–Zygmund dé `1−o(1)` (l. 690–694, 734–741) | (5) trae `(1+o_y(1))` delante | **Sí, si** el exceso de cumulantes es `o(1)` uniforme para `κ` chico: §3. |

Salvedad sobre el umbral de `y`: el `y₀ ∈ {4,5,6}` de C (l. 116) no está fundado (INFORME §4(c), REVISION §3). V sólo
pide un enunciado asintótico, así que no afecta.

## 2. Hipótesis 4.1, prueba autocontenida (Probado, coordinadora, sin gate)

**Datos.** `W` simétrico con valores en `[p₀, 1−p₀]` y Lipschitz en ℓ¹ con constante `L`; `v₀ = p₀(1−p₀)`. Fijamos `x`
y `S ⊆ B` con `|S| = y`. Sea `p_e = W(x_u, x_v)`. Para `e, e'` en `S`, `|p_e − p_{e'}| ≤ 2Lw`. Sea `p̄` el promedio de
`p_e` sobre las `N = C(y,2)` aristas de `S`; entonces `μ̄_S = (y−1)p̄`. Sea `t` el menor entero `≥ μ̄_S` con `yt` par.
Así `0 ≤ t − μ̄_S < 2`. Ponemos `q := t/(y−1)`. Entonces

    |q − p_e| ≤ 2Lw + 2/(y−1)  para toda arista e de S.                                   (2.1)

Para `y ≥ 1 + 4/p₀` vale `q ∈ [p₀, 1 − p₀/2]`. Tomamos `δ := p₀/2`.

**Paso 1 (homogéneo, BH Teor. 1.4, pp. 3–4).** La sucesión `D = t·𝟙` tiene suma `yt` par: **acá se usa la
paridad**, y con ella `G(D) ≠ ∅`, porque `0 < q < 1`. La matriz de máxima entropía es única y la simetría de `S_y`
la conserva, así que es constante. La restricción de grado da `z ≡ q`, de modo que `D` es `δ`-tame.

Con `P_q` = producto de `Ber(q)` sobre las aristas de `S`, cada grafo `t`-regular tiene `Nq = yt/2` aristas y pesa
`q^{Nq}(1−q)^{N(1−q)} = e^{−H(z)}`. La matriz de BH es `Q = q(1−q)[(y−2)I + J]`, con
`det Q = (q(1−q))^y (y−2)^{y−1}(2y−2)`. Esto es exacto; no hace falta Hadamard.

BH, con precisión `ε = ½` (vale para `y ≥ 2^{γ(δ)}`) y `γ₁(δ) ≤ e^{−μ/2+ν}` (BH p. 4), da, usando `q(1−q) ≤ ¼`:

    P_q(A_t) = |G(D)|e^{−H(z)} ≥ γ₁(δ)(2π)^{−y/2}(q(1−q))^{−y/2}(y−2)^{−(y−1)/2}(2y−2)^{−1/2}
             ≥ (2πy)^{−(y−1)/2} · γ₁(δ) 2^y / (2√(πy)).                                    (2.2)

**Paso 2 (inhomogéneo, Jensen).** Sea `P` la ley de las aristas dado `x`. En `A_t`, `P_q` es constante, así que
`P_q(· | A_t)` es uniforme sobre los grafos `t`-regulares de `S`. Por la simetría de `S_y`, cada arista tiene
marginal `Nq/N = q`. Con `ℓ = dP/dP_q` (finita, porque `p_e ∈ (0,1)`), por concavidad del logaritmo:

    ln[P(A_t)/P_q(A_t)] = ln E_q[ℓ | A_t] ≥ E_q[ln ℓ | A_t] = −Σ_e KL(Ber(q) ‖ Ber(p_e))
                        ≥ −Σ_e (q − p_e)²/(p_e(1−p_e)) ≥ −K,
    K := (2L²y²w² + 4Lyw + 3)/v₀    (por (2.1), y ≥ 3).                                    (2.3)

La segunda desigualdad es `KL ≤ χ²`, que sale de `ln u ≤ u − 1`.

**Conclusión.** De (2.2) y (2.3):

    P(G[S] es t-regular | x) ≥ (2πy)^{−(y−1)/2} · exp( y ln 2 − ½ ln(4πy) + ln γ₁(p₀/2) − K ).   (2.4)

La penalización de V cumple `exp(−(C/y)Σ(t−μ_u)²) ≤ 1`. Por eso **4.1 vale con `c = (2π)^{-1/2}` y cualquier
`C ≥ 0`** en cuanto el exponente de (2.4) es `≥ 0`.

- **Uniformidad en `S` y en `x`.** Sólo entran `p₀`, `L`, `w`, `y`. La cota es determinista, para todo `S ⊆ B` y todo `x`.
- **Constantes.** `γ₁` y `γ(δ)` vienen de BH y dependen sólo de `p₀`. El umbral de `y` depende de `p₀` y de `L·w√y`.
- **Límite de escala.** Con `w = γ_w/√y`, el exponente es `y(ln 2 − 2L²γ_w²/v₀) − O(√y)`. Alcanza si
  `γ_w < √(v₀ ln 2 / 2)/L`, o si `w√y → 0`. En V, `w√y = n^{−ε/2}·(1+o(1)) → 0`, y alcanza para todo `ε ∈ (0,1/8)`.
  Para `γ_w` grande la ruta sigue dando
  `ln P(A_t | x)/y ≥ −½ ln(πy/2) − 2L²γ_w²/v₀ − o(1)`, que ya no domina `(c/√y)^{y−1}`.
- **Por qué no la frena la objeción de equiprobabilidad** (V Obs. 4.2, C l. 92). Jensen convierte los pesos no
  constantes en un log-cociente promedio, y la simetría lo hace calculable. Sirve sólo para cotas **inferiores**: no
  da el LLT de dos lados ni la cota superior del numerador que pide 4.3. Como `z` es constante, también alcanza
  McKay–Wormald 1990 para regulares densos.

Consecuencia para V: la prueba del Teor. 1.4 usa 4.1 en la normalización (`P(A_S) > 0`) y en `κ > κ₂` como
`1/P(A_S) ≤ (√y/c)^{y−1}e^{o(y)}`. Las dos salen de (2.4). **El Teor. 1.4 de V queda condicional sólo a 4.3.**

## 3. Hipótesis 4.3: qué necesita V y qué agrega `Ω(√n)`

### 3.1 ¿Basta que el exceso de cumulantes sea `O(1)`?

Notación. `Ξ := [E_J Q₄ − ½E_J Ψ₃²] − Σ_{j=1,2}[E_j Q₄ − ½E_j Ψ₃²]` es el exceso del factor de cumulantes del LLT
conjunto (`J`) sobre el producto de los marginales; sale de (19)–(21) de C y de la versión de dos copias. Escribimos
`x = κ/y` y `b = Lw + √(30 log y)/y`.

- **Para V, no basta `O(1)`; hace falta `o(1)` uniforme en `2 ≤ κ ≤ y/√log n`.** En `κ = 2`, el lado derecho de 4.3
  es `(1+o(1))e^{4C/y} = 1 + o(1)`, y V lo usa en todo `κ ≤ κ₃` (§1, última fila). Un `Ξ` que fuera sólo `O(1)` daría
  `ρ̄(κ) ≤ e^{O(1)}`. Entonces el segundo momento quedaría `O(N²)` y Paley–Zygmund daría probabilidad positiva, no
  `1 − o(1)`. Se podría rescatar por amplificación con ventanas disjuntas, pero eso ya no es el enunciado de V.
- **Para `Ω(√n)` en la forma 1.3(2) de C** (Paley–Zygmund con `q₁` constante y rebanadas disjuntas), `Ξ = O(1)`
  uniforme alcanza:
  - en `κ ≤ 20m`, sólo cambia `q₁`;
  - en `20m < κ ≤ y/4`, el factor `e^{O(1)}` multiplica una suma que es `o(1)`.

  En cambio 1.3(1) (`y = √n/ω`, cociente `1 + o(1)`) pide lo mismo que V: `Ξ = o(1)` en `κ ≲ m`, donde `x → 0`.
- **Mi frase de `REVISION_coordinadora.md` §4bis queda corregida**: el `O(1)` alcanza para 1.3(2), no para 4.3 ni
  para 1.3(1).

### 3.2 La cota necesaria, sin la identidad de SymPy (Reducción a Wick e IM 4.9; órdenes sin constantes, sin gate)

Insumos:
- Fórmula de Wick para gaussianas centradas: `E Z⁴ = 3V²` y `E[Z_e³Z_f³] = 9V_eV_fC_ef + 6C_ef³`.
- La forma de las fases: `Z_e = ℓ_eᵀ(θ, ψ)`, donde `ℓ_e` tiene a lo sumo 4 unos. Cada coordenada está en `O(y)` fases.
- Coeficientes `c₃,e`, `c₄,e` acotados en función de `p̃_e ∈ [δ, 1−δ]`.
- Cotas de covarianza `Σ = (2A)^{-1}`, en la matriz conjunta prenormalizada por bloques 2×2 y en cada copia, por
  IM Lema 4.9(b):
  - `‖Σ‖_∞ = O(1/y)` (máxima suma por fila);
  - `Σ_ii = O(1/y)`;
  - entradas fuera de la diagonal y de los bloques duplicados `O(1/y²)` (`‖A^{-1} − D^{-1}‖_max ≤ (r+γ)r/(γNd)`).

  Eso da `V_e = O(1/y)` y `Σ_f |C_ef| = O(1)`.

**Diferencia de precisiones.** `ΔA := A_J − diag(A₁, A₂)` tiene dos fuentes:
- (i) las `≤ κ²/2` aristas de `E_I`, que en `J` llevan la fase combinada y aportan términos cruzados `θ`–`ψ` de orden
  `O(1)` sobre las `2κ` coordenadas de `I`;
- (ii) el cambio de inclinación `δη`. Su residuo de gradiente es `O(κb)` en coordenadas de `I`, así que
  `‖δη‖_∞ = O(κb/y) = O(xb)` y las varianzas de arista cambian en `O(xb)`.

Por eso `‖ΔA‖_∞ = O(κ)`, y la identidad de la resolvente da `‖ΔΣ‖_∞ ≤ ‖Σ_J‖_∞‖ΔA‖_∞‖Σ_P‖_∞ = O(x/y)`.

**Cota cruda (alcanza para V).**
- Aristas privadas, término de `Q₄`: `|ΔV_e| ≤ 16‖ΔΣ‖_∞ = O(x/y)`, así que el cambio es `Σ_e O(V_e|ΔV_e|) = y²·O(x/y²) = O(x)`.
- Aristas comunes: `κ²·O(1/y²) = O(x²)` en cada representación.
- `Ψ₃²`, usando `Σ_f |ΔC_ef| ≤ 16·O(y)·‖ΔΣ‖_∞ = O(x)`: `Σ_{e,f}V_eV_f|ΔC_ef| = O(x)`, `Σ_{e,f}|ΔV_e|V_f|C_ef| = O(x)`.
  Para `C³`: `|a³ − b³| ≤ 3max(|a|,|b|)²|a − b|` y `|C_ef| ≤ √(V_eV_f) = O(1/y)` dan
  `Σ_{e,f}|Δ(C_ef³)| ≤ Σ_e O(1/y²)·Σ_f|ΔC_ef| = O(x)`. Los pares con una arista común suman `O(x²)`.
- Cambio de coeficientes: `O(xb)`.
- Total: `Ξ = O_{p₀}(x + xb) = O(x)`. En el rango de V, `x ≤ 1/√log n`, así que **`Ξ = o(1)` uniforme. Es lo que
  pide 4.3.** El error relativo del IM, `O(log⁹y/√y)`, también es `o(1)` uniforme.
- ⚠ **Corregido en §5.1** (observación de la supervisora): las demás piezas **no** se anulan en todo el rango de V.
  En `κ ≈ y/√log n`, `x² log y` queda de orden constante y `κ³/y²` crece. Son absorbibles en `Cκ²/y`, que es lo que
  pide 4.3. La separación entre `o(1)` genuino y términos absorbibles está en §5.1, y el rango `κ ≤ κ₃` del segundo
  momento en §5.2.

**Cota fina (para la forma explícita `C₁x²` de (5)).** Hay que usar entradas y no normas por fila. Fuera de `I`,
`ΔΣ_ij = O(κ²/y⁴)`; en filas de `I`, `O(1/y²)`; en el bloque cruzado `θ_u`–`ψ_u` con `u ∈ I`, `O(κ/y²)`. Rehaciendo
las sumas:
- aristas sin vértice en `I`: `y²·y^{-1}·κ²y^{-4} = x²/y`;
- aristas que tocan `I`: `κy·y^{-1}·y^{-2} = κ/y²`;
- pares cruzados por `I`: `κy²·y^{-2}·κ/y² = x²`;
- pares cruzados lejos de `I`: `y⁴·y^{-2}·κ²/y⁴ = x²`.

Resulta `Ξ = O(x² + xb + y^{-1})`, que es la forma `C₁x² + o(1)` de (5). Coincide en orden con la cota
`x²/(10v_p)` que C saca de SymPy. La constante 1/10 no queda verificada; no la necesitan ni V ni `Ω(√n)` con alguna
constante.

### 3.3 Lo que necesita V y lo que agrega `Ω(√n)`

**Necesario para V** (Teor. 1.4 incondicional):
- **(V1)** LLT de dos copias con error relativo `o(1)` uniforme para `κ ≤ y/√log n` y grados en el bulk (§4).
- **(V2)** Schur, inclinación, theta y `Ξ` sólo en orden, con `x → 0` y `yw² → 0`: valen §3.2 (cota cruda) y la
  revisión de REVISION §4bis. Basta que `C_Θ` sea finito en el compacto de `v`.
- **(V3)** Colas: moderada `O(y^{-20})` relativa (INFORME §5) y extrema por Hoeffding contra (2.4).

**No necesario para V:** las constantes explícitas de `C₁` (330/v₀) y `C₂`; la Prop. 3.5 con `v` sin techo; los
pisos 0,70/0,74; el rango lineal; Fourier–Bessel; `y₀`.

**Adicional para `Ω(√n)` (Teor. 1.3 de C):**
- **(Ω1)** (5) con **algunas** constantes, uniforme en `y/√log n < κ ≤ y/4`. Acá `x` no tiende a 0. Hacen falta los
  pisos espectrales positivos del LLT conjunto (el valor exacto no importa), `λ_max(M₁M₂) ≤ x(2−x) ≤ 7/16 < 1`,
  `ρ' ≤ 1/16 + o(1)` y `Ξ = O(1)`.

  Los valores numéricos de `0,52`, `C₁` y `C₂` no deciden la existencia. En `κ > 20m`, la envolvente por `κ` es
  `ln(em/κ) + 0,52x² + C₂γ²x + o(1)`. Vale `≤ ln(e/20) + o(1)` en el extremo inferior y `→ −∞` en `κ ≈ y/4`, porque
  `m/y → 0`. Sólo `q₁` depende de `C₂c⁴`.
- **(Ω2)** Fourier–Bessel en `κ > y/4` (C Lema 4.1 y Prop. 4.2): elemental, no usa 1.2, y lo rehíce.
- **(Ω3)** Primer momento a escala `w = γ/√y`.
  - Para la constante `c*` anunciada hace falta la precisión de C (16)/(42).
  - Para **alguna** constante `c > 0` alcanza la cota (2.4) con `γ` libre: `φ_J(γ) = ln γ − ½ln(π/2) − 2L²γ²/v₀` es
    finito en su máximo. Es una observación de esta síntesis, sin verificar en detalle.

  Igual el LLT de una copia de C sigue haciendo falta **dentro** de la prueba de (5), porque los denominadores
  `P(A_{S,t})` del cociente salen de él.
- **(Ω4)** Amplificación con `J = ⌊1/w⌋` ventanas disjuntas y Paley–Zygmund: correcta (INFORME §6).

## 4. Qué queda abierto, paso exacto

1. **LLT de dos copias (C Lemas 3.1–3.2, l. ~480–550), común a V y a `Ω(√n)`.**
   - Hipótesis (a)–(d) de IM 4.4 en `T^{2y}`: prenormalización por bloques 2×2 e IM 4.9 con `D = I`.
   - Exhaustividad de los cuatro picos.
   - Colas A/B/C, incluido el piso de B (`≥ 0,24ṽy`, borrando una coordenada de un par duplicado).

   C lo esboza. INFORME §4(d) lo rehízo en orden y corrigió la afirmación espectral de l. 516 en `κ = 2`. **Yo no lo
   rehíce.** Es el único paso del que depende la cota de 4.3 y no lo verificaron dos lectores. Etiqueta:
   **Esquema verificado por un agente.**
2. **Cotas de entradas de `Σ_J`** (IM 4.9(b) en norma máximo para la matriz conjunta prenormalizada). La usa la §3.2.
   Sale del mismo cálculo que el punto 1; la cota por filas está en INFORME §4(d), la cota por entradas no está escrita.
3. **Régimen moderado:** C da `O(1)` en el borde; INFORME §5 lo corrige a `O(√log y)` y conserva `O(y^{-20})`. No lo
   rehíce.
4. **No hace falta**, ni para V ni para `Ω(√n)` con alguna constante: la fórmula racional de `ΔE[Ψ₃²]`, las cifras de
   `c*` y el Lean.

Etiquetas finales:
- 4.1 a escala V: **Probado** (§2, sin gate).
- 4.3 a escala V: **Reducción** al punto 1 de §4; el resto de las piezas está verificado o reducido a órdenes estándar.
- Teor. 1.4 de V: **Condicional** al punto 1.
- `Ω(√n)` en `G(n,W)`: **Condicional** al punto 1 en `κ ≤ y/4`.
- #82 y la constante universal de la Conj. 1.3 de V: **Abiertos**. Nada de esto da una cota de
  `f(n) = min_G F(G)` (V §6.2).

## 5. Segundo pedido: separación de términos y revisión en papel del paso §4 (14/12, noche)

Escrita por la coordinadora (Claude Opus 5.5), en papel. Sin gate multiagente. Prioridad: lo que necesita la v2.

### 5.1 Qué es `o(1)` genuino y qué se absorbe en `Cκ²/y`

En el rango de V, `2 ≤ κ ≤ y/√log n`, con `x = κ/y ≤ 1/√log n` y `yw² = n^{−ε} → 0`. Para cada par de grados en el
bulk, el log del cociente se reparte en dos grupos.

**Absorbibles en `Cκ²/y`**, con `C = C(p₀, L, sup yw²)`. Cada término está acotado por `c·κ²/y` uniforme en
`κ ∈ [2, y/4]`:

| Término | Cota | Por qué entra en `Cκ²/y` |
|---|---|---|
| Schur, suma cero | `0,52κ³/y²` | `= 0,52·x·κ²/y ≤ 0,13κ²/y` |
| Schur, modo `𝟙_I`, y todos los `O(x²)` (ceros de theta, desplazamientos 1D, `30,4x²/v₀`, `16x²/v₀`, `C_Θρ'`) | `O(x²)` | `x² = (κ²/y)/y` |
| Inclinación `ΔΛ*` | `(2,5+o(1))L²κ²w²/v₀ + O(x² log y)` | `κ²w² = (κ²/y)·yw²`; `x² log y = (κ²/y)·(log y/y)` |
| Deriva del determinante y cruces | `O(κ²Lw/y)` | `= (κ²/y)·Lw` |
| Exceso de cumulantes `Ξ` | `O(x)` (§3.2) | `x = κ/y ≤ κ²/(2y)` porque `κ ≥ 2` |

En `κ ≈ y/√log n`, los `O(x)`, `O(x²)`, `κ²Lw/y` y `κ²w²` (con `yw² → 0`) sí tienden a 0. Los que **no** tienden
a 0 en ese extremo son `x² log y`, que es `Θ(1)`, y `κ³/y²`, que crece. Todos quedan bajo `Cκ²/y`, que es lo que pide
4.3. (Corregido el 14/12 a pedido de la supervisora; antes decía que ninguno tendía a 0.)

**`o(1)` genuinos, uniformes en `κ`, `S`, `S'` y `x`** (van al `(1+o(1))` de 4.3):
- error relativo de IM 4.4: `O(log⁹y/√y)` en la integral conjunta y en cada marginal;
- colas en el toro (regiones A, B, C): `e^{−Ω(log²y)}` relativo a los picos;
- errores de expandir en `Δ` en el bulk: `O(Lw·log y + y^{-1/2}log y)`;
- truncado de las sumas theta: `O(y^{-29})`;
- régimen moderado: `O(y^{-20})` relativo (§5.4);
- régimen extremo: `e^{−δ₁²y² + O(y log y)}` contra (2.4).

Con eso, **4.3 vale como está enunciada**: `ρ(S,S') ≤ (1+o(1))e^{Cκ²/y}`, uniforme, módulo el paso §4 revisado en
§5.3–5.4.

### 5.2 El rango `κ ≤ κ₃` del segundo momento de V

V toma `κ₃ = ⌈μ̃ log n⌉`, con `μ̃ = n^{1/4−2ε}(1+o(1))`. Entonces `κ₃²/y = n^{−3ε}log²n → 0` y `e^{Cκ²/y} = 1+o(1)`
uniforme en `κ ≤ κ₃`. Así `ρ̄(κ) ≤ 1+o(1)` ahí, que es lo que usa V (l. 690–694) para tener segundo momento
`(1+o(1))N²` y concluir con probabilidad `1−o(1)`. Este paso necesita los `o(1)` genuinos de §5.1 **y** que
`Ξ = O(x)` y no sólo `O(1)` (§3.1). En `κ₃ < κ ≤ κ₂`, V sólo usa `e^{Cκ²/y} ≤ e^{Cκ/√log n}` contra
`e^{−κ(log log n − 1)}`, y sirve cualquier `C`.

### 5.3 Lemas 3.1–3.2 del borrador (LLT de dos copias, l. 446–548), revisados en papel

**Lema 3.1(a), coercividad.** Rehice la identidad (con `E₁` = aristas de `S` que no están en `E_I`):
`Σ_{E₁}(θ_u+θ_v)² = (y−2)‖θ_A‖² + (y−κ)‖θ_I‖² + (S_A+S_I)² − S_I²`. Con `S_I² ≤ κ‖θ_I‖²` queda `≥ ½y‖θ‖²`
para `κ ≤ y/4`. Da `λ_min(A_{12}) ≥ ½ṽ_min y`. **Probado.**

**Lema 3.1(b) y cotas de `Σ_J` por entradas.** Sea `D₂` la parte diagonal por bloques 2×2. Sus bloques son
submatrices principales de `A_{12}`, así que sus autovalores están entre `½ṽ_min y` y `O(y)`. Su número de condición
es `O(1)` sin usar el 0,27. Con `M = D₂^{-1/2}A_{12}D₂^{-1/2}`:
- tiene diagonal unidad;
- sus entradas fuera de bloque son `O(1/y)`;
- `λ_min(M) ≥ λ_min(A_{12})/λ_max(D₂) ≥ c(p₀) > 0`.

Con eso no hacen falta 0,70 ni 0,74, y desaparece la afirmación espectral de l. 516 que falla en `κ = 2`.

IM Lema 4.9(b) con `D = I` da `‖M^{-1}‖_∞ = O(1)` y `‖M^{-1} − I‖_max = O(1/y)`. De ahí, para
`Σ_J = A_{12}^{-1} = D₂^{-1/2}M^{-1}D₂^{-1/2}`:
- `‖Σ_J‖_∞ = O(1/y)`;
- entradas `O(1/y)` en los bloques 2×2 de la diagonal;
- **`O(1/y²)` en todas las demás**.

Es la cota por entradas que usa §3.2. Lo mismo vale en cualquier punto inclinado con `p̃_e ∈ [p₀/2, 1−p₀/2]`.
La contracción de Banach usa `‖g_{12,0}‖_∞ = O(|Δ| + yLw)`, con lo que `R_{12} = O(Lw + |Δ|/y)`. **Probado** en
órdenes, con constantes de `p₀`.

**Cuatro picos y su exhaustividad.** La invariancia por `(σ₁π𝟙_S, σ₂π𝟙_{S'})` es inmediata con `yt_j` par. Además
no hay otros puntos con `|Φ₁₂| = 1`: un triángulo dentro de `A = S∖I` (`|A| ≥ 3`) obliga a `θ_a ∈ {0, π}`, todos
iguales, y las aristas `A–I` arrastran a `θ_I`. **Probado.**

**IM 4.4 en dos copias (a)–(d).** `T_{12} = D₂^{-1/2}T_M` con `‖T_{12}‖₁, ‖T_{12}‖_∞ = O(y^{-1/2})` y
`‖T_{12}^{-1}‖_∞ = O(y^{1/2})` (IM 4.9(d)). Cada coordenada está en `O(y)` fases, cada fase tiene a lo sumo 4
coordenadas y la caja tiene `r = log y/√y`. Salen los mismos órdenes que en una copia:
- gradiente: `O(yr²)`;
- suma por fila de la hessiana: `O(yr)`;
- `φ₁ = O(log³y·y^{-1/6})`, `φ₂ = O(log^{8/3}y·y^{-1/3})`;
- (d) con `λ_min ≥ ¼ṽy`.

El exponente principal es `E Q₄ − ½E Ψ₃² + ½Var Q₄`, con `Var Q₄ = O(1/y)`; `Cov(Ψ₃, Q₄) = 0` por paridad. El
error es `O(log⁹y/√y)`. **Probado en órdenes**, con la salvedad de que es el mismo esquema que en una copia, que
revisé antes.

**Colas A, B, C en `T^{2y}`.**
- **A.** Sólo usa aristas de `E₁`, que no están en `E_I`. Vale la identidad
  `Σ_{a≠b}cos(θ_a+θ_b) = (Σcos)² − (Σsin)² − Σcos 2θ ≤ (Σcos)² + |A|`, y si no, Markov y las aristas `A_half`–lejanas
  dan `≥ 0,7η₀y²` aristas. Se pierde `e^{−Ω(y²)}`. Correcto.
- **B.** El piso `(¼ − ½η₀)ṽy` sale del mismo argumento que 3.1(a) sobre las coordenadas que quedan, contando como
  comunes todos los índices de `I` que quedan (la nota de Astra): `|A'| − |I'| ≥ (½ − η₀)y`. El vértice grande paga
  `≥ 0,25ṽρ₀²y` por coordenada contra `O(log y)` de volumen y `O(1)` de traza.
  **Cómo se compensa `(4/3)^{m_rest/2}` con una sola coordenada grande.** Sea `a := ṽ_minρ₀²`. Con `m_big = 1` la
  ganancia es `0,25ay`. `m_rest` puede ser de orden `y`, pero está acotado por `2η₀y` (fuera de la región A), y el
  borrador elige `η₀ = 0,005a/ℓ` con `ℓ := ln(200/a) ≥ 5`, proporcional a `a`. Pérdidas exponenciales en `y`:
  - `(4/3)^{m_rest/2} ≤ e^{η₀y·ln(4/3)} ≤ e^{0,0003ay}`;
  - elección de los conjuntos grande y resto en las dos copias: `≤ e^{2y·H(2η₀)}`, con
    `H(η) ≤ η ln(e/η)` y `ln(1/η₀) = ℓ + ln ℓ + ln(200·0,005)^{-1}·0`, o sea `2η₀ln(e/(2η₀)) ≤ 0,02a`; da `≤ e^{0,04ay}`;
  - `(1−ε_tiny)^{-y} ≤ e^{0,003ay(1+o(1))}`, con `ε_tiny < 0,003a`.

  Suman `≤ 0,05ay`, contra `0,25ay`. Queda `e^{−0,2ay + O(log y)}`, la cota del borrador. La compensación sale de
  comparar constantes, no de órdenes, y cierra porque `η₀` y `ε_tiny` son proporcionales a `a` con factores chicos.
  **Correcto**, con esa cuenta.
- **C.** Partición de rango `m`. Hace falta `log y > 100/ṽ` para `ρ_small < ρ_box`, y `log y ≫ ṽ^{-3}` para absorber
  el caso `m = 1`. Es asintótico, como en una copia.

**Probado en órdenes. Las constantes numéricas de las colas no las verifiqué y V no las necesita.**

### 5.4 Cola moderada (l. 920–936)

Rehice el punto de prueba `η̃_j = η_j^{0*} + α_j𝟙`, con `∂²ln(1−q+qe^{−s}) ≤ ¼`.

- **Lineal.** `Σ_e(−p̃⁰_e)2α_j + t_j yα_j = yα_jΔ̃_j`.
- **Sin duplicar las aristas comunes.** Con `φ_p(s) := ln(1−p+pe^{−s})`, la parte de aristas de `Λ₁₂` es
  exactamente
  `Σ_{e⊂S}φ(s¹_e) + Σ_{e⊂S'}φ(s²_e) + Σ_{e∈E_I}h_e(s¹_e, s²_e)`, con
  `h_e(a,b) := φ(a+b) − φ(a) − φ(b)`.
  Las aristas de `E_I` entran una vez en cada suma de copia (con su propia inclinación) y `h_e` corrige el exceso.
  Como `h_e(a,0) = h_e(0,b) = 0`, vale `h_e(a,b) = ∫₀^a∫₀^b φ''(σ+τ)`, con `0 ≤ φ'' = q̃(1−q̃) ≤ ¼` y además
  `φ''(τ) ≤ e^{|τ|}v_e` (porque `|d ln(q̃(1−q̃))/dτ| = |1−2q̃| ≤ 1`). Entonces `|h_e(a,b)| ≤ m|a||b|`, con
  `m ≤ min(¼, 1,06v_e)` si `|τ| ≤ 0,05`.
- **Cuadrático.** Taylor de segundo orden de cada suma de copia (con `φ'' ≤ ¼`) da `y(y−1)α_j²/4`. Para `h_e`, con
  `a = s¹+2α₁` y `b = s²+2α₂`: `|a||b| ≤ |s¹||s²| + 2|α₁||s²| + 2|α₂||s¹| + 4|α₁||α₂|`. Al último término le corresponde
  la cota `m ≤ ¼`, que da `|α₁α₂| ≤ ½(α₁²+α₂²)`. A los otros, `m ≤ 1,06v_e`, más Young
  `2·1,06v|α||s| ≤ 2α² + 0,141v s²`. Son términos distintos de un mismo producto, así que no se cuenta nada dos veces.
  Por arista común entran `½ + 2` en `α_j²`; sobre `≤ κ²/2 ≤ y²/32` aristas da `≤ 5y²/64`. Total `< y²/3`.
- **Elección `α_j = −3Δ̃_j/(2y)`.** Da `−¾ΣΔ̃_j² + Δ̃_jΣ_uη⁰_u + 2,7L²κ²w²/v₀ + O(x²)`.
- **`Σ_uη⁰_u = O(1 + yL²w²)`, por cancelación exacta.** La ecuación de grado del minimizador, sumada sobre `u`, da
  `Σ_e p̃_e(η⁰) = yt⁰/2`. Por valor medio, `p̃_e(η⁰) − p_e = −v_e(ξ_e)(η⁰_u+η⁰_v)`, así que
  `Σ_e v_e(ξ_e)(η⁰_u+η⁰_v) = y(μ̄ − t⁰)/2 = O(y)`.
  Se escribe `v_e(ξ_e) = v̄ + (v_e(ξ_e) − v̄)`, y vale `Σ_e(η⁰_u+η⁰_v) = (y−1)Σ_uη⁰_u`. Con
  `|v_e(ξ_e) − v̄| = O(Lw + ‖η⁰‖_∞)` y `‖η⁰‖_∞ = O(Lw + 1/y)`, queda
  `(y−1)v̄Σ_uη⁰_u = O(y) + O(y²(Lw + 1/y)²)`, o sea `Σ_uη⁰_u = O(1 + yL²w²)`. La cota cruda `y‖η⁰‖_∞` daría `O(yLw)`,
  que diverge en V.
- **Determinante.** Mover la inclinación de `t⁰` a `t` cambia el log-determinante en `O(1 + |Δ|)`, por
  `Tr(Ã^{-1}ΔÃ)`.
- **Total.** Sobre `≤ y²` pares con `max|Δ_j| > √(30 log y)` da `y^{2 − 22,5 + o(1)}` por la exponencial de (5).
  Con la corrección de Astra, el `O(1)` del borde pasa a `O(√log y)` = `o(Δ̃²)`.

**Probado en órdenes.** El exceso de cumulantes ahí basta con `O(1)`, porque lo aplasta `y^{-20}`.

### 5.5 Balance

**Justificado en papel** por la coordinadora, además de lo que Astra rehízo en INFORME §§4–5. Dos lecturas
independientes de un agente cada una, sin gate multiagente:
- LLT de una copia;
- Lema 3.1(a)–(b);
- cotas de `Σ_J` por entradas;
- cuatro picos;
- IM 4.4 en dos copias, en órdenes;
- colas A, B, C en órdenes;
- Schur;
- inclinación;
- sumas theta en el rango compacto;
- `Ξ = O(x)` sin SymPy;
- colas moderada y extrema.

**Para 4.3 a escala V no falta ninguna idea.** Lo que queda es de redacción y control:
1. Escribir la prueba de 4.3 a escala V con este reparto (§5.1), sin las constantes explícitas de C. Es más corta que
   la de C, porque en `x → 0` no hacen falta los pisos lineales ni `C_Θ` sin techo.
2. Gate multiagente con instrumento propio antes de subir la etiqueta, como piden las reglas del repo.

Para `Ω(√n)` se agrega lo de §3.3 (Ω1): las mismas piezas, pero uniformes con `x ≤ ¼`. Ahí sí entran los pisos de
Schur (`x(2−x) ≤ 7/16`) y `ρ' ≤ 1/16`. No lo revisé con el mismo detalle.

**Etiquetas**:
- 4.1 a escala V: **Probado** (§2).
- 4.3 a escala V: **Probado en órdenes, sin gate multiagente** (§§3, 5).
- Teor. 1.4 de V: **Probado en órdenes, sin gate**.
- `Ω(√n)` en `G(n,W)`: **Condicional** a (Ω1).
- #82: **Abierto**. Nada de esto toca `f(n)`.
