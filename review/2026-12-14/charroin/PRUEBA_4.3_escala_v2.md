# Hipótesis 4.3 de la v2, sólo a la escala de la v2 · prueba corta

14/12/2026. Coordinadora de Teorema, sesión 2ea66f36 (Claude Opus 5.5), por pedido de la supervisora.
**Etiqueta de trabajo: Probado en órdenes, pendiente de revisión independiente.** Sin gate. Sin cómputo.

Referencias:
- **V**: arXiv:2608.08169 v2 (`regular_induced_typebased.tex`).
- **C**: borrador de Charroin, commit 78491047 (`main.tex`). Se cita por etiqueta y línea.
- **IM**: Isaev–McKay 2018. **BH**: Barvinok–Hartigan, Teorema 1.4.
- **SIN**: `SINTESIS_coordinadora.md` de esta carpeta.

Lo que se evita respecto de C: las sumas theta y la Prop. 3.5, que como está escrita es falsa sin techo en `v`; el
modo cero; la fórmula racional de cumulantes, Teorema 1.4(1) de C; y las constantes `330/v₀`. A la escala de la v2
basta un `C` cualquiera, y eso permite acotar el cociente **puntualmente** en cada par de grados.

## 0. Enunciado y escala

Escala de V (l. 664 y siguientes): `w = n^{-1/4}`, `y = ⌈n^{1/2−ε}⌉`, `ε ∈ (0, 1/8)`. Entonces `yw² = n^{−ε} → 0`.

V, Hipótesis 4.3 (l. 526–533): existe `C > 0` tal que, a.a.s. sobre los tipos, uniformemente en `S, S' ⊆ B` con
`|S| = |S'| = y` y `κ := |S∩S'| ∈ [2, y/√log n]`,
`P(A_S ∩ A_{S'} | x) ≤ (1+o(1))·e^{Cκ²/y}·P(A_S | x)·P(A_{S'} | x)`.
Acá `A_S` es «`G[S]` regular», de cualquier grado.

**Lo que se prueba:** vale con `C = C(p₀)` para **toda** realización `x`, con un `o(1)` que depende sólo de `p₀`, `L`,
`y` y `sup w√y`. Además, para `κ ≤ κ₃ = ⌈μ̃ log n⌉` el cociente es `≤ 1 + o(1)`, que es lo que consume la prueba del
Teorema 1.4 de V (l. 690–694).

Notación. `A_{S,t}` es «`G[S]` `t`-regular», con `yt` par. `A_S` es la unión disjunta de los `A_{S,t}`. Se escribe
`Δ_j := t_j − μ̄_j`, donde `μ̄_1 = μ̄_S` y `μ̄_2 = μ̄_{S'}`, y `b := Lw + √(30 log y)/y`. `I := S∩S'`, y `E_I` son
las aristas dentro de `I`, con `|E_I| = κ(κ−1)/2`.
Para cada arista, `φ_e(s) := ln(1 − p_e + p_e e^{−s})`, con `φ_e'' = q̃(1−q̃) ∈ (0, ¼]`. Las funciones de inclinación
son las de C: `Λ_S` (eq. `lambda_S`, l. 217) y `Λ₁₂` (eq. `lambda_12`, l. 453).

## 1. Partición de los pares de grados

`P(A_S∩A_{S'}) = Σ_{t₁,t₂} P(A_{S,t₁} ∩ A_{S',t₂})`. Los pares se parten en tres regímenes:
- **bulk:** `|Δ₁|, |Δ₂| ≤ √(30 log y)`;
- **moderado:** el máximo de los dos está entre `√(30 log y)` y `δ₁y`;
- **extremo:** algún `|Δ_j| > δ₁y`.

La constante `δ₁ = δ₁(p₀)` es la de C, Lema `banach_2copy`.

## 2. Extremos (C §3.3(iii), l. 938–942)

Si `|Δ₁| > δ₁y`, el número de aristas de `G[S]` se aparta de su media en `≥ ½δ₁y²`. Por Hoeffding,
`P(A_{S,t₁}∩A_{S',t₂}) ≤ P(A_{S,t₁}) ≤ 2e^{−δ₁²y²}`. Sobre `≤ y²` pares queda `≤ 2y²e^{−δ₁²y²}`.

La cota inferior sale de 4.1, probada en SIN §2 por BH + Jensen: `P(A_S)P(A_{S'}) ≥ e^{−O(y log y)}`. Para eso hace
falta que el término de deriva sea `o(y)`. Lo es, porque `(C/y)Σ_v(t−μ_v)² ≤ C(2 + yLw)² = O(1 + L²y·yw²) = o(y)`.
**El aporte de los extremos es `o(1)·P(A_S)P(A_{S'})`.**

