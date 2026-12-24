# Encargo 08 · Gate a ciegas: hipótesis 4.1, LLT de una copia e hipótesis 4.3

24/12/2026. Revisor: un agente (Claude Fable 5.2), solo, sin subagentes. Un único informe para los encargos 1 y 2 de
`review/factory/nube-encargos-2026-12-23.md`.

**Dictamen.** Los once puntos de las dos listas «Decidir» pasan. No encontré ningún paso que falle. Hay siete
observaciones menores, ninguna cambia un enunciado. Lo que queda PROBADO depende de dos citas que leí en el enunciado
pero no reproduje: Barvinok–Hartigan, Teorema 1.4, e Isaev–McKay, Teorema 4.4 y Lema 4.9.

## 0. Qué leí, qué no, y veredictos vistos

- **Veredictos vistos antes de terminar (declaración).** La cabecera del 23/12 de `AGENTS.md` me llegó cargada en el
  contexto de la sesión, sin que yo la abriera: dice que H, K1 y 4.3 pasan gates de un agente y un segundo gate en la
  nube. También vi las líneas de estado de las cabeceras de `H_hipotesis_4_1.md`, `I_hipotesis_4_3.md` y
  `K_llt_una_copia.md` («PROBADO, con gate de un agente: pasa»). No leí el contenido de ningún gate.
- **No abrí:** `review/nube/`, ningún `GATE*.md`, ningún `gate_*.py`, la sección 6 de K («Dónde mirar primero en el
  gate») ni el final de I («Qué cierra y qué revisar»). Tampoco `controles.py` ni `k_controles.py`.
- **Leí:** v2 (`paper/publicados/regular_induced_typebased.tex`), l. 89–93, 126–130 y 487–720; H completa; I, l. 1–87;
  K, secciones 1 a 5.
- **Fuentes externas.** En la máquina no hay `pdftotext` ni `pypdf`. Extraje el texto de los dos PDF con un extractor
  propio en Python (descomprime los flujos y decodifica las fuentes Computer Modern). El texto corrido sale bien; las
  fórmulas salen linealizadas y hubo que recomponer fracciones y exponentes a mano. Leí así:
  - BH, secciones 1.2 a 1.4 (págs. 2–4): definición de `δ`-tame, forma `q`, funciones `f` y `h`, Teorema 1.4 y la
    cota `γ₁(δ) ≤ exp(−μ/2+ν) ≤ γ₂(δ)`.
  - IM, Teorema 4.4 (págs. 26–27), Observación 4.5, Lema 4.9 (pág. 33) y las definiciones de `U_n(ρ)`, `H(f,B)` y
    `‖·‖_max` (sección 3.2).
- **Doy por bueno, sin reproducir:** las pruebas de esos tres resultados externos.
- **`~/howe82`** existe; no hace falta para este encargo y no lo usé.

---

## Encargo 1 · Hipótesis 4.1 (nota H) y Proposición K1

### 1.1 Si H prueba `P(A_{S,t} | x) ≥ (2πy)^{−(y−1)/2}` — PASA

