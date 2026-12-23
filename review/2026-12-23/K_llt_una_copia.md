# K · LLT de una copia para `K_y − E_I` y cierre de la hipótesis 4.3

23/12/2026. Autor: teorema-A (`claude-opus-5-6`). **Estado: PROBADO por el autor, todo escrito; gate de otro agente
pendiente.** **Gate (23/12, coordinadora, Fable 5.2): pasa, por lectura y de un agente. Ver `GATE_coordinadora.md`.**
Cubre los puntos 1 a 4 de `GATE_coordinadora.md`, sección I. Con esto y el informe I (pasos 2 y 3, ya
verificados), la hipótesis 4.3 queda probada a las escalas de la v2.

**Citas.** IM = Isaev–McKay, `.temp/a/pdf/1604.08305.txt`; «l.» es número de línea. Se usan sólo IM Teor. 4.4
(l. 1570–1608), Obs. 4.5 (l. 1709–1712) y Lema 4.9 (l. 1977–2010).

**Convenciones.** `S` tiene `y` vértices, `I ⊂ S`, `|I| = κ`. `O = E(K_y) ∖ E(I)`; `κ = 0` da `K_y`. `s_e = θ_u + θ_v` para `e = uv`.
`v_e = p_e(1−p_e)`. `δ = p₀/4` y `v_* = δ(1−δ)`. `C, c > 0` dependen sólo de `p₀` (y de `L` donde se dice) y cambian de renglón.
`‖M‖_∞` es la máxima suma por fila; `‖M‖_max`, la máxima entrada.

---

## 1. Proposición K1 (LLT de una copia)
**Existen `C, y₁` que dependen sólo de `p₀` tales que, para todo `y ≥ y₁`, todo `I` con `κ ≤ y/32`, toda familia
`p_e ∈ [δ, 1−δ]` (`e ∈ O`) y todo vector entero `d` de suma par con `d_u = Σ_{v: uv∈O} p_{uv}` para cada `u`,**

    P(grados = d) = 2(2π)^{−y/2} det(Q)^{−1/2} e^Ξ (1+K),   |K| ≤ C (log y)^9 / √y,

**donde `Q = Σ_{e∈O} v_e z_e z_eᵀ`, `z_e = 1_u+1_v`, `X ~ N(0, Q^{−1})`, `Z_e = z_eᵀX` y**

    Ξ = E Σ_e (1/24) v_e(1−6v_e) Z_e⁴ − ½ E[ Σ_e (1/6) v_e(1−2p_e) Z_e³ ]²,   |Ξ| ≤ C.

Las probabilidades `p_e` son **cualesquiera** en `[δ, 1−δ]`; no hace falta que vengan de un modelo β. Por eso vale después
de cualquier inclinación, primera o segunda. No aparecen ni `Δ_j` ni `w`: la uniformidad en ellos es automática mientras las
probabilidades queden en rango (sección 3). El rango pedido, `κ ≤ y/√log n`, está incluido en `κ ≤ y/32` para `n` grande.

### 1.0 Integral
`P = (2π)^{−y} ∫_{[−π,π]^y} G`, con `G(θ) = Π_{e∈O}(1+p_e(e^{is_e}−1))·e^{−i d·θ}`. Como `|1+p(e^{is}−1)|² = 1−2v(1−cos s)`,

    |G(θ)| ≤ exp(−Σ_{e∈O} v_e(1−cos s_e)).                                            (1)

### 1.1 Matriz: Lema 4.9 de IM
**Autovalor.** Para `θ ∈ R^y`,
`Σ_{e∈O} s_e² = (y−2)|θ|² + (Σ_Sθ)² − (κ−2)|θ_I|² − (Σ_Iθ)² ≥ (y−2κ)|θ|²`, porque `(Σ_Iθ)² ≤ κ|θ_I|²`.   (2)
Es para `κ ≥ 1`; con `κ = 0` la cota es `(y−2)|θ|²`, y todo lo que sigue vale igual para `y ≥ y₁`.

Se aplica el Lema 4.9 a `A = ½Q` y `D = diag(A)`. Sus hipótesis (l. 1978–1986):
- `‖A−D‖_max ≤ r d_min/n`. Vale `‖A−D‖_max ≤ 1/8`. Cada vértice tiene al menos `y−κ` vecinos en `O`, así que
  `d_min ≥ ½v_*(y−κ) ≥ (7/16)v_*y`. Sirve `r = 2/(7v_*)`.
