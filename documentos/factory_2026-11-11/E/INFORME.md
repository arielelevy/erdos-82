# Frente E — lado positivo: qué fuerza la resistencia al halving

**Frente E · claude (claude-fable-5-2) · 2026-11-11 · SIN GATE.**
Procedencia: sesión única del frente E de la factory del 11/11 (`../FACTORY.md`). Pruebas escritas
en esta nota; verificación propia con los instrumentos de `codigo/factory_2026-11-11/E/`.
Ningún enunciado de aquí tiene revisión independiente. #82, EST y P_L siguen **Abiertos**.
Antecedentes que se reutilizan y NO se re-derivan como novedad: el dual del LP sobre todo V
(`equipo_2026-10-08/B/INFORME.md` §1, §9), el lema de cuotas con Hoeffding (B §4), el lema de
`H_r(G)` y la identidad anclada (`consulta_halving_P4_2026-10-10.md`), el lema de sustitución
entera (`consulta_halving_entero_2026-10-10.md`). Lo que agrega este frente está marcado «nuevo».

## 0. Resumen por enunciado

| # | Enunciado | Etiqueta |
|---|---|---|
| L0 | Banda de grados: `spr(H[B]) ∈ [spr_B(e_out) − w, spr_B(e_out) + w]`; la banda no da ½ en general | **Probado** (identidad) + **Refutado** «banda ≥ m/2» (testigos §2) |
| L1 | Submuestreo: de todo `Y` y toda tasa `a` sale `S ⊆ Y`, `|S| ≥ a|Y| − √|Y|`, `spr(H[S]) ≤ a·spr(H[Y]) + 2t_Y` | **Probado** (Hoeffding; antecedente B §4) |
| T2 | Sandwich entero/fraccional: `(1−2t/D)·OPT*(H;D) − √m ≤ h_D(H) ≤ OPT*(H;D)` | **Probado** (nuevo como enunciado) |
| C3 | Piso y perfil: `h_D(H) ≥ ((D−2t)/s)·m − √m`; en particular `h(H) ≥ (1−τ)m/2 − √m` | **Probado** |
| C4 | **Proporcionalidad del spread**: si `H` resiste a nivel ε, todo `Y` con `|Y| ≥ (1+ε)m/2` cumple `spr(H[Y])/|Y| > (spr(H)/m)·(1−τ)/(1+ε+2m^{-1/2})` | **Probado** (nuevo) |
| T5 | Certificados amplificados: resistencia ⟹ `R_U ≤ (1+ε+2m^{-1/2})m/(1−τ) − |U|` para TODO `U ⊆ V` | **Probado** (nuevo; dual de B §1/§9 extendido a `U`) |
| C6 | Medidas de contraste: resistencia ⟹ existen `π⁺, π⁻` cerca de los grados extremos con `π⁺(N(v)) − π⁻(N(v)) ≈ s/m` en `L¹(v)` | **Probado** |
| C7 | Barrera para todo `θ` fijo en `[½,1)`: en `H_r(G)`, `spr(Y) ≤ θ·spr(H)` ⟹ `|Y| ≤ θ(1+2/r+o(1))|H|` | **Condicional** al lema de `H_r` (sin gate) |
| E2 | «Spread lineal + resistencia ⟹ módulo no trivial o gemelos» | **Refutado** (testigo `Q_t` con cruce bent; condicional al lema de sustitución entera para la retención) |
| E3a | Interpolación `h_D ≥ m(D+1)/(s+1)` en cografos | **Refutado** (cografo de orden 8) |
| E3b | Bipartición de spread en cografos | **Refutado** (cografo de orden 10, `s = 1`) |
| E3c | «Retención fraccional de cografos ≥ 2/3» | **Refutado** (`I_{1/2} ∨ (K_{2/5} ⊔ I_{1/10})`, `ρ* = 3/5` exacto) |
| E3f | **Cografos: `h(H) ≥ ⌈3m/5⌉` si `s ≥ 2`; fraccional `ρ* ≥ 3/5`** | **Medido** (todos los cografos `n ≤ 13`; adversario fraccional hasta 8 hojas); **Abierto** |
| E3d | Piso entero en cografos: `h_D ≥ ⌊m(D+1)/(s+1)⌋` | **Medido** (todos los cografos `n ≤ 11`, 0 violaciones); **Abierto** |
| E3e | Cluster graphs y multipartitos completos: `h ≥ m/2`; umbral: `F ≥ m/2` | **Probado** (elemental, §9.1) |
| A1 | (COLAPSO) resistencia a nivel ε ⟹ hay `Y`, `|Y| ≥ (½−Cε)m`, `spr(H[Y]) ≤ Cε·s` | **Abierto** — mejor candidato; test adversarial en §12 |

Lo que NO se obtuvo: ninguna cota inferior de `F` a partir de la resistencia (la forma inversa
`F ≳ (1/ε)^a·…`), ni EST en una clase. El obstáculo se nombra en §12.

## 1. Definiciones y notación

`H` grafo de orden `m ≥ 2`, matriz de adyacencia `A`, grados `d`, `a = δ`, `b = Δ`, `s = b − a`.
`spr(H[S])` es el spread del inducido; `spr(H[∅]) = 0`. Para entero `D ≥ 0`,

    h_D(H) = max{|S| : spr(H[S]) ≤ D},      h(H) = h_{⌊s/2⌋}(H).

`H` resiste a nivel ε si `h(H) < (1+ε)m/2`. Potencial: **`Ψ(Y) = spr(H[Y])/|Y|`**.

Ruido:

    t = t(H) = √(Δ · ln(4m) / 2),        τ = τ(H) = (4t+1)/s.