| Paso de H | Dictamen | Motivo |
|---|---|---|
| Rango de `q = t/(y−1)` | pasa, con menor M1 | `μ̄_S/(y−1)` es el promedio de los `p_e`, así que `\|q − p_e\| ≤ 2Lw + 2/(y−1)`. |
| Matriz de máxima entropía constante | pasa | El maximizador es único (BH 1.2) y el politopo es invariante por permutaciones. La matriz constante `q` está en el politopo; con `yt` par hay que citar además que existe un grafo `t`-regular, lo cual BH pide como «`P(D)` no vacío» y se cumple. |
| Matriz `Q` de BH | pasa | Leído en BH: `ω_jk = ζ(1−ζ)` y `ω_jj = d_j − Σζ² = Σ_kζ(1−ζ)`. Con `ζ ≡ q` da `q(1−q)[(y−2)I+J]`, autovalores `y−2` (multiplicidad `y−1`) y `2y−2`. |
| Cota inferior homogénea | pasa | BH (1.4.1) es `2e^{H}(2π)^{−y/2}det(Q)^{−1/2}e^{−μ/2+ν}` y `P_q(A_t) = \|G(D)\|e^{−H}`. Rehecha: `P_q(A_t) ≥ ½γ₁·2·(2π)^{−y/2}(q(1−q))^{−y/2}(y−2)^{−(y−1)/2}(2y−2)^{−1/2} ≥ (2πy)^{−(y−1)/2}·γ₁2^y/(2√(πy))`. El `½` es el error relativo de BH con `ε = ½`, válido para `y ≥ 2^{γ(δ)}`. |
| Cambio de medida | pasa | En `A_t` todos los grafos tienen `ty/2` aristas, luego `P_q(·\|A_t)` es uniforme y cada arista tiene marginal `t/(y−1) = q`. `E_q[ln ℓ \| A_t] = −Σ_e KL(q‖p_e)` exacto. |
| `KL(q‖p) ≤ (q−p)²/(p(1−p))` | pasa | Es `KL ≤ χ²`. |
| `K ≤ (4L²w²y² + 8)/v₀` | pasa | `N(2Lw+2/(y−1))² ≤ N(8L²w² + 8/(y−1)²) = 4L²w²y(y−1) + 4y/(y−1)`. |
| Cierre | pasa | Exponente `y ln 2 − ½ln(4πy) + ln γ₁ − K`, con `K = o(y) + O(1)` porque `yw² = n^{−ε}(1+o(1))`. |

**Queda PROBADO (módulo BH 1.4).** Para todo `p₀ ∈ (0,½)`, `L > 0`, `ε ∈ (0,1/8)` existe `n₀(p₀,L,ε)` tal que para todo
`n ≥ n₀`, toda `W` simétrica con valores en `[p₀,1−p₀]` y Lipschitz `L`, **toda** `x`, toda ventana `B` de ancho
`w = n^{−1/4}`, todo `S ⊆ B` con `|S| = y = ⌈n^{1/2−ε}⌉` y todo `t` con `yt` par y `|t − μ̄_S| ≤ 2`:
`P(G[S] es t-regular | x) ≥ (2πy)^{−(y−1)/2}`. Las constantes de BH que entran son `γ(δ)` y `γ₁(δ)` con `δ = p₀/2`.

Cubre la Hipótesis 4.1 de la v2 con `c = (2π)^{−1/2}` y cualquier `C ≥ 0`: el `t` de la v2 (el menor entero `≥ μ̄_S`
con `ty` par) cumple `|t−μ̄_S| ≤ 2`, y el factor de deriva de la v2 es `≤ 1`. Es más fuerte que lo pedido (toda `x`, no
a.a.s.). La Proposición 4.4 y el tramo `κ > κ₂` de la v2 sólo usan esta cota inferior.

**Variante `w = ωy^{−1/2}`, `ω² ≤ v₀/(8L²)` — PASA.** `K ≤ (4L²ω²y + 8)/v₀ ≤ y/2 + 8/v₀`. El exponente es
`≥ y(ln 2 − ½) − ½ln(4πy) + ln γ₁ − 8/v₀ > 0` para `y ≥ y₀(p₀)`, porque `ln 2 − ½ > 0,19`. El rango de `q` también se
cumple: `2Lw ≤ √(v₀/2)·y^{−1/2} ≤ p₀/4` para `y ≥ y₀(p₀)`. Acá el umbral depende sólo de `p₀`, no de `L`.

### 1.2 Hipótesis de Isaev–McKay para `K_y − E_I`, `κ ≤ y/32`, uniformes en `I`, `p`, `d` — PASA

Enunciado del Lema 4.9 leído: `D` diagonal, `‖A−D‖_max ≤ r·d_min/n`, `xᵀAx ≥ γxᵀDx` con `0 < γ ≤ 1` (caso `ker A = 0`).
Da `‖A^{−1}‖_∞ ≤ (r+γ)/(γd_min)`, `‖A^{−1}−D^{−1}‖_max ≤ (r+γ)r/(γnd_min)` y `T` con `TᵀAT = I`,
`‖T‖₁, ‖T‖_∞ ≤ (r+γ^{1/2})/(γ^{1/2}d_min^{1/2})`, `‖T^{−1}‖_∞ ≤ C(r,γ)d_max^{1/2}`.