- `xᵀAx ≥ γ xᵀDx`. Por (2), `xᵀAx ≥ ½v_*(y−2κ)|x|² ≥ (3/8)v_*y|x|²`; y `d_max ≤ y/8`. Sirve `γ = 3v_* ≤ 1`.
- `n_⊥ = 0`, porque `A` es definida positiva.

`r` y `γ` dependen sólo de `p₀`. Partes (b) y (d) (l. 1989–2010):

    ‖Q^{−1}‖_∞ ≤ C/y;   (Q^{−1})_uu ≤ C/y;   |(Q^{−1})_uv| ≤ C/y² (u≠v);              (3)
    existe T con TᵀAT = I,  ‖T‖₁, ‖T‖_∞ ≤ C y^{−1/2},  ‖T^{−1}‖_∞ ≤ C y^{1/2}.         (4)

### 1.2 Los dos picos
`θ ↦ θ + π𝟙` mueve cada `s_e` en `2π` y multiplica `G` por `e^{−iπΣd} = 1`, porque `Σd` es par. Sea `A₀ = S∖I`,
`a = |A₀| ≥ 31y/32`, `C₀ = Σ_{A₀}cos θ_u`, `D₀ = Σ_{A₀}sin θ_u`. El corrimiento cambia `C₀` por `−C₀`, y `{C₀ = 0}` tiene medida
nula. Entonces

    ∫_{[−π,π]^y} G = 2 ∫_{C₀>0} G.                                                    (5)

Sean `ρ = log y/√y` y `Ω = {|θ_u| ≤ ρ ∀u}`. `Ω ⊂ {C₀ > 0}`. No puede haber otro pico: es lo que prueba 1.3.

### 1.3 Cola fuera de las cajas, con prueba completa
IM no la prueba en su texto: para grados remite a Barvinok–Hartigan (Lema 5.3, l. 2395–2407). Acá se prueba directo.

**Lema (cola).** `∫_{ {C₀>0}∖Ω } |G| ≤ e^{−c log²y}·(2π)^{y/2}det(Q)^{−1/2}`, con `c = c(p₀) > 0`, para `y ≥ y₁(p₀)`.

*Prueba.* Sean `c₁ = v_*/50`, `K₀² = 1/c₁`, `ρ_s = ρ/K₀`, `F(θ) = Σ_{e∈O}(1−cos s_e)`, `M = {u : |θ_u| > ρ_s}`, `m = |M|`,
`N = S∖M` y `c₂ = 1/(110K₀²)`.

**(i) `F > c₂y log²y`.** Por (1), el aporte es `≤ (2π)^y e^{−v_*c₂ y log²y}`. Por Hadamard, `det Q ≤ (y/4)^y`, así que la
referencia es `≥ e^{−(y/2)log y}`. El cociente es `e^{−Ω(y log²y)}`.

**(ii) `F ≤ c₂y log²y` fuerza `m ≤ y/8`.** Todas las aristas de `A₀` están en `O`. Con
`Σ_{u,v∈A₀}cos(θ_u+θ_v) = C₀² − D₀²`, sale `2F ≥ a² − 2a − C₀²`. Como `C₀ > 0`,

    Σ_{A₀}(1−cos θ_u) = a − C₀ ≤ (2F+2a)/a.

Si `|θ_u| > ρ_s`, `1−cos θ_u ≥ ρ_s²/3 = log²y/(3K₀²y)`. Entonces
`m ≤ κ + 3K₀²y(2F+2a)/(a log²y) ≤ y/32 + (192/31)K₀²c₂y + O(y/log²y) ≤ y/8`, porque `(192/31)/110 < 0,0564`.

**(iii) Cota con `M` fijo.** Se descartan las aristas internas de `M`. Para las otras:
- en `N–N`, `|s| ≤ 2ρ_s`, y `1−cos s ≥ (s²/2)(1−ρ_s²/3)`;
- en `M–N`, `|s| ≤ π+ρ_s ≤ 3π/2`, y `1−cos s ≥ s²/25` (el cociente `(1−cos s)/s²` decrece en `[0, 3π/2]` y al final vale
  `0,0450`).