Para `Y ⊆ V`, `t_Y` es lo mismo con `H[Y]`; siempre `t_Y ≤ t`. Como `spr(H[S]) = spr(H̄[S])`
para todo `S`, en los enunciados con selección UNIFORME (C3, C4, C7) se puede reemplazar `Δ` por
`Δ* = min(Δ, m−1−δ)` corriendo el argumento en `H̄`; con `p` no uniforme el paso al complemento
cuesta `+1` en la ventana y no se usa.
El régimen útil es `s ≫ √(m ln m)` (ahí `τ → 0`); en spread lineal `τ = O(√(ln m / m))`.

Programa fraccional con soporte:

    OPT*(H; W) = max{ Σ_v p_v : p ∈ [0,1]^V,  max_{supp p}(Ap) − min_{supp p}(Ap) ≤ W }.

Para `U ⊆ V` no vacío, `LP_U(W)` es el LP con variables `p ∈ [0,1]^U`, `c` libre y restricciones
`c ≤ (A_U p)_v ≤ c + W` para todo `v ∈ U` (control sobre TODO `U`). Entonces
`OPT*(H;W) = max_U LP_U(W)` (tomar `U = supp p`), y `LP_V` es el LP de F4/B.

## 2. La banda de grados: qué da exactamente y por qué falla

**Lema L0 (Probado, identidad).** Sea `B = {v : x ≤ d(v) ≤ y}`, `w = y − x`, y
`e_out(v) = |N(v) ∖ B|`. Para `v ∈ B`, `d_B(v) = d(v) − e_out(v)`. Luego

    spr_B(e_out) − w  ≤  spr(H[B])  ≤  spr_B(e_out) + w,

donde `spr_B(e_out)` es el rango de `e_out` sobre `B`. ∎

Una banda de ancho `⌊s/2⌋` es un halving cuando el grado hacia AFUERA de la banda es constante
sobre la banda; nada en la definición de banda lo controla. En `H_r(G)` las dos medias bandas
(puntas, centros) SON módulos respecto del resto, `e_out` es constante en cada copia y cada una
da retención exactamente ½ (spread inducido `s_G`). Fuera de esa situación la banda puede valer
casi nada aunque el halving óptimo sea casi todo:

- **Testigo (Refutado «alguna banda con spread inducido ≤ ⌊s/2⌋ tiene ≥ m/2 vértices»).**
  Grafo etiquetado de orden 7, filas de adyacencia `[98, 57, 56, 22, 14, 7, 1]`, `s = 3`:
  mejor banda admisible 1 vértice, `h = 5`. Cografo de orden 11, filas
  `[1988,1988,1987,2000,1992,1984,191,127,575,319,63]`, `s = 2`: mejor banda 1, `h = 10`.
- **Medido** (`E_banda.jl`, exhaustivo): entre los 2.013.494 grafos etiquetados de orden 7 con
  `s ≥ 2`, 84.700 tienen toda banda admisible por debajo de `m/2`; en órdenes 4–6, ninguno.
  Entre cografos, 0/0/0/6/8/54/112/450 a órdenes 4–11. Es consistente con F5 (banda 0,47–0,56 a
  `n = 32`).

La banda se rescata sólo con cuotas mezcladas (B §3–4) o con el submuestreo de §3.

## 3. Lema de submuestreo

**Lema L1 (Probado).** Sean `Y ⊆ V` no vacío, `σ = spr(H[Y])`, `p ∈ [0,1]^Y` y
`z_v = Σ_{u∈Y, u∼v} p_u`. Sea `ω = max_{v∈Y} z_v − min_{v∈Y} z_v`. Existe `S ⊆ Y` con

    |S| ≥ Σ_u p_u − √|Y|      y      spr(H[S]) ≤ ω + 2 t_Y.

En particular, con `p ≡ a ∈ (0,1]`: `|S| ≥ a|Y| − √|Y|` y `spr(H[S]) ≤ aσ + 2t_Y`.

*Prueba.* Sean `X_u`, `u ∈ Y`, Bernoulli independientes de medias `p_u` y `S = {u : X_u = 1}`.
Para `v ∈ Y`, `d_S(v) = Σ_{u∈Y, u∼v} X_u` es suma de `deg_Y(v) ≤ Δ(H[Y])` variables
independientes en `[0,1]` de media `z_v` (no hay lazos: `X_v` no interviene). Hoeffding:
`P(|d_S(v) − z_v| ≥ t_Y) ≤ 2exp(−2t_Y²/Δ(H[Y])) = 1/(2|Y|)`; unión sobre `Y`: `≤ ½`.
Hoeffding para `|S| = ΣX_u`: `P(|S| ≤ Σp − √|Y|) ≤ e^{−2} < ½`. Con probabilidad positiva
valen ambos, y entonces para `v, v' ∈ S`: `d_S(v) − d_S(v') ≤ z_v − z_{v'} + 2t_Y ≤ ω + 2t_Y`.
∎

La desigualdad de Hoeffding para sumas de independientes acotadas es estándar; la cota de
la mgf de un Bernoulli centrado está derivada de forma autocontenida en B §4. Este lema es el
caso «una clase, con reemplazo» del lema de cuotas de B §4; lo que cambia es el uso (§§4–7).

**Control (Medido, `E_redondeo.py`).** `m = 2000–4000`, cinco familias (`G(n,½)`, bimodal,
`Q_t` circulante, dos `H_r(G)`), `Y = V` y `Y` = 60 % al azar, `a ∈ {¼,½,¾}`, 200 sorteos por
celda: éxito conjunto entre 191/200 y 200/200 (la cota probada pide `> 0,36`); desvío máximo
observado `≤ 1,03·t`, exceso de spread `≤ 0,46·(2t)`. La constante `2t` no está floja por un
orden de magnitud: es el factor `√(ln m)` de la unión.