| Paso de K 1.1 / 1.4 | Dictamen | Motivo |
|---|---|---|
| Identidad (2) | pasa | `Σ_{pares de S}(θ_u+θ_v)² = (y−2)\|θ\|² + (Σθ)²`; lo mismo en `I`; `(Σ_Iθ)² ≤ κ\|θ_I\|²`. |
| `r = 2/(7v_*)` | pasa | Fuera de la diagonal `A = ½Q` vale `½v_e ≤ 1/8` o `0`. `d_min ≥ ½v_*(y−κ) ≥ (31/64)v_*y ≥ (7/16)v_*y`. |
| `γ = 3v_*` | pasa | `xᵀAx ≥ (15/32)v_*y\|x\|²`, `d_max ≤ y/8`; alcanza `γ = (15/4)v_*`, y `3v_* ≤ 21/64 ≤ 1`. |
| (3) y (4) | pasa | Directo del lema con `d_min, d_max = Θ(y)`. |
| `U(ρ₁) ⊆ T^{−1}(Ω) ⊆ U(ρ₂)` | pasa | Obs. 4.5 leída: basta `U(ρ₁‖T‖_∞) ⊆ Ω ⊆ U(ρ₂‖T^{−1}‖_∞^{−1})`. Con `Ω = U(ρ)`: `ρ₁ = ρ/‖T‖_∞ ≥ c log y`, `ρ₂ = ρ‖T^{−1}‖_∞ ≤ C log y`. La cota superior de `ρ₁` que usa (b) sale de `ρ₁ ≤ ρ₂`. |
| (a) | pasa | `ε = ½`, `c₁ = c(p₀)`. |
| (b) gradiente y hessiana | pasa | `\|∂_jf\| ≤ Cyρ²`; fila de la hessiana `≤ Cyρ`. Dan `C log³y/√y` las dos. `φ₁ = C log³y·y^{−1/6}`. |
| (c)(i) | pasa | `T(U(ρ₂)) ⊆ U(Cρ)`; `\|∂_jQ₄\| ≤ Cyρ³`; queda `C log⁴y/y`, y `φ₂ = C log^{8/3}y·y^{−1/3}`. |
| (d) | pasa | `Σ_e\|s_e\|³ ≤ 4y\|x\|₂³`; un polinomio se acota por `y^{3}e^{c₂xᵀAx/y}`. |
| Desarrollo en `Ω` | pasa | Cumulantes de Bernoulli: `v`, `v(1−2p)`, `v(1−6v)`. El término lineal es `i d·θ` y se cancela. Coincide con `f` y `h` de BH (1.3.2). |

Ninguna constante depende de `I`, de los `p_e` dentro de `[δ,1−δ]` ni de `d`: `d` entra sólo por el término lineal y la
paridad. La constante del Teorema 4.4 depende sólo de `c₁,c₂,c₃,ε` (leído), o sea de `p₀`.

### 1.3 Cola fuera de la caja — PASA