Luego `|G| ≤ e^{−q(θ)}`, con `q` forma cuadrática que domina en `θ_N` a `½(1−ρ_s²/3)Q_N`, donde
`Q_N = Σ_{e∈O[N]}v_e z_ez_eᵀ`. Además todos sus coeficientes son `≥ v_*/25`. Por (2) y
`Σ_{e⊂M}s_e² ≤ 2(m−1)|θ_M|²`,

    q(θ) ≥ (v_*/25)(y−2κ−2m)|θ|² ≥ c₁ y|θ|²,   porque 2κ+2m ≤ 5y/16 < y/2.             (6)

Para `θ_M` fijo, `q` es cuadrática en `θ_N`, con mínimo `≥ c₁y|θ_M|²` por (6). Integrando sobre todo `R^N`,

    ∫ e^{−q} dθ_N ≤ (2π)^{(y−m)/2} (1−ρ_s²/3)^{−y/2} det(Q_N)^{−1/2} e^{−c₁y|θ_M|²}.

**(iv) Determinantes.** Por Fischer, `det Q ≤ det(Q_{NN})·(y/4)^m`. Y `Q_{NN} − Q_N` es diagonal con entradas `≤ m/4`. Por
(2) en `N`, `λ_min(Q_N) ≥ v_*(y−m−2κ) ≥ v_*y/2`. Entonces `det Q_{NN} ≤ det(Q_N)·exp((m/4)Tr Q_N^{−1}) ≤ det(Q_N)e^{m/(2v_*)}`, y

    det(Q_N)^{−1/2} ≤ det(Q)^{−1/2} (y/4)^{m/2} e^{m/(4v_*)}.

**(v) Suma.** Fuera de `Ω` alguna coordenada de `M` pasa `ρ`; las otras `m−1` pasan `ρ_s`. Como `yρ² = log²y`,
`yρ_s² = c₁log²y` y `(1−ρ_s²/3)^{−y/2} ≤ e^{c₁log²y/5}`, el aporte relativo de todos los `M` es a lo sumo

    e^{c₁log²y/5} Σ_{m≥1} (C y^{3/2})^m m · e^{−c₁log²y − (m−1)c₁²log²y} ≤ e^{−c₁log²y/2}. ∎

La separación `ρ_s = ρ/K₀` es lo que hace que la ganancia de **una** coordenada grande, `c₁log²y`, le gane a la pérdida por
linealizar las chicas, `c₁log²y/5`.

### 1.4 La caja: cada hipótesis del Teorema 4.4
En `Ω`, `ln(1+p(e^{is}−1)) − ips = −½vs² − (i/6)v(1−2p)s³ + (1/24)v(1−6v)s⁴ + O(|s|⁵)`. El término lineal se cancela con
`e^{−id·θ}` porque `d` es la media. Entonces `G = e^{−θᵀAθ+f+h}`, con

    f = −iΨ₃ + Q₄,   Ψ₃ = Σ(1/6)v_e(1−2p_e)s_e³,   Q₄ = Σ(1/24)v_e(1−6v_e)s_e⁴,   sup_Ω|h| ≤ C y²ρ⁵ = C log⁵y/√y.

Es la misma `f` que IM (5.7), l. 2333–2362, sin los términos de `H^±`: acá las aristas de `E_I` no existen. Por eso **no** hace falta la
restricción `s_max ≤ c₁n^{1/6}` del Teor. 5.2 (l. 2366), que no alcanzaría para `κ` grande.