*Observación (no usada; cita no leída en esta sesión).* Con discrepancia lineal
(Spencer 1985 + Lovász–Spencer–Vesztergombi 1986) `t` debería poder bajarse a `O(√m)`.
Queda como **Abierto de instrumento**; no cambia el régimen en más de `√(ln m)`.

## 4. Sandwich entero/fraccional

**Teorema T2 (Probado; nuevo como enunciado).** Para todo entero `D > 2t`,

    (1 − 2t/D) · OPT*(H; D) − √m  ≤  h_D(H)  ≤  OPT*(H; D).

Para el halving (`D = ⌊s/2⌋`, y si `s > 4t+1`):

    (1 − τ) · OPT*(H; s/2) − √m  ≤  h(H)  ≤  OPT*(H; s/2).

*Prueba.* Derecha: `p = 1_S`. Izquierda: sea `p` óptimo para `OPT*(H;D)` y `Y = supp p`.
`p' = (1−2t/D)p` tiene el mismo soporte y ventana `≤ D − 2t`. L1 da `S ⊆ Y` con
`spr(H[S]) ≤ D − 2t + 2t_Y ≤ D` y `|S| ≥ Σp' − √m`. Para la segunda línea,
`OPT*(H;W') ≥ (W'/W)·OPT*(H;W)` por el mismo escalado, con `W = s/2` y
`W' = ⌊s/2⌋ − 2t ≥ (s/2)(1−τ)`. ∎

Lectura: **cuando `s ≫ √(m ln m)` el halving entero ES el fraccional con soporte**, a factor
`1 − o(1)`. Esto precisa el alcance de una frase de B §9 («no se transfiere una mejora del LP
sobre todo V a retención de un inducido»): en este régimen SÍ se transfiere, porque
`LP_V ≤ OPT*`. Lo que no se transfiere es la recíproca: `OPT*` puede superar a `LP_V` (la
estrella: `LP_V/m = 0,525`, `h = m − 1`). Y nada de esto toca `s ≲ √(m ln m)`, que es donde
viven los últimos niveles de la cadena y el endgame (B §4 ya lo decía).

**Corolario C3 (Probado).** Para todo `Y` con `spr(H[Y]) = σ ≥ D − 2t_Y > 0`:
`h_D(H) ≥ ((D − 2t_Y)/σ)·|Y| − √|Y|`. Con `Y = V`: `h_D(H) ≥ ((D−2t)/s)m − √m` y

    h(H) ≥ (1 − τ)·m/2 − √m.

O sea: en spread grande la retención ½ − o(1) es gratis, y la pregunta de P_L es sólo el
`+ε`. (En spread chico es falso de raíz: un casi-regular aleatorio de spread 2 no tiene
inducidos de spread ≤ 1 de tamaño lineal.)

## 5. Proporcionalidad del spread (la respuesta a «¿qué desigualdad sale de promediar?»)

**Corolario C4 (Probado; nuevo).** Sea `H` resistente a nivel ε con `s > 4t + 1`. Entonces
para todo `Y ⊆ V` con `|Y| ≥ (1+ε)m/2`:

    Ψ(Y)  >  Ψ(V) · (1 − τ) / (1 + ε + 2m^{-1/2}).

*Prueba.* Como `|Y| ≥ (1+ε)m/2 > h(H)`, `σ = spr(H[Y]) > ⌊s/2⌋`. Tomar
`a = (⌊s/2⌋ − 2t_Y)/σ ∈ (0,1)` en L1: sale `S ⊆ Y` con `spr(H[S]) ≤ ⌊s/2⌋` y
`|S| ≥ a|Y| − √m`. Por resistencia `a|Y| − √m < (1+ε)m/2`, es decir
`σ/|Y| > (⌊s/2⌋ − 2t)/((1+ε)m/2 + √m) ≥ (s/m)(1−τ)/(1+ε+2m^{-1/2})`. ∎

En palabras: **un host que resiste el halving minimiza (a factor `1+ε+o(1)`) el spread por
vértice entre todos sus inducidos de más de la mitad**: ningún inducido grande es
proporcionalmente más regular que el host. Recíprocamente (C3), si existe `Y` con
`Ψ(Y) ≤ Ψ(V)/(1+ε')` y `spr(H[Y]) ≥ s/2`, hay halving con retención
`≥ (1−τ)(1+ε')/2 − m^{-1/2}`.

Relación con la identidad anclada: la selección aleatoria de densidad `(1+q)/2` es `χ` con
media `q`, y `E(Az)_v = 0`; C4 es exactamente lo que queda de «para toda `χ` con `q ≥ ε` el
vector `Az` no compensa `(1+q)d`» cuando se promedia sobre las `χ` producto soportadas en `Y`.
El promedio sobre productos NO uniformes es T5.

Relación con el presupuesto de C3: un paso `(ρ,θ)` multiplica `Ψ` por `θ/ρ`; con `θ = ½` y
`ρ = (1+ε)/2`, por `1/(1+ε)`. `a_L > 0` equivale a que `Ψ` baje. C4 dice que en el régimen de
spread grande la resistencia es la imposibilidad de bajar `Ψ` con inducidos mayores que la
mitad — por pasos uniformes; para pasos generales, T5.