## 3. Inclinaciones y LLT (insumos de C, revisados en SIN §5.3)

1. **Existencia y radio.** Para `(t₁,t₂)` fuera de los extremos, los minimizadores `η_j*` de `Λ_j` y `η₁₂*` de
   `Λ₁₂` existen y están en `B_∞(0,R)` con `R = O(Lw + max|Δ_j|/y)`. Así, todas las probabilidades inclinadas quedan
   en `[p₀/2, 1−p₀/2]`. Fuentes: C, Lema `banach_tilt` (l. 232) y Lema `banach_2copy` (l. 462). En el bulk, `R = O(b)`.
2. **Entradas de las inversas.** Toda matriz `H = Σ_{e∈K_y} v̄_e z_e z_eᵀ` (`z_e = e_u + e_v`) con
   `v̄_e ∈ [c(p₀), ¼]` cumple:
   - `‖H^{-1}‖_∞ = O(1/y)`;
   - entradas diagonales `O(1/y)`;
   - entradas fuera de la diagonal `O(1/y²)`;
   - `λ_min(H) ≥ v̄_min(y−2)`.

   Fuentes: IM Lema 4.9(b) y SIN §5.3. Lo mismo vale para la versión de dos copias, por bloques 2×2.
3. **Cociente a grados fijos.** C, eq. `ratio_fixed_t` (l. 543), da en `Ω_deg`:
   `ρ_{t₁t₂} := P(A_{S,t₁}∩A_{S',t₂}) / (P(A_{S,t₁})P(A_{S',t₂}))`
   `= (1 + O(log⁹y/√y))·e^{ΔΛ*}·(det Ã₁ det Ã₂ / det Ã₁₂)^{1/2}·e^{Ξ}`.
   Acá `ΔΛ* = Λ₁₂(η₁₂*) − Λ₁(η₁*) − Λ₂(η₂*)` y `Ξ = ΔE[Q₄] − ½ΔE[Ψ₃²]`.
   Insumos de esta fórmula:
   - la identidad exacta `tilt2_exact` (l. 493);
   - los cuatro picos (Lema `4peak`, l. 498);
   - IM 4.4 en dos copias y en una;
   - las colas A, B y C del toro `T^{2y}`.

   La cola B está recontada con constantes en SIN §5.3.

## 4. Bulk: cota puntual de `ρ_{t₁t₂}`, uniforme en los pares del bulk

**(a) `ΔΛ*` por un punto de prueba.** `η₁₂*` minimiza `Λ₁₂`, así que `ΔΛ* ≤ Λ₁₂(η₁*, η₂*) − Λ₁(η₁*) − Λ₂(η₂*)`.
Esta diferencia es exacta:
`Λ₁₂(η₁,η₂) − Λ₁(η₁) − Λ₂(η₂) = Σ_{e∈E_I} h_e(s¹_e, s²_e)`, con `h_e(a,b) = φ_e(a+b) − φ_e(a) − φ_e(b)` y
`s^j_e = η_{j,u} + η_{j,v}`.
- Los términos `t_jΣη_j` se cancelan.
- Las aristas de `E₁` y `E₂` aparecen igual en los dos lados.
- En `E_I`, `Λ₁₂` lleva `φ(s¹+s²)` y `Λ₁+Λ₂` lleva `φ(s¹)+φ(s²)`.

Como `h_e(a,b) = ∫₀^a∫₀^b φ_e''`, vale `|h_e| ≤ ¼|a||b|`. Con `|s^j_e| ≤ 2R = O(b)`:
`ΔΛ* ≤ (κ²/2)·O(b²) = O(κ²L²w² + κ² log y/y²) = (κ²/y)·O(yL²w² + log y/y) = o(1)·κ²/y`.

**(b) Determinante por Schur.** Se escribe `Ã₁₂ = [[X₁, Cᵀ], [C, X₂]]`.
- `X_j` es la hessiana de la copia `j` en `η₁₂*`: `X_j = Σ_{e⊂S_j} ṽ_e z_e z_eᵀ`, con `ṽ_e = φ''(s¹+s²)` en `E_I`.
- `C = Σ_{e∈E_I} ṽ_e z_e z_eᵀ` (identificando `I` en las dos copias). Es semidefinida positiva y tiene soporte
  `κ×κ`.