| Hipótesis de IM 4.4 | Verificación |
|---|---|
| `U(ρ₁) ⊆ T^{−1}(Ω) ⊆ U(ρ₂)` (l. 1572) | Por Obs. 4.5 (l. 1709) y (4): `ρ₁ = ρ/‖T‖_∞ ≥ c log y`, `ρ₂ = ρ‖T^{−1}‖_∞ ≤ C log y` |
| (a) `c₁(log n)^{1/2+ε} ≤ ρ₁ ≤ ρ₂` (l. 1575) | Con `ε = ½` |
| (b) gradiente (l. 1576) | En `T(U(ρ₁)) ⊆ Ω`, `\|f_j\| ≤ C yρ² = C log²y`. Queda `2ρ₁‖T‖₁\|f_j\| ≤ C log³y/√y` |
| (b) hessiana (l. 1578–1580) | Diagonal `≤ C yρ`, resto `≤ Cρ`: `‖H‖_∞ ≤ C√y log y`. Queda `4ρ₁²‖T‖₁‖T‖_∞‖H‖_∞ ≤ C log³y/√y` |
| (b) conclusión | Vale con `φ₁ = C log³y·y^{−1/6}`; `φ₁y^{−1/3} ≤ 2/3` para `y ≥ y₁` |
| (c) `ℜf ≤ g` (l. 1582) | `g = ℜf = Q₄` |
| (c)(i) (l. 1583) | En `T(U(ρ₂)) ⊆ U(Cρ)`, `\|g_j\| ≤ C yρ³`. Queda `2ρ₂‖T‖₁\|g_j\| ≤ C log⁴y/y ≤ (2φ₂)^{3/2}y^{−1/2}` con `φ₂ = C log^{8/3}y·y^{−1/3}` |
| (d) `\|f\|, \|g\| ≤ n^{c₃}e^{c₂xᵀAx/n}` en `R^n` (l. 1587) | `\|f\| ≤ Cy²(\|x\|³+\|x\|⁴)` y `xᵀAx/y ≥ (3/8)v_*\|x\|²`: `c₃ = 3`, `c₂ = c₂(p₀)` |
| Varianzas finitas, `h` acotada (l. 1588) | `f` es polinomio; `h` ya acotada |

La constante del teorema depende sólo de `c₁, c₂, c₃, ε` (l. 1595), o sea de `p₀`.

**Exponente y error.** `X ~ N(0, Q^{−1})`, porque `(2A)^{−1} = Q^{−1}`. De (3):
- `Var Z_e ≤ C/y`; `|Cov(Z_e,Z_f)| ≤ C/y` si comparten vértice y `≤ C/y²` si no;
- `|E Q₄| ≤ C`; `Var Ψ₃ ≤ C(y³·y^{−3} + y⁴·y^{−4}) ≤ C`;
- `Var Q₄ ≤ C(y³·y^{−4} + y⁴·y^{−6}) ≤ C/y`; las disjuntas dan `y^{−6}` porque toda contracción cruzada usa al menos dos
  covarianzas cruzadas;
- `E Ψ₃ = 0` y `Cov(Ψ₃, Q₄) = 0`, por paridad.

Entonces `E f + ½V f = Ξ + O(1/y)`. En la cota de `|K|` (l. 1596–1608), `Var ℑf = O(1)` y el último factor es `e⁰ = 1`. Queda

    |K| ≤ C(φ₁³ + φ₂³ + e^{−ρ₁²/2} + log⁵y/√y) ≤ C log⁹y/√y.

Con 1.2 y 1.3, y `(2π)^{−y}·2·π^{y/2}det(½Q)^{−1/2} = 2(2π)^{−y/2}det(Q)^{−1/2}`, sale K1. ∎

---

## 2. `|Ξ_O^δ − Ξ_j| ≤ Cκ/y`
**Lema K2.** Sean `p` en `K_y` y `p'` en `O`, en `[δ,1−δ]`, con `|p'_{uv}−p_{uv}| ≤ C₀(δ_u+δ_v)`, donde `δ_u = κ/y` en `I` y `κ²/y²` afuera, `κ ≤ y/32`.
Sean `Q, Ξ` y `Q', Ξ'` los de K1. Entonces `|Ξ−Ξ'| ≤ Cκ/y`.

*Prueba.* `Σ_uδ_u ≤ 2κ²/y`, luego

    Σ_{e∈O}|Δp_e| ≤ C y Σ_uδ_u ≤ Cκ².                                                 (7)

**Matrices.** Suma por fila de `Q−Q'`. En `I`: aristas quitadas `≤ Cκ`, más `C(y·κ/y + κ·κ/y + κ²/y) ≤ Cκ`. Afuera:
`C(κ·κ/y + y·κ²/y²) ≤ Cκ`. Entonces `‖Q−Q'‖_∞ ≤ Cκ`. Con `Σ = Q^{−1}`, `Σ' = Q'^{−1}` y `Σ−Σ' = Σ'(Q'−Q)Σ`,

    ‖Σ−Σ'‖_∞ ≤ Cκ/y².                                                                 (8)

Sean `V_e = z_eᵀΣz_e` y `C_ef = z_eᵀΣz_f`. Por (3) y (8), para cada `e`:

    V_e ≤ C/y;  |C_ef| ≤ C/y;  Σ_f|C_ef| ≤ C;  |ΔV_e| ≤ Cκ/y²;  Σ_f|ΔC_ef| ≤ Cκ/y.     (9)