**Control (Medido, `E_proporcionalidad.py`).** En `H_r(G)`, `Y` = copias enteras `(j₁,…,j₄)`,
todas las cuádruplas, `r = 4,…,64`: `min Ψ(Y)/Ψ(V)` sobre `|Y| ≥ 0,55m` vale
`0,9425; 0,9644; 0,9826; 0,9914; 0,9956`, siempre por encima de `1/(1+2/r)`. Consistente con C4
y con el lema de `H_r` a la vez (un fallo habría señalado error en alguno de los dos).

## 6. Certificados amplificados y medidas de contraste

**Dualidad (Probado; para `U = V`, `W = s/2` es B §9 con `A` en lugar de `K`).**
Para `U ⊆ V`, `k = |U|`, con `a_U, b_U, s_U, d_U` los grados de `H[U]`:

    LP_U(W) = k/2 + R_U(W)/2,
    R_U(W) = min_{μ ∈ ℝ^U, Σμ = 0} [ (2W − s_U)·M(μ) + D_U(μ) + ‖1_U − A_U μ‖₁ ],

con `M(μ) = Σμ⁺ = Σμ⁻` y `D_U(μ) = Σ(b_U − d_U)μ⁺ + Σ(d_U − a_U)μ⁻`.
*Prueba.* Sustituir `p = (1+g)/2`, `g ∈ [−1,1]^U`, `γ = 2c − a_U`: las restricciones son
`−(d_U − a_U) ≤ A_U g − γ1 ≤ (2W − s_U) + (b_U − d_U)`. El dual tiene multiplicadores
`μ⁺, μ⁻ ≥ 0` (con `Σμ⁺ = Σμ⁻` por `γ` libre) y `α, β ≥ 0` de la caja, con
`A_U(μ⁺−μ⁻) + α − β = 1`; minimizar en `α, β` da la norma `L¹`. Como los dos coeficientes de
un mismo vértice suman `2W ≥ 0`, se puede tomar `μ⁺, μ⁻` de soportes disjuntos. Primal factible
(`p = 0`) y acotado ⟹ dualidad fuerte. ∎
*Control:* `E_redondeo.py` (1.868 grafos, `U = V`) y `E_certificado.py` (2.142 casos con `U` y
`W` arbitrarios): primal contra dual por HiGHS, error máximo `8,9·10⁻¹⁶`.

**Teorema T5 (Probado; nuevo).** Si `H` resiste a nivel ε y `s > 4t+1`, entonces para TODO
`U ⊆ V`:

    R_U(s/2)  ≤  (1 + ε + 2m^{-1/2})·m/(1 − τ)  −  |U|.

En particular `R_V(s/2) ≤ ρ·m` con `ρ = (ε + τ + 2m^{-1/2})/(1 − τ)`.

*Prueba.* `|U|/2 + R_U/2 = LP_U(s/2) ≤ OPT*(H; s/2) ≤ (h(H) + √m)/(1−τ)` por T2. ∎

Comparación: la definición de resistencia sólo dice `R_U(⌊s/2⌋) < |U|` para `|U| ≥ (1+ε)m/2`
(porque `S` es halving ⟺ `1_S` es factible para `LP_S` ⟺ `R_S = |S|`). T5 lo amplifica a
`R_U ≲ (1+ε)m − |U|`: informa en cuanto `|U| > (1+ε)m/2`, y en `U = V` deja `R_V ≲ εm`.

**Corolario C6 (Probado): medidas de contraste.** Si `R_V(s/2) ≤ ρm` con `ρ < 1`, sea `μ`
óptimo, `M = M(μ)`, `π⁺ = μ⁺/M`, `π⁻ = μ⁻/M` (probabilidades en `V`). Entonces:

1. `(1−ρ)·m ≤ s·M ≤ (1+ρ)·m`;
2. `E_{π⁺}[b − d] + E_{π⁻}[d − a] ≤ ρ·s/(1−ρ)`: `π⁺` vive cerca del grado máximo y `π⁻`
   cerca del mínimo, a escala `ρ·s`;
3. con `c(v) = π⁺(N(v)) − π⁻(N(v))`:  `(1/m)·Σ_v |c(v) − 1/M| ≤ ρ·s/((1−ρ)m)`, y
   `1/M ∈ [s/((1+ρ)m), s/((1−ρ)m)]`.

*Prueba.* `1ᵀAμ = Σ_u d_u μ_u = sM − D(μ)` (escribir `d = b − (b−d)` en `μ⁺` y
`d = a + (d−a)` en `μ⁻`), y `|1ᵀAμ − m| ≤ ‖1 − Aμ‖₁`. Como `D + ‖1−Aμ‖₁ ≤ ρm` salen (1) y,
dividiendo por `M ≥ (1−ρ)m/s`, (2) y (3). ∎

En palabras: **en un host resistente, casi todo vértice ve a los vértices de grado alto (bajo
`π⁺`) más que a los de grado bajo (bajo `π⁻`) con el MISMO exceso `s/m`.** Es la forma
positiva y agregada del «análogo de K35 sin módulos» que pedía la consulta del 10/10: no es
un contraste entre dos conjuntos `X, Y` (eso B lo separó del halving con contraejemplo), sino
la constancia en `v` del contraste contra dos medidas extremales. Y T5 pide lo mismo dentro de
todo `U` mayor que la mitad.

**Tabla (Medido, `E_certificado.py`).** `R_V(s/2)/m` separa a las familias resistentes de los
controles:

| Host | `m` | `R_V/m` | desvío `L¹` rel. del contraste |
|---|---|---|---|
| `H_r(G)`, `r = 2, 3, 4, 6, 8`, `G = G(5,½)` | 40–160 | 0,133; 0,080; 0,045; 0,050; 0,030 | ≤ 0,05 |
| `Q_t` bent, `t = 8, 32, 128` | 16–256 | 0,125; 0,031; 0,008 | = `R/m` |
| estrella `K_{1,39}` | 40 | 0,050 | 0,05 |
| `G(64,½)`, `G(128,½)` | 64, 128 | 0,625; 0,758 | 0,52; 0,69 |
| bimodal aleatorio | 64, 128 | 0,465; 0,403 | 0,35; 0,23 |
| `(J∨J) ⊔ 4J`, `|J| = 8` | 48 | 0,750 | 0,74 |

En `H_4(G)`: `μ⁺` soportada en los centros (24 de 24) y `μ⁻` en las puntas (16 de 16). La
estrella muestra por qué hace falta la familia en `U`: `R_V` es chico y `h = m − 1`; el
certificado que falla es el de `U` = hojas. Los `m` de la tabla están muy por debajo del
régimen donde T5 es no vacío; la tabla mide `R_V`, no verifica T5.

## 7. Extensión de la barrera de `H_r` a todo `θ` fijo en `[½, 1)`

La consulta del 10/10 dejó pendiente (ítem 3) si la barrera de `θ = ½` pasa a otras parejas
`(ρ_L, θ_L)` de C3 §3.

**Corolario C7 (Condicional al lema de `H_r`, que está sin gate).** Sea `H = H_r(G)`, `|G| = n`,
`m = 4rn`. Para todo `θ ∈ [½, 1]` y todo `Y` con `spr(H[Y]) ≤ θ·spr(H)`:

    |Y| ≤ θ·m·(1 + 2/r + 2m^{-1/2})/(1 − τ),      τ = τ(H) = O(√(ln m / m)).

*Prueba.* Si `spr(H[Y]) ≤ ⌊s/2⌋ − 2t`, `Y` es halving y `|Y| ≤ (½ + 1/r)m ≤ θ(1+2/r)m`. Si no,
L1 con `a = (⌊s/2⌋ − 2t_Y)/spr(H[Y])` da un halving `S` con `|S| ≥ a|Y| − √m`, y
`|S| ≤ (½+1/r)m`; despejar usando `spr(H[Y]) ≤ θs` y `⌊s/2⌋ − 2t ≥ (s/2)(1−τ)`. ∎

**Consecuencia (Reducción, condicional).** Bajo ¬#82 con constante `C` y `θ₀ < 1` fijo, toda
familia P_L universal con `θ_L ∈ [½, θ₀]` tiene, sobre `H_r(G_j)` con `r = ⌊L/4C⌋`, `j → ∞`:
`ρ_L ≤ θ_L(1 + 2/r + o(1))`, luego `a_L ≤ ln(1 + 2/r + o(1))/ln(1/θ_L) ≤ (2/r + o(1))/ln(1/θ₀)`
y `L·a_L = O(C/ln(1/θ₀))`. O sea: **P_L universal con `θ_L ∈ [½, θ₀]` y `sup L·a_L = ∞` ya
implica #82 sin endgame**, igual que con `θ = ½`.

Lo que la barrera NO cubre, y por qué:
- `θ_L → 1` (pasos minúsculos): la cota `a ≤ ln(1+2/r)/ln(1/θ)` se vacía cuando
  `1 − θ ≲ 1/r`. Un paso así en `H_r(G)` es recortar los extremos de `G` en todas las copias,
  es decir, un paso dentro de `G`.
- `θ < ½`: en `H_r(G)` las dos puntas `2rG` dan `(ρ, θ) = (½, s_G/(2N−n+s_G))`, con
  `θ ≤ 1/(2r−1)` y `a = 1 − ln 2/ln(1/θ) → 1`. Es el paso no-halving de FACTORY §2 (con las dos
  puntas `ρ` es ½, no ¼). La barrera es propia de `θ ≥ ½`.

## 8. (E2) Spread lineal: qué sale y qué no

Con `s ≥ c·m`: `τ = O(√(ln m/m)/c)`. Entonces:

1. **(Probado, C3)** retención `≥ ½ − O(√(ln m / m)/c)` siempre.
2. **(Probado, T2)** retención `= OPT*(H; s/2)/m · (1 − o(1))`: decidir si hay halving con
   `½ + δ` es decidir el programa fraccional con soporte.
3. **(Probado, T5/C6)** si no lo hay, están los certificados de contraste en todo `U`.
4. **(Refutado)** «salvo estructura tipo sustitución». Testigo: `Q_t` = `K_t` (altos), `I_t`
   (bajos), cruce de Walsh `B_{uv} = f(u⊕v)`, `f(x,y) = bent(x) ⊕ y`, `t = 2^{2r+1}`.
   `E_Qt_bent.py`, `t = 8, 32, 128`: cruce `t/2`-regular, `σ₂ = 2, 4, 8`, spread `t − 1`
   (lineal: `m/2 − 1`), **primo** (la clausura modular de todo par es `V`) y **sin gemelos**.
   Por el lema de sustitución entera con `G = K₁` (derivación sin gate),
   `h/m < ½ + (2+σ₂)/t = 0,6875; 0,578` a `t = 32, 128`, y `→ ½`. A `t = 8` fuerza bruta:
   `h = 8 = m/2` exacto, `F = 8`. (CP-SAT a `t = 32`: «¿`|S| ≥ 33`?» quedó UNKNOWN en 240 s;
   no se lee.) En ese host no hay módulos ni clases de gemelos: las clases de grado NO son
   módulos. Lo que hay es el certificado de C6 con `π⁺` uniforme en altos y `π⁻` uniforme en
   bajos (`R_V/m = 1/t`), y dos mitades de spread inducido 0.
   La versión con `G` sustituido, `Q_t[G_j]`, tiene F chico bajo ¬#82 y ahí los módulos son
   sólo las copias de `G`; el cociente `Q_t` es primo.