| Punto | Dictamen | Motivo |
|---|---|---|
| (i) `F` grande | pasa | Hadamard: `det Q ≤ (y/4)^y`. Cociente `e^{−Ω(y log²y)}`. |
| (ii) `m ≤ y/8` | pasa | `Σ_{u≠v∈A₀}cos(θ_u+θ_v) = C₀²−D₀²−Σcos 2θ_u`, de donde `2F ≥ a²−2a−C₀²`; con `C₀ > 0`, `a−C₀ ≤ (2F+2a)/a`. Rehecha: `m ≤ y/32 + 0,0563y + O_{p₀}(y/log²y)`. |
| Elección de `ρ_s = ρ√c₁` | pasa | Es lo que hace `yρ_s² = c₁log²y`: la pérdida por linealizar es `e^{c₁log²y/5}` y la ganancia de la coordenada que pasa `ρ` es `e^{−c₁log²y}`. Con un solo umbral `ρ` la pérdida sería `e^{log²y/5}` contra una ganancia `e^{−c₁log²y}` con `c₁ = v_*/50 < 1/5`, y no cerraría: la separación de escalas hace falta. |
| (iii) cotas de `1−cos` | pasa | En `[0,3π/2]`, `(1−cos s)/s²` decrece y vale `4/(9π²) = 0,04503 > 1/25` en el extremo. |
| (iii) mínimo de `q` en `θ_N` | pasa | Con `θ_M` fijo, `q` es un polinomio cuadrático en `θ_N` con hessiana `⪰ (1−ρ_s²/3)Q_N`; su mínimo es `≥ c₁y\|θ\|² ≥ c₁y\|θ_M\|²` por (6), que vale en todo punto. (6): `2κ+2m ≤ 5y/16`, coeficientes `≥ v_*/25`. |
| (iv) determinantes | pasa | Fischer; `Q_{NN}−Q_N` diagonal `≤ m/4`; `λ_min(Q_N) ≥ v_*y/2`; `ln det(B+Δ) ≤ ln det B + Tr(B^{−1}Δ)`. |
| (v) suma sobre `M` | pasa | Cada coordenada de `M` aporta `≤ √(π/(c₁y))e^{−c₁yr²}`; hay `≤ y^m` conjuntos. Alcanza `(Cy)^m`; K pone `(Cy^{3/2})^m`, que es más. La serie en `m` es geométrica de razón `Cy^{3/2}e^{−c₁²log²y}`. |

La región `{C₀ > 0}∖Ω` queda cubierta entera: `m = 0` fuera de `Ω` es imposible, y `m > y/8` cae en (i).

### 1.4 Los dos picos y el factor 2 — PASA

`θ ↦ θ+π𝟙` conserva `[−π,π]^y` módulo `2π`, deja `G` igual (porque `Σd` es par) y cambia el signo de `C₀`. Entonces
`∫ = 2∫_{C₀>0}`, y por 1.3 todo `{C₀>0}` fuera de `Ω` es despreciable. El 2 coincide con el de BH (1.4.1).

Control propio, que no usa los scripts de los autores (sección 3): contra los conteos conocidos de grafos cúbicos y
4-regulares etiquetados, el cociente exacta/fórmula va de `0,93` a `0,976` con `y` de 6 a 12; sin el factor 2 daría
`≈ 1,9`. No prueba órdenes.

### 1.5 Error `C(log y)⁹/√y` con `C = C(p₀)` — PASA

`E f + ½V f = E Q₄ − ½E Ψ₃² + ½Var Q₄`, porque `V` es la pseudovarianza y `Cov(Ψ₃,Q₄) = 0` por paridad. Rehechas:
`|E Q₄| ≤ C`, `E Ψ₃² ≤ C` (pares que comparten vértice: `y³·y^{−3}`; disjuntos: `y⁴·y^{−4}`), `Var Q₄ ≤ C/y`.
En la cota de `|K|` leída en IM, con `g = ℜf` el último factor es 1 y `Var ℑf = O(1)`. Domina `φ₁³ = C log⁹y/√y`;
`φ₂³`, `e^{−ρ₁²/2}`, `sup|e^h−1| ≤ C log⁵y/√y` y la cola de 1.3 son menores.

**Queda PROBADO (módulo IM 4.4 y 4.9).** Existen `C, y₁` que dependen sólo de `p₀` tales que para todo `y ≥ y₁`, todo
`I ⊆ S` con `|I| ≤ y/32`, toda familia `p_e ∈ [p₀/4, 1−p₀/4]` sobre `K_y − E_I` y todo `d` entero de suma par igual al
vector de grados medios, vale la fórmula de K1 con `|K| ≤ C log⁹y/√y` y `|Ξ| ≤ C`.

---