Entonces
`ln(det Ã₁ det Ã₂ / det Ã₁₂) = [ln det Ã₁ − ln det X₁] + [ln det Ã₂ − ln det X₂] − ln det(I − K)`,
con `K := X₂^{-1/2} C X₁^{-1} Cᵀ X₂^{-1/2}`.

*Bloques diagonales.* Por concavidad de `ln det`, `ln det Ã₁ − ln det X₁ ≤ Tr(X₁^{-1}(Ã₁ − X₁))`.
- `Ã₁ − X₁ = Σ_e (Δṽ_e) z_e z_eᵀ` y `z_eᵀX₁^{-1}z_e = O(1/y)` (paso 3.2). Entonces `|Tr| ≤ O(1/y)·Σ_e|Δṽ_e|`.
- Sea `η̂₁` la parte de la copia 1 de `η₁₂*`. Las ecuaciones de grado de `Λ₁₂` y de `Λ₁` difieren sólo en `E_I`:
  `g := ∇Λ₁(η̂₁)` tiene `g_u = Σ_{v∈I}[q̃(s¹+s²) − q̃(s¹)]` para `u ∈ I` y `0` afuera. Como `|q̃'| ≤ ¼`, queda
  `‖g‖_∞ = O(κb)` y `‖g‖₁ = O(κ²b)`.
- Por valor medio, `δη := η̂₁ − η₁* = H̄^{-1}g`, con `H̄` la hessiana promedio sobre el segmento, que vive en la bola
  convexa del paso 3.1. Con las entradas del paso 3.2, `|δη_u| = O(κb/y)·𝟙_{u∈I} + O(κ²b/y²)` y
  `‖δη‖₁ = O(κ²b/y)`.
- `|Δṽ_e| ≤ (6√3)^{-1}(|δs¹_e| + 𝟙_{e∈E_I}|s²_e|)`. Sumado sobre aristas:
  `Σ_e|Δṽ_e| ≤ c(y−1)‖δη‖₁ + c(κ²/2)·O(b) = O(κ²b)`.
- Así, cada bloque diagonal aporta `O(κ²b/y) = o(1)·κ²/y`.

*Término cruzado.*
- `‖C‖_op ≤ ¼·λ_max((κ−2)I + J) = ¼·2(κ−1) ≤ κ/2` y `λ_min(X_j) ≥ ṽ_min(y−2)`.
- Entonces `‖K‖ ≤ κ²/(4ṽ_min²(y−2)²) ≤ (1+o(1))/(4ṽ_min² log n) → 0` en el rango de V.
- `rank K ≤ κ`, así que `Tr K ≤ κ‖K‖ = O(κ³/y²)`.
- `−½ ln det(I−K) ≤ Tr K / (2(1−‖K‖)) = O(κ³/y²) = (κ²/y)·O(κ/y) = o(1)·κ²/y`, porque `κ/y ≤ 1/√log n`.

**(c) Cumulantes.** `Ξ = O(x)` con `x = κ/y`, uniforme en el bulk (SIN §3.2: Wick, IM 4.9(b), resolvente y
`|a³−b³| ≤ 3max²|a−b|`). Como `κ ≥ 2`, `x ≤ κ²/(2y)`.

**(d) Error de IM.** `1 + O(log⁹y/√y)`, uniforme en `Ω_deg`.

**Conclusión del bulk.** `ρ_{t₁t₂} ≤ (1+o(1))·e^{(c₀+o(1))κ²/y}` para todo par del bulk, con `c₀ = c₀(p₀)` la
constante de (c). Sumando con pesos:
`Σ_{bulk} P(A_{S,t₁}∩A_{S',t₂}) ≤ (1+o(1))e^{(c₀+o(1))κ²/y}·Σ_{t₁,t₂}P(A_{S,t₁})P(A_{S',t₂})`
`≤ (1+o(1))e^{(c₀+o(1))κ²/y}·P(A_S)P(A_{S'})`.

## 5. Moderados (C §3.3(ii), l. 920–936; SIN §5.4)

Sea `t_j⁰` el grado admisible más cercano a `μ̄_j` y `Δ̃_j := t_j − t_j⁰`. El punto de prueba es
`η̃_j = η_j^{0*} + α_j𝟙` con `α_j = −3Δ̃_j/(2y)`. Da
`ln[P(A_{S,t₁}∩A_{S',t₂}) / (P(A_{S,t₁⁰})P(A_{S',t₂⁰}))] ≤ −¾ΣΔ̃_j² + O(Σ|Δ̃_j|) + 2,7L²κ²w²/v₀ + O(x²) + O(1)`.