5. En `H_r(G)` las clases de grado sí son módulos (uniones de copias), y C6 vale con las
   mismas medidas uniformes. Lo común a los dos ejemplos no es la sustitución: es **(i) el
   certificado de contraste y (ii) dos inducidos de media masa y spread relativo `O(ε)`**
   (puntas/centros; altos/bajos). (ii) es el candidato A1 de §12.

## 9. (E3) Cografos

EST es vacía en cografos y en ancho modular acotado (`F ≥ √m` por perfección, y
`n ≤ (αω)^{log₂ s}` en general), así que lo no vacío ahí es la alternativa de halving sola.

### 9.1 Lo que se prueba (elemental)

**E3e (Probado).** (a) Cluster graph `⊔K_{a_i}`, `a₁ ≤ … ≤ a_k`: tomar `min(a_i, a₁ + ⌊s/2⌋)`
vértices de cada clique da grados en `[a₁−1, a₁+⌊s/2⌋−1]` y, como
`a₁ + ⌊s/2⌋ ≥ (a₁ + a_k − 1)/2 + a₁/2 ≥ a_i/2`, tamaño `≥ m/2`. (b) Multipartitos completos:
por complemento. (c) Grafos umbral: los vértices de tipo «aislado» forman un independiente y
los de tipo «dominante» una clique, `F ≥ m/2`, `h ≥ m/2`.

### 9.2 Censo exacto (Medido)

`E_cografos.jl`: todos los cografos no etiquetados de orden `n ≤ 13` (conteos
`2, 4, 10, 24, 66, 180, 522, 1532, 4624, 14136, 43930, 137908`, coinciden con A000084),
`h` y `F` por fuerza bruta. Mínimo de `h/n` entre los de `s ≥ 2`:

| `n` | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|
| `min h/n` | 0,75 | 0,80 | 0,667 | 0,714 | 0,75 | 0,667 | 0,60 | 0,636 | 0,667 | 0,615 |

Nunca por debajo de 0,6 y sin tendencia en este rango; los mínimos caen en spread chico
(`s = 3, 5`). Estratificado por `s`, a `n = 13`: 0,692 o 0,615 para `s ≤ 9`, 0,769 para
`s = 10, 11`. En grafos generales el mínimo a `n = 7` es `4/7`.
⚠ Trampa del `m` chico: esto NO separa «cografos ≥ ½ + c» de «→ ½» (ver 9.4).

### 9.3 Tres candidatos refutados

- **E3a (Refutado).** `h_D(H) ≥ m(D+1)/(s+1)` para `0 ≤ D ≤ s`. Cografo de orden 8, filas
  `[194,193,200,196,224,208,191,127]`, `s = 4`, `D = 3`: `h_3 = 6 < 6,4`. (Vale en todos los
  grafos etiquetados de orden ≤ 6 y cografos ≤ 7; `E_hD_test.jl`.)
- **E3b (Refutado).** `V = X ⊔ Y` con ambos inducidos de spread `≤ ⌊s/2⌋`. Cografo de orden
  10, filas `[966,965,963,992,992,984,63,63,63,63]`, `s = 1` (6 violaciones a `n = 10`, 2 a
  `n = 11`; `E_cografos_conj.jl`). Los testigos impresos tienen `s = 1`; no se estratificó
  por `s`, así que la versión restringida a `s ≥ 2` queda sin decidir.
- **E3c (Refutado).** «La retención fraccional de un cografo es ≥ 2/3» (el valor de
  `K_{2/3} ⊔ I_{1/3}`). Testigo de tres hojas: `A = I_{1/2}`, unido por join a
  `B ⊔ C` con `B = K_{2/5}`, `C = I_{1/10}`. Grados `(0,5; 0,9; 0,5)`, `s = 0,4`. Con selección
  `(x,y,z)` los grados son `(y+z, y+x, x)`; soporte `{A,B}`: `x ≤ 0,2`, masa `0,6`; soporte
  completo: `y ≤ 0,2`, `x ≤ 0,2 + z ≤ 0,3`, masa `≤ 0,6`; los demás soportes dan `≤ 0,5`.
  **`ρ* = 3/5` exacto** (cuenta a mano; `E_cotree_frac.py` da `0,6008` por búsqueda). Es el
  límite continuo del minimizador entero de orden 10, `I_5 ∨ (K_4 ⊔ K_1)`, `h = 6`.

### 9.4 Lo que queda (Abierto, Medido)

- **E3d (Medido).** `h_D(H) ≥ ⌊m(D+1)/(s+1)⌋` para todo cografo y todo `0 ≤ D ≤ s`:
  0 violaciones en todos los cografos `n ≤ 11` (149.332 pares `(H,D)`). Incluye
  `F ≥ ⌊m/(s+1)⌋` y `h ≥ ⌊m/2⌋`. En el continuo es C3; su contenido es de spread chico.
  En grafos generales es falso para `m` grande y `s` chico (casi-regulares aleatorios).