## Encargo 2 · Hipótesis 4.3 (dando por supuestas H y K1)

### 2.1 Identidad por aristas comunes — PASA, exacta y para toda inclinación

Rehecha. Para cualquier `η`, `dP/dP̃ = exp(Σ_e ln(1−p_e+p_ee^{−s_e}) + Σ_uη_u·deg_u)`, que en `A_t` vale `e^{Λ(η)}`.
Dado `H ⊆ E_I`, las aristas de `S` y de `S'` fuera de `E_I` son disjuntas. Para cada copia,
`P(grados de afuera = t_j−deg_H) = e^{Λ_j(η_j)}·G_j(t_j−deg_H)·p^j(H)/p(H)`: el factor `Σ_uη_u deg_H(u)` de las aristas de
`E_I` se cancela con el de afuera. Sumando en `H` y dividiendo por `Πe^{Λ_j}P^j(A_{t_j})` sale la identidad. No se usó
que `η_j` sea el minimizador.

Peso total (paso 3 de I): `Σ_H p¹p²/p = Π_e[1+(p¹_e−p_e)(p²_e−p_e)/(p_e(1−p_e))] ≤ exp(Cκ²R₁R₂)`, con
`|p^j_e−p_e| ≤ ½‖η_j‖_∞`. Pasa.

### 2.2 `|Ξ − Ξ'| ≤ Cκ/y`, fila por fila — PASA

Previas: (7) `Σ_uδ_u ≤ 2κ²/y` ✓. `‖Q−Q'‖_∞ ≤ Cκ` ✓ (fila en `I`: `κ/2` de aristas quitadas más `C(κ+κ²/y)`; fila
afuera: `Cκ²/y`). (8) por `Σ−Σ' = Σ'(Q'−Q)Σ` y submultiplicatividad ✓. (9): `Σ_f|C_ef| ≤ 2y·C/y + y²·C/y² ≤ C` ✓;
`Σ_f|ΔC_ef| ≤ 2y‖ΔΣ‖_∞ ≤ Cκ/y` ✓. Fórmula de Wick `E[X³Y³] = 9σ_X²σ_Y²c + 6c³` ✓.

| Fila de la tabla | Dictamen | Cuenta rehecha |
|---|---|---|
| `V²` en `Q₄` | pasa | `Σ_e\|a_e\|·2(C/y)·(Cκ/y²) ≤ Cκ/y` |
| `V_e` en `VVC` | pasa | `Σ_e\|ΔV_e\|·(C/y)·Σ_f\|C_ef\| ≤ y²·(κ/y²)·(1/y)·C` |
| `C` en `VVC` | pasa | `Σ_e(C/y²)Σ_f\|ΔC_ef\| ≤ y²·y^{−2}·κ/y` |
| `C³` | pasa | `Σ_e 3(C/y)²Σ_f\|ΔC_ef\| ≤ κ/y` |
| Coeficientes y aristas de `E_I` | pasa | peso total `≤ Cκ²`; cada unidad de peso aporta `≤ C/y²` en los tres términos; `κ²/y² ≤ κ/y` |

### 2.3 Las dos inclinaciones — PASA

- **K3.** El jacobiano del mapa «baja de grados» es `Q(η)`; la EDO `η̇ = Q(η)^{−1}g` da `g(η(s)) = sg`. Mientras
  `p̃ ∈ [δ,1−δ]` vale (3) con las constantes de K1, y `|p̃−p| ≤ ¼|s_e| ≤ ½‖η‖_∞`; la continuación no sale del rango si
  `c₃` es chico. Unicidad por convexidad estricta. Con soporte en `I`, las entradas de (3) dan los dos tamaños.
- **Rango de probabilidades.** Original `[p₀,1−p₀] = [4δ,1−4δ]`. Tras la primera, `[p₀/2,1−p₀/2] = [2δ,1−2δ]`, si
  `δ₁` y `w` son chicos en función de `p₀` y `L`. Tras la segunda, `[p₀/4,1−p₀/4] = [δ,1−δ]`, que es el rango de K1 y
  K2. No queda ninguna inclinación fuera del rango de K1.