Con la cancelación exacta de `Ση⁰` y el término mixto sin duplicar, justificados en SIN §5.4. El `O(1)` junta
el `Ξ = O(1)` de C y el cambio del determinante `O(1+|Δ|)` (`det_ratio_mod`).

A la escala de V, `κ²w² ≤ yw² → 0` y `x² → 0`. Como `|Δ̃_j| ≥ √(30 log y) − 2`, el término `O(|Δ̃|)` es
`o(Δ̃²)`. Sumando sobre `≤ y²` pares queda `y^{2−22,5+o(1)}`.
Como `P(A_{S,t_j⁰}) ≤ P(A_{S_j})`, **el aporte de los moderados es `o(1)·P(A_S)P(A_{S'})`.**

## 6. Cierre

`P(A_S∩A_{S'}) ≤ [(1+o(1))e^{(c₀+o(1))κ²/y} + o(1)]·P(A_S)P(A_{S'}) ≤ (1+o(1))e^{Cκ²/y}P(A_S)P(A_{S'})`,
con `C = c₀ + 1`, porque `e^{Cκ²/y} ≥ 1`. Todas las cotas son uniformes en `x`, `S`, `S'` y `κ ∈ [2, y/√log n]`.

En `κ ≤ κ₃`, `κ₃²/y = n^{−3ε}log²n → 0`, así que el cociente es `≤ 1 + o(1)`, como pide V (SIN §5.2). **Esto da 4.3
a la escala de V y cierra el Teorema 1.4 de V junto con 4.1 (SIN §2).** Etiqueta de trabajo: Probado en órdenes,
pendiente de revisión independiente.

## 7. Brechas que quedan

1. **`ratio_fixed_t` depende entero de la LLT de dos copias de C** (IM 4.4 en dos copias y colas A, B y C). La
   revisé en órdenes (SIN §5.3). Las constantes de las colas A y C no las verifiqué; la B sí (SIN §5.3). Es la pieza
   más pesada y la que más necesita revisión independiente.
2. **`Ξ = O(x)` uniforme** depende de la cota cruda de SIN §3.2, que tampoco tiene gate. Si sólo valiera
   `Ξ = O(1)`, 4.3 seguiría valiendo con otro `C` para `κ` grande, pero **no** el `1 + o(1)` en `κ ≤ κ₃` que usa V.
   Es el punto fino para la v2.
3. **El `O(1 + |Δ|)` de `det_ratio_mod`** en los moderados está aceptado con la justificación corta por
   `Tr(Ã^{-1}ΔÃ)`, sin escribir.
4. **Entradas de `H̄^{-1}` sobre el segmento** (paso 4b): se usa IM 4.9(b) en cada punto del segmento. Las
   probabilidades inclinadas quedan en rango por convexidad de la bola. Falta escribirlo con constantes.

No queda ninguna brecha de idea: las cuatro son de verificación y de escritura.

## 8. Pasos para la revisión independiente

Hacerla con instrumento propio, sin partir de esta nota ni de SIN.

1. Rehacer la identidad exacta `Λ₁₂(η₁,η₂) − Λ₁(η₁) − Λ₂(η₂) = Σ_{E_I}h_e`, con los signos de `φ` y de los
   términos en `t_j`.
2. Comprobar que el minimizador da la cota de (a) y que `R = O(b)` en el bulk (C, `banach_tilt` y `banach_2copy`).
3. Rehacer la factorización de Schur, la desigualdad de concavidad de `ln det` y la cota de `ln det(I−K)`.
   Verificar `‖C‖_op ≤ κ/2` y `rank C ≤ κ`.
4. Rehacer `g = ∇Λ₁(η̂₁)`, su soporte en `I` y la cota por entradas de `δη = H̄^{-1}g`.
5. Rehacer `Ξ = O(x)` desde Wick, sin usar la fórmula racional de C.
6. Verificar las colas A, B y C de C con constantes, y que el error de IM 4.4 es uniforme en `Ω_deg`.
7. Verificar el régimen moderado: la cancelación de `Ση⁰`, el término mixto y la suma sobre pares.
8. Verificar los extremos contra 4.1 con la deriva `o(y)`.
9. Confirmar que los cuantificadores calzan con V: «a.a.s. sobre tipos» se cumple porque la cota vale para toda `x`
   con `S, S' ⊆ B`; el rango de `κ`; y el uso en V l. 690–744.
10. Dictamen sobre el alcance: si vale sólo 4.3 a la escala de V, o algo más. Esta nota no reclama Ω(√n) ni nada
    sobre #82.