- **E3f (Medido; candidato de clase).** *Todo cografo con `s ≥ 2` tiene `h(H) ≥ ⌈3m/5⌉`; en el
  continuo `ρ* ≥ 3/5`, con igualdad en el testigo de E3c.* Evidencia: (i) censo exhaustivo
  `n ≤ 13`: el mínimo de `h` es `3,4,4,5,6,6,6,7,8,8` a `n = 4,…,13`, contra
  `⌈3n/5⌉ = 3,3,4,5,5,6,6,7,8,8` — cero violaciones, igualdad en ocho de diez órdenes;
  (ii) adversario fraccional (`E_cotree_frac*.py`, `E_cotree_refina.py`): mínimos
  `0,6008; 0,6042; 0,6040; 0,6007; 0,6135; 0,6009` con `L = 3,4,5,6,7,≤8` hojas — ninguno
  por debajo de `3/5`. ⚠ Poder del adversario: búsqueda local aleatoria de minutos; control de
  poder: la misma búsqueda sobre cocientes generales de 4 partes baja a `0,609` en 11 s y la de
  grafones de 3 partes (`E_colapso.py`) llega a `0,504`. No es prueba de que el ínfimo sea `3/5`.
  Si valiera, **la resistencia a nivel `ε < 1/5` exigiría `P₄` inducidos** (el cociente de
  `H_r` es `P₄`), que es la primera versión de EST-halving en una clase.
- **Obstáculo nombrado.** No hay invariante inductivo cerrado por complemento: en una unión
  las ventanas de grado de las componentes deben coincidir, y en un join se corren por el
  tamaño seleccionado en el otro lado (la compatibilidad de rangos `[c_i+a_i, c_i+b_i]` de B
  §12–13). Toda hipótesis «local en el grado» que probé (pesos por vértice, cuadrícula de
  ventanas, partición) o no es simétrica por complemento o está refutada arriba.

## 10. Filtro de las 4 operaciones y de las familias

Los enunciados L1–C7 son implicaciones desde la resistencia o cotas incondicionales, no
afirmaciones «F chico ⟹ X»; el filtro se les aplica como control de no vacuidad y de
consistencia:

- **Complemento:** `h`, `s`, `Ψ` y el predicado de resistencia son invariantes. `OPT*` y `R_U`
  lo son salvo el término diagonal (la ventana de `Āp` difiere de la de `Ap` en a lo sumo
  `max p − min p ≤ 1`; es el motivo por el que B §8 usa `K = A + I/2`); a la escala `τ·s` de
  estos enunciados es invisible. El certificado de C6 se transporta con `π⁺ ↔ π⁻`.
- **Copias `kH`:** `Ψ(kH) = Ψ(H)/k` y C4 aplicado a `kH` con `Y` = una copia es consistente:
  una copia tiene `|Y| = m/k`, fuera del rango de C4 para `k ≥ 2`.
- **`G ⊔ Ḡ`, `G ⊔ (G∨G)`, `(J∨J) ⊔ kJ`:** no resisten (`(J∨J)⊔kJ` retiene `k/(k+2)`), y en
  efecto violan la conclusión de C4 (`Y = kJ` tiene `Ψ` menor) y tienen `R_V/m = 0,75`.
- **`H_r(G)`, `Q_t[G]`:** resisten; C4 y C6 se verifican ahí (§5, §6).
- **A1 (COLAPSO)** es agregado (un inducido de media masa), no puntual; pasa por `H_r(G)`
  (puntas), `Q_t[G]` (altos) y sus complementos. No es invariante por injerto de `o(m)`
  vértices salvo que se enuncie con `|Y| ≥ (½ − Cε)m`, que es como está.

## 11. Respuesta a los tres blancos

- **(E1)** Forma inversa: de la resistencia NO sale una cota inferior de `F`. Sale (Probado)
  la minimalidad de `Ψ` (C4) y la familia de certificados de contraste (T5/C6). La estructura
  «`t ≳ 1/ε` conjuntos disjuntos dos a dos homogéneos» es vacía tal como está escrita: en
  `Q_t` bent cualquier partición de la clique la cumple.
- **(E2)** Resuelto en el sentido de §8: ½ − o(1) gratis; `½ + δ` ⟺ programa fraccional;
  «módulos» refutado; lo forzado es el certificado.
- **(E3)** Nada probado más allá de E3e; tres candidatos refutados; E3d y E3f medidos. E3f
  (retención `≥ 3/5` en cografos) es el candidato de clase con mejor evidencia.

## 12. Mejor candidato abierto y su obstáculo

**A1 (COLAPSO; Abierto).** Existe `C` tal que, si `H` resiste a nivel ε y `s ≫ √(m ln m)`,
hay `Y ⊆ V` con `|Y| ≥ (½ − Cε)m` y `spr(H[Y]) ≤ Cε·s`.

Por qué importa: daría, para cada host de spread grande y cada `ε₀` fijo, o un halving con
ganancia `ε₀` (`a = log₂(1+ε₀)`) o un paso `(ρ,θ) = (½ − Cε₀, Cε₀)` con
`a = 1 − ln(1/ρ)/ln(1/θ)`: un `a_L` **constante positivo, sin hipótesis de F chico**, hasta
spread `≈ √(m ln m)`. Es coherente con C7: la barrera de `H_r` es de `θ ≥ ½` y el colapso usa
`θ` chico. Es un enunciado incondicional sobre grafos (no equivalente a #82 por el filtro: no
menciona `F`), y por eso mismo puede ser falso.

Qué lo sostiene: vale en todas las obstrucciones del repo (`H_r(G)`, `Q_t[G]` con cualquier
cruce, sus complementos); en los grafones aditivos `W(x,y) = f(x)+f(y)` la resistencia exacta
fuerza dos valores de `f` con masas iguales (cuenta de §12.1).