(Cada vértice está en `≤ y` aristas; de ahí sale el factor `y` al sumar en `f`.)

Por Wick, con `a_e = v(1−6v)/24` y `b_e = v(1−2p)/6`,
`Ξ = 3Σ_e a_eV_e² − ½Σ_{e,f}b_eb_f(9V_eV_fC_ef + 6C_ef³)`. Diferencias, una por una:

| Cambio | Cota |
|---|---|
| `V²` en `Q₄` | `y²·(1/y)·(κ/y²) = κ/y` |
| `V_e` en `VVC` | `Σ_e\|ΔV_e\|·(1/y)·Σ_f\|C\| ≤ y²·κ/y²·1/y = κ/y` |
| `C` en `VVC` | `y²·y^{−2}·κ/y = κ/y` |
| `C³`, con `\|a³−b³\| ≤ 3max(a,b)²\|a−b\|` | `y²·y^{−2}·κ/y = κ/y` |
| Coeficientes y aristas de `E_I`: peso total `≤ Cκ²` por (7) | en `Q₄`, `κ²y^{−2}`; en `VVC` y en `C³`, `κ²·y^{−2}·C` |

Todo es `≤ Cκ/y`, porque `κ²/y² ≤ κ/y`. ∎

Como `κ ≥ 2`, `κ/y ≤ κ²/(2y)`: entra en `e^{Cκ²/y}`, y tiende a 0 cuando `κ²/y → 0`.

---

## 3. Existencia y tamaño de las inclinaciones
**Lema K3.** Sea `Γ` igual a `K_y` o a `O`, `κ ≤ y/32`, `p ∈ [2δ,1−2δ]` y `g ∈ R^y`. Hay `c₃, C₃ > 0` (de `p₀`) tales que, si `‖g‖_∞ ≤ c₃y`, existe un
único `η` cuya inclinación `p̃_e/(1−p̃_e) = e^{−s_e(η)}p_e/(1−p_e)` baja los grados medios exactamente en `g`:
`Σ_v(p−p̃)_{uv} = g_u`. Además `p̃ ∈ [δ,1−δ]` y `‖η‖_∞ ≤ C₃‖g‖_∞/y`. Si `supp g ⊆ I` y `‖g‖_∞ ≤ κ`, entonces
`|η_u| ≤ C₃κ/y` en `I` y `≤ C₃κ²/y²` afuera.

*Prueba.* El mapa `η ↦` (baja de grados) es el gradiente de una función estrictamente convexa cambiada de signo; su jacobiano es
`Q(η) = Σṽ_e z_ez_eᵀ`, definido positivo por (2). De ahí la unicidad. Se resuelve `η̇ = Q(η)^{−1}g`, `η(0) = 0`. Mientras `p̃ ∈ [δ,1−δ]`,
(3) da `‖η̇‖_∞ ≤ C₃‖g‖_∞/y`. Como `|p̃_e−p_e| ≤ ¼|s_e(η)| ≤ ½C₃c₃ ≤ δ/2` si `c₃` es chico, la trayectoria no sale del rango antes de `s = 1`; ahí la
baja es `g`. Con soporte en `I`, las entradas de (3) dan `|η̇_u| ≤ Cκ/y + κ·κ·C/y²` en `I` y `κ·κ·C/y²` afuera. ∎

**Primera inclinación (paso 1 de I).** `p_e ∈ [p₀,1−p₀]`, `g_u = μ_u(S_j) − t_j`. En la ventana, `|μ_u − μ̄_j| ≤ 2Lwy`. Entonces
`‖g‖_∞ ≤ |Δ_j| + 2Lwy ≤ c₃y` si `|Δ_j| ≤ δ₁y`, con `δ₁ = δ₁(p₀)` chico y `w ≤ w₀(p₀,L)`. Sale `η_j`, con

    ‖η_j‖_∞ ≤ C R_j,   R_j = Lw + (1+|Δ_j|)/y,

y, achicando `δ₁`, `p^j ∈ [p₀/2, 1−p₀/2] = [2δ, 1−2δ]`. Es el minimizador de `Λ_j`, por convexidad.