- **Primera:** `‖g‖_∞ ≤ |Δ_j| + yLw`, `‖η_j‖_∞ ≤ CR_j`. Uniforme en `S` y en `t_j` con `|Δ_j| ≤ δ₁y`.
- **Segunda:** `g_u = deg_H(u) − Σ_{v∈I}p^j_{uv}`, soporte en `I`, `|g_u| ≤ κ`. Sólo usa `0 ≤ deg_H ≤ κ−1`: uniforme en
  `H`. Suma `yt_j − 2|H|` par. Factor `e^{Λ^O(δ)} ≤ 1` porque `Λ^O(0) = 0` y el punto es el mínimo.

### 2.4 Cociente de determinantes — PASA, la concavidad está en el sentido correcto

Hace falta cota **superior** de `det Q_j/det Q_O^δ`. Para `f` cóncava, `f(A) ≤ f(B) + ⟨∇f(B), A−B⟩`; con
`f = ln det`, `A = Q_j`, `B = Q_O^δ` es lo escrito. La traza es `Σ_{e∈E_I}v^j_e z_eᵀB^{−1}z_e + Σ_{e∈O}(v^j_e−ṽ_e)z_eᵀB^{−1}z_e`,
con `0 < z_eᵀB^{−1}z_e ≤ C/y` y `|Δv_e| ≤ |Δp_e|`. Queda `≤ (C/y)(κ²/8 + Cκ²)`.

### 2.5 Suma sobre grados — PASA en los tres tramos

- **Factorización.** `κ²R₁R₂ ≤ ½κ²(R₁²+R₂²)` separa `t₁` de `t₂`. `κ²L²w² = (κ²/y)L²yw² = o(κ²/y)`.
- **Centro.** `x²log²y = (κ²/y)(log²y/y)`.
- **Intermedio, exponente.** `Λ_t(η) = Λ_{t⁰}(η) + Δ̃Ση` es exacto. Taylor en `η⁰+α𝟙`: segundo orden
  `≤ ½·¼·(2α)²·N ≤ ¼α²y²`. Con `α = −2Δ̃/y`: `−Δ̃²`.
- **Intermedio, `|Ση⁰_u| ≤ C`.** `Σ_e(p_e−p̃_e) = y(μ̄−t⁰)/2`; `Σ_es_e = (y−1)Ση_u`; `|Σ(v̂_e−v̄)s_e| ≤ ½y²·CR·2CR`.
  Sale `|Ση⁰| ≤ C(1+L²yw²+1/y)`. Es acotado porque `yw²` es acotado; la constante depende de `p₀` y de `L²yw²`.
- **Intermedio, prefactor.** A lo largo de `t⁰ → t`, `‖η_t−η⁰‖_∞ ≤ C|Δ̃|/y`; `|ln det Q_t − ln det Q_{t⁰}| ≤ C|Δ̃|` por
  concavidad en las dos direcciones.
- **Intermedio, suma.** `u_j(t) ≤ e^{−¾Δ̃²+C|Δ̃|+C}P(A_{S_j})`, usando `C'x² ≤ 1/8`. Acá entra `κ ≤ y/√log n`.
- **Extremo.** Hoeffding con `N ≤ y²/2`: `2exp(−2(δ₁y²/2)²/N) ≤ 2e^{−δ₁²y²}`. Los pares mixtos (un grado extremo, el
  otro no) quedan cubiertos: `P(A_{S,t₁}∩A_{S',t₂}) ≤ P(A_{S_j,t_j})` del extremo. Contra `(2πy)^{−(y−1)}` de H.

### 2.6 Enunciado final y lo que pide la v2 — PASA: cubre la Hipótesis 4.3 y algo más