**Test adversarial (Medido, `E_colapso.py`; criterio fijado antes de correr: A1 se da por
refutado a nivel de grafón si aparece una sucesión con `ρ* → ½` y `χ` acotado lejos de 0).**
Grafones escalonados de `K` partes con densidades libres en `[0,1]`; `ρ*` exacto y
`χ_μ` = mínimo spread relativo de una selección fraccional de masa `≥ μ`; se minimiza
`(ρ* − ½) − ¼·min(χ_{0,40}; 0,4)`, 330 s por `K`.
`K = 3`: todos los mínimos colapsan a dos partes, `ρ* = 0,504`, `χ_{0,45} = χ_{0,40} = 0`.
`K = 4`: mejor compromiso `(ρ*, χ_{0,45}, χ_{0,40}) = (0,542; 0,125; 0,100)`, es decir
`ε = 0,084` con `χ_{0,40}/ε ≈ 1,2`; otro punto `(0,566; 0,314; 0,176)`. Ningún punto con
`ρ* < 0,52` y `χ > 0`. **No refuta A1 y fija `C ≳ 1,2`.** Alcance: `K ≤ 4`, búsqueda local;
el adversario no tiene control de poder propio para `χ` (no se conoce un óptimo de referencia).

**Obstáculo nombrado.** C6 da medidas `π±` que pueden estar concentradas en pocos vértices,
y el control del contraste es `L¹` respecto de la medida UNIFORME en `v`: no dice nada del
contraste visto desde los propios soportes de `π±`. Para pasar de «contraste constante» a «el
soporte de `π⁻` (o de `π⁺`) induce spread `O(εs)` y tiene masa ≈ ½» hace falta usar la familia
completa de T5 (todos los `U`), no sólo `U = V`; el paso que falta es elegir `U` en función
del `μ` óptimo de `V` (por ejemplo `U = V ∖ supp π⁺`) y mostrar que el nuevo certificado es
incompatible con que `supp π⁻` tenga spread grande. Es un argumento de estabilidad de LP sin
compacidad obvia: los `R_U` no son monótonos en `U`.

### 12.1 Cuenta en grafones aditivos (Probado, elemental)

Si `W(x,y) = f(x)+f(y)` con partes de pesos `w_i` y valores `f_i`, la selección `x` tiene
grados `f_i·X + Φ(x)` con `X = Σx`, así que la ventana sobre el soporte `U` es
`X·rango_U(f)` y `ρ* = max_U min(w(U), R/(2·rango_U(f)))`, `R = rango(f)`. `ρ* = ½` obliga a
`w(U) ≤ ½` para todo `U` con `rango_U(f) < R`: sólo dos valores de `f`, con pesos ½ y ½. Con
`f` uniforme en un intervalo `ρ* = 1/√2`.

## 13. Código y corridas

Todo en `codigo/factory_2026-11-11/E/`. Julia 1.12.6 sin paquetes; Python 3.14
(`AppData/Local/Python/pythoncore-3.14-64/python.exe`, con numpy, scipy, ortools — ⚠ la ruta
`python3.13.exe` de AGENTS.md ya no existe en esta máquina). Ningún proceso propio queda vivo.

| Script | Qué hace | Salida |
|---|---|---|
| `E_cografos.jl` (+ `E_cografos_lib.jl`) | censo exacto de `h`, `F` en cografos `n ≤ 13` | `E_cografos_n13.log` |
| `E_hD_test.jl` | interpolación sin piso (E3a) | `E_hD_test.log` |
| `E_cografos_conj.jl` | piso (E3d), bipartición (E3b), `min F/n` | `E_cografos_conj.log` |
| `E_banda.jl` | banda contra `h` exacto | `E_banda.log` |
| `E_redondeo.py` | control de L1 y dualidad `U = V` | `E_redondeo.log` |
| `E_proporcionalidad.py` | C4 en `H_r(G)` por copias enteras | `E_proporcionalidad.log` |
| `E_certificado.py` | dualidad con `U, W` arbitrarios; tabla `R_V/m` | `E_certificado.log` |
| `E_Qt_bent.py` | primalidad, gemelos, `σ₂`, `h` de `Q_t` bent | `E_Qt_bent.log` |
| `E_cotree_frac.py`, `E_cotree_frac_largo.py`, `E_cotree_refina.py` | adversario fraccional en cografos | `E_cotree_frac_L6.log`, `_L7.log`, `E_cotree_refina_s21.log` |
| `E_colapso.py` | test adversarial de A1 en grafones escalonados | `E_colapso_K3.log`, `_K4.log` |

Corridas de fondo (todas terminadas): censo `n = 13` (≈ 2 min), banda `n = 7` (≈ 3 min),
adversarios fraccionales (400 s ×2, 330 s ×3, 100 s ×3). CP-SAT sobre `Q_32` bent: una decisión
(`|S| ≥ 33`) UNKNOWN a 240 s y 4 hilos; el proceso se detuvo y el resto de umbrales no se corrió.

## 14. Qué haría el turno siguiente

1. Gate con instrumento propio de L1/T2/C4/T5 (son cortos) y de la cuenta de C7.
2. E3f: buscar la prueba por inducción en el cotree con estado `(tamaño, mín, máx)` por nodo
   (unión: suma tamaños y une ventanas; join: corre cada ventana por el tamaño del otro lado),
   o refutarla con un adversario exacto sobre cotrees de 9–12 hojas (el LP por soporte escala
   como `2^L`; conviene un DP sobre el cotree en lugar de enumerar soportes).
3. A1: adversario con `K = 5–8` partes y control de poder; en paralelo, intentar la prueba en
   el caso exacto (`R_U = 0` para todo `U` mayor que la mitad) en grafones escalonados.