**Segunda inclinación (paso 4 de I).** Se parte de `p^j` sobre `O`. La media de afuera en `u ∈ I` es
`t_j − Σ_{v∈I}p^j_{uv}` y se quiere `d_u = t_j − deg_H(u)`. Entonces `g_u = deg_H(u) − Σ_{v∈I}p^j_{uv}`, con soporte en `I` y `|g_u| ≤ κ`. Por K3 existe
para `κ ≤ min(1/32, c₃)y`, deja `p̃ ∈ [δ,1−δ]` y tiene el tamaño que pide K2. **Es uniforme en `H`**: sólo se usó `0 ≤ deg_H ≤ κ−1`. La suma
`Σd = yt_j − 2|H|` es par. El factor de cambio de medida es `e^{Λ^O(δ)}`, con `Λ^O` convexa, `Λ^O(0) = 0` y `δ` su mínimo: es `≤ 1`.

**Determinante del paso 4.** Por concavidad de `ln det`,
`ln det Q_j − ln det Q_O^δ ≤ Tr((Q_O^δ)^{−1}(Q_j−Q_O^δ)) ≤ (C/y)(|E_I| + Σ_{e∈O}|Δp_e|) ≤ Cκ²/y`, por (3) y (7).

Con K1 y K2: **`G_j(t_j−deg_H)/P^j(A_{t_j}) ≤ (1+C log⁹y/√y) e^{Cκ²/y}` para todo `H`, todo `κ ∈ [2, min(1/32,c₃)y]` y todo `|Δ_j| ≤ δ₁y`.**

---

## 4. La suma sobre grados (paso 6), con las cuentas
De 2 y 3 de I y lo anterior, para `|Δ₁|, |Δ₂| ≤ δ₁y`:

    P(A_{S,t₁}∩A_{S',t₂}) ≤ (1+o(1)) e^{Cκ²/y + Cκ²R₁R₂} P(A_{S,t₁})P(A_{S',t₂}).       (10)

`κ²R₁R₂ ≤ ½κ²(R₁²+R₂²)` y `R_j² ≤ 3(L²w² + 1/y² + (1+Δ_j²)/y²)`. Además `κ²L²w² = (κ²/y)·L²yw²`, con `yw² → 0`. Sea `x = κ/y ≤ 1/√log n`. Entonces
(10) es a lo sumo `(1+o(1))e^{C'κ²/y}u₁(t₁)u₂(t₂)`, con `u_j(t) = P(A_{S_j,t})e^{C'x²Δ²}` y `Δ = t−μ̄_j`. **La suma doble se factoriza** en `(Σ_t u₁)(Σ_t u₂)`.

**Centro, `|Δ| ≤ log y`.** `x²log²y = (κ²/y)(log²y/y)`. Entonces `Σu_j ≤ e^{o(1)κ²/y}P(A_{S_j})`.

**Intermedio, `log y < |Δ| ≤ δ₁y`.** Sea `t⁰` el grado admisible más cercano a `μ̄_j`; `|t⁰−μ̄_j| ≤ 1`, porque los admisibles distan `≤ 2`. Sean `η⁰`
su inclinación y `Δ̃ = t−t⁰`.
1. *Exponente.* `Λ_t(η) = Λ_{t⁰}(η) + Δ̃Σ_uη_u`. En `η⁰+α𝟙`, con `∇Λ_{t⁰}(η⁰) = 0` y derivada segunda por arista `≤ ¼`,

       Λ_t(η_t) ≤ Λ_{t⁰}(η⁰) + Δ̃Ση⁰_u + αyΔ̃ + ½·¼·(2α)²·y(y−1)/2 ≤ Λ_{t⁰}(η⁰) + Δ̃Ση⁰_u + αyΔ̃ + ¼α²y².

   Con `α = −2Δ̃/y` los dos últimos suman `−2Δ̃² + Δ̃² = −Δ̃²`.
2. *`|Ση⁰_u| ≤ C`.* Sea `R = Lw+1/y`; por K3, `‖η⁰‖_∞ ≤ CR`. Sumando la ecuación de grados,
   `Σ_e(p_e−p̃_e) = y(μ̄_j−t⁰)/2`, de módulo `≤ y/2`. Por valor medio, `p_e−p̃_e = v̂_e s_e(η⁰)`. En la ventana `|v̂_e−v̄| ≤ CR`, con `v̄` constante.
   Como `Σ_e s_e = (y−1)Ση⁰_u`,

       (y−1)v̄|Ση⁰_u| ≤ y/2 + ½y²·CR·2CR,   o sea   |Ση⁰_u| ≤ C(1+yR²) ≤ C(1+L²yw²+1/y) ≤ C.