**Queda PROBADO (dadas H y K1).** Para todo `p₀, L, ε` como en H existen `C = C(p₀)` y `τ(n) → 0`, con `τ`
dependiente sólo de `(p₀,L,ε,n)`, tales que para todo `n ≥ n₀(p₀,L,ε)`, toda `x`, toda ventana de ancho `n^{−1/4}`,
todos `S, S' ⊆ B` de tamaño `y = ⌈n^{1/2−ε}⌉` y todo `κ = |S∩S'|` con `2 ≤ κ ≤ y/√log n`:

    P(A_S∩A_{S'} | x) ≤ (1+τ(n)) e^{Cκ²/y} P(A_S | x) P(A_{S'} | x).

Contraste con la v2, l. 532–538 y su uso en l. 684–700:
- El Teorema 1.4 de la v2 pide las hipótesis sólo a las escalas `w = n^{−1/4}`, `y = ⌈n^{1/2−ε}⌉`. Coinciden.
- La v2 pide «existe `C`», «a.a.s. sobre los tipos», «uniforme en `S, S'`». Acá `C` depende sólo de `p₀` y vale para
  toda `x`: más fuerte.
- **El prefactor es `1+o(1)`, como pide la v2, no una constante.** El tramo `κ ≤ κ₃` de la v2 necesita
  `ρ̄(κ) ≤ 1+o(1)` cuando `κ²/y → 0`; sale porque `τ` es uniforme en `κ`.
- El tramo `κ > κ₂` de la v2 no usa 4.3.

No es algo más débil que lo que pide la v2. (La salvedad «`K₀` en lugar de `1+o(1)`» que menciona la cabecera de
`AGENTS.md` se refiere al solapamiento lineal de la nota N, que este encargo no toca.)

---

## 3. Control numérico propio (optativo; no prueba órdenes)

Fórmula de K1 en el caso homogéneo `K_y`, `p = t/(y−1)`, con `Σ = Q^{−1}` en forma cerrada, contra los conteos de
grafos regulares etiquetados (OEIS A002829 y A005815, citados de memoria). Segundos, un núcleo, sin dependencias.

```python
from math import pi, exp, log, comb
cub = {6:70, 8:19355, 10:11180820, 12:11555272575}
qua = {6:15, 7:465, 8:19355, 9:1024380, 10:66462606, 11:5188453830, 12:480413921130}
def k1(y, t):
    p = t/(y-1); v = p*(1-p); N = y*(y-1)//2
    a = v*(1-6*v)/24; b = v*(1-2*p)/6
    V = 2/(v*(y-1)); Cs = (y-3)/(v*(y-2)*(y-1)); Cd = -2/(v*(y-2)*(y-1))
    Xi = 3*a*N*V*V - 0.5*b*b*N*(15*V**3 + 2*(y-2)*(9*V*V*Cs+6*Cs**3) + comb(y-2,2)*(9*V*V*Cd+6*Cd**3))
    logdet = y*log(v) + (y-1)*log(y-2) + log(2*y-2)
    return 2*(2*pi)**(-y/2)*exp(-logdet/2)*exp(Xi), Xi, p, N
for name, tab, t in (("cubico", cub, 3), ("4-regular", qua, 4)):
    for y, cnt in tab.items():
        f, Xi, p, N = k1(y, t); E = y*t//2
        print(name, y, cnt*p**E*(1-p)**(N-E)/f, Xi)
```

| | `y=6` | `y=8` | `y=10` | `y=12` |
|---|---|---|---|---|
| cúbico, exacta/K1 | 0,9298 | 0,9515 | 0,9682 | 0,9764 |
| 4-regular, exacta/K1 | 0,9810 | 0,9515 | 0,9651 | 0,9738 |

`Ξ` queda entre `−0,84` y `−0,56`. Controla el factor 2, el determinante y el signo de `Ξ`. Sólo el caso `κ = 0` y
homogéneo; no controla `K_y − E_I` ni las inclinaciones.

---

## Qué queda probado
- **Hipótesis 4.1 de la v2**, en la forma de 1.1, para toda `x`. PROBADO módulo BH 1.4.
- **Variante `w = ωy^{−1/2}`, `ω² ≤ v₀/(8L²)`.** PROBADO módulo BH 1.4, con umbral `y₀(p₀)`.
- **Proposición K1**, en la forma de 1.5. PROBADO módulo IM 4.4 y 4.9.
- **Lemas K2 y K3, cociente de determinantes y suma sobre grados.** PROBADO dadas (3) y K1.
- **Hipótesis 4.3 de la v2**, en la forma de 2.6. PROBADO dadas H y K1.
- Con las dos, el Teorema 1.4 de la v2 no necesita hipótesis, módulo las citas.

## Qué no
- No reproduje las pruebas de BH 1.4, IM 4.4 ni IM 4.9. Leí los enunciados con un extractor casero: una condición
  lateral mal recompuesta es posible, aunque las que K usa coinciden con lo que leí.
- La cota `γ₁(δ) ≤ exp(−μ/2+ν)` de BH está en el texto que sigue al Teorema 1.4 («in the course of the proof … we
  establish»), no dentro del enunciado. H la cita como parte del teorema.
- Es un gate de un agente, que además había visto los «pasa» de las cabeceras. No es el gate multiagente.
- Todo es asintótico: `y₁(p₀)` y `n₀(p₀,L,ε)` no están calculados y K1 no se puede invocar a tamaños de cómputo.
- No revisé la nota N, el solapamiento lineal ni el v3.

## Primer paso que falla o falta
Ninguno falla. Observaciones menores, por orden de aparición:

- **M1 (H, rango de `q`).** «Para `y ≥ 1+4/p₀`, `q ∈ [p₀/2, 1−p₀/2]`» no alcanza solo: hace falta `2Lw + 2/(y−1) ≤ p₀/2`,
  por ejemplo `2Lw ≤ p₀/4` e `y ≥ 1+8/p₀`. Lo absorbe `n₀(p₀,L,ε)`.
- **M2 (H, cita).** Conviene citar `γ₁(δ)` como «BH, pág. 4, tras el Teorema 1.4». Alternativa sin esa cita: K1 con
  `κ = 0` ya da `|Ξ| ≤ C(p₀)`, y entonces H depende sólo de IM.
- **M3 (I, insumo).** I enuncia el insumo con `p̃_e ∈ [p₀/2, 1−p₀/2]`, pero la segunda inclinación deja
  `[p₀/4, 1−p₀/4]`. K1 lo cubre; el texto de I quedó con el rango viejo.
- **M4 (K 1.4, fila (d)).** No dice qué norma es `‖x‖`. Con la euclídea la cuenta es `Σ_e|s_e|³ ≤ 4y‖x‖₂³`, mejor que
  el `y²` escrito.
- **M5 (K §4, paso 2).** La `C` de `|Ση⁰_u| ≤ C` depende de `p₀` y de una cota de `L²yw²`. A la escala de la v2 eso
  tiende a 0, pero el texto dice «`C`» sin más; importa si se reutiliza con `yw²` que no tiende a 0.
- **M6 (K §4, extremo).** No dice que los pares con un solo grado extremo se acotan por la probabilidad de una copia.
  Es inmediato.
- **M7 (K 1.3 (v)).** `(Cy^{3/2})^m` sobra: alcanza `(Cy)^m`. No cambia nada.

## Siguiente paso concreto
1. Corregir M1, M2, M3 y M5 en el texto que vaya a la v3; son de redacción.
2. Para el gate multiagente: que otro revisor coteje BH 1.4 e IM 4.4/4.9 contra los PDF con una herramienta de
   extracción fiable (`pdftotext`), porque acá se leyeron con una casera.
3. Si se quiere quitar una dependencia externa: reescribir el paso 1 de H sobre K1 con `κ = 0` (ver M2).

ESTADO: PROBADO — los once puntos pasan: 4.1 (y su variante con `ω`), K1 y 4.3 quedan probadas a las escalas de la v2, para toda `x`, con constantes que dependen sólo de `p₀` (y umbrales de `p₀, L, ε`), módulo los enunciados citados de Barvinok–Hartigan e Isaev–McKay, leídos y no reproducidos.