3. *Prefactor.* Por K1, `P(A_{S_j,t}) = e^{Λ_t(η_t)}·2(2π)^{−y/2}det(Q_t)^{−1/2}e^{Ξ_t}(1+o(1))`. El jacobiano de K3 a lo largo del segmento `t⁰ → t`
   da `‖η_t−η⁰‖_∞ ≤ C|Δ̃|/y`, luego `Σ_e|Δv_e| ≤ Cy|Δ̃|` y `|ln det Q_t − ln det Q_{t⁰}| ≤ (C/y)·Cy|Δ̃| = C|Δ̃|`. Y `|Ξ| ≤ C`.

Resulta

    P(A_{S_j,t}) ≤ e^{−Δ̃²+C|Δ̃|+C} P(A_{S_j,t⁰}).

Como `Δ² ≤ 2Δ̃²+2` y `C'x² ≤ C'/log n ≤ 1/8` para `n` grande, `u_j(t) ≤ e^{−¾Δ̃²+C|Δ̃|+C}P(A_{S_j})`. Sumando sobre `|Δ̃| ≥ log y − 1`,
`Σu_j ≤ e^{−½log²y}P(A_{S_j})` para `y ≥ y₁`.

**Extremo, algún `|Δ_j| > δ₁y`.** El número de aristas de `G[S_j]` se aparta de su media en `≥ δ₁y²/2`. Son `≤ y²/2` variables en `[0,1]`: Hoeffding da
`≤ 2e^{−δ₁²y²}` por grado, y hay `≤ y²` pares. Por H, `P(A_S)P(A_{S'}) ≥ (2πy)^{−(y−1)}`. El cociente es `≤ 2y²e^{−δ₁²y²+y log(2πy)} = o(1)`.

**Total.** `P(A_S∩A_{S'}) ≤ (1+o(1))e^{Cκ²/y}P(A_S)P(A_{S'})`, con `C = C(p₀)` y `o(1)` dependiente sólo de `(p₀,L,ε,n)`, para **toda** `x`, **todos**
`S, S'` de tamaño `y` en la ventana y **todo** `2 ≤ κ ≤ y/√log n`. Es la hipótesis 4.3 de la v2, y más fuerte que su «a.a.s. sobre los tipos». ∎

---

## 5. Control numérico
`k_controles.py` compara la probabilidad **exacta** de un vector de grados en `K_y − E_I`, después de inclinar, con la fórmula de K1.

| densidad | `y=6, κ=2` | `y=8, κ=2` | `y=10, κ=3` | `y=12, κ=3` |
|---|---|---|---|---|
| 0,50 | 0,9445 | 0,9522 | 0,9633 | 0,9730 |
| 0,35 | 0,9429 | 0,9682 | 0,9657 | 0,9737 |

El cociente exacta/fórmula se acerca a 1. `|Ξ_O^δ−Ξ_j|·y/κ` queda entre 0,09 y 0,37. Controla el factor 2, el determinante y los signos
de `Ξ`. **No prueba los órdenes** ni la uniformidad: eso es lo escrito arriba.

## 6. Dónde mirar primero en el gate
1. 1.3(iii): el mínimo de `q` en `θ_N` y que sumar las aristas `M–N` sólo agranda la hessiana.
2. 1.3(v): `c₁log²y` contra `c₁log²y/5`. Es el margen que cierra la cola.
3. La tabla de 1.4, contra las líneas citadas.
4. La segunda fila de la tabla de K2 y `Σ_f|ΔC_ef| ≤ Cκ/y`.

**Correcciones a I.** (a) En I se decía «mismos picos y mismas colas» sin prueba; ahora es 1.3. (b) El corte de `κ` para la LLT es `y/32`, no `y/√log n`;
este último se usa sólo en la sección 4, para `C'x² ≤ 1/8`.

**No afirmado.** Con `κ ≤ c₀(p₀)y` y `c₀` chico, la misma cuenta parece dar el cociente `≤ Ce^{Cκ²/y}`. No lo escribí, y no alcanza por sí solo para
`Ω(√n)`. Nada de esto toca #82.
