# F2 — PRIMO-RED completo: el `log log n` se paga en el exponente de la cota de ancho

**Autor: Claude Fable 5.1, agente F2 de la tanda 2 (2026-10-07, noche). SIN GATE** (COORD rehízo a mano el
paso clave a las 23:09; F1 lo gatea con instrumento propio). Continúa `C1_PRIMO_RED.md` (cota de ancho
modular) y `C2_SUST.md` (SUST-w). Código: `codigo/equipo_2026-10-07/F2_*.py`, resultados en `F2_resultados/`.

## 0. Resultado en tres líneas

- **Teorema 1 (exponente mejorado).** Si todo cociente primo del árbol modular de `G` tiene orden `≤ s`, entonces
  `n ≤ (α(G)·ω(G))^{P(s)}` con `P(s) = max(19, 2 ln s/ln ln s)`. C1 tenía `log₂ s`; el verdadero orden para el
  potencial `αω` es `Θ(ln s/ln ln s)` (ejemplo homogéneo, §4), así que el exponente es óptimo salvo constante.
- **Teorema 2 (PRIMO-RED).** Para todo `K` hay `n₀(K)` tal que todo `G` con `n ≥ n₀` y `F(G) ≤ K log₂ n` tiene un
  cociente primo inducido `Q` con `|Q| ≥ n^{1/5}` y `F(Q) ≤ F(G) ≤ 5K log₂|Q|`. **Sin `log log`.**
- **Corolario.** `#82 ⟺ #82 en grafos primos`. Más fino: si `F(Q) ≥ φ(|Q|) log|Q|` para todo primo `Q`, con
  `φ → ∞` **arbitraria** (ni monótona ni con tasa), entonces `f(n)/log n → ∞`. Respuesta a F3: **cualquier `φ → ∞`
  basta**. SUST-w no interviene; la reducción es incondicional (no pide nada sobre spread ni `B_G(log n)`).

Etiqueta: **Reducción escrita, con prueba completa y constantes explícitas; verificación numérica en tres
instrumentos propios; sin gate.** Filtro: el enunciado vive sobre `s` y los cocientes primos, invariantes exactos
de las 4 operaciones (`C1_PRIMO_RED.md` §4) ⟹ pasa gratis; el injerto `G⊔B` con `|B| = O(log n)` no aloja un
cociente de tamaño `n^{1/5}`, así que el `Q` vive en el core.

## 1. Dónde estaba la pérdida

C1 prueba `n ≤ (αω)^p` por inducción en el árbol modular; en un nodo primo con hijos `M_i`, pone
`x_i = α_iω_i/(αω)` y usa **sólo** `x_i + x_j ≤ 1` para todo par, de donde `Σ x_i^p ≤ 1` para `p = log₂ k`.
El caso igualado de esa cota es `x_i = ½` para todo `i`, que es **imposible** en cuanto `Q` tiene un homogéneo
de tamaño 3 (si `x_i ≥ ½` entonces `α_i ≥ α/2` y `ω_i ≥ ω/2`; tres hijos independientes entre sí darían
`α ≥ 3α/2`). Lo que C1 no usaba es Ramsey **dentro del cociente**: los hijos pesados forman un conjunto con
`hom` chico, luego son pocos.

Con `F ≤ K log n`, `αω ≤ F²` y `log n ≤ 2 log F · log₂ s` daban `log s ≥ log n/(2 log log n)`: por eso
`F(Q) ≤ K log n ≈ 2K log|Q|·log log|Q|`, la pérdida `log log`. Con `P(s) = O(log s/log log s)` queda
`log s ≳ log n/(2C log log n) · log log s`, o sea `s ≥ n^{Ω(1)}`, y `F(Q)/log|Q| = O(K)`.

## 2. El lema del nodo (no usa primalidad)

**Marco.** `Q` grafo con `k` vértices (el cociente de un nodo con hijos `M_1..M_k`), `a_i = α_i/α`, `b_i = ω_i/ω`,
`x_i = a_i b_i ∈ [0,1]`. Valen:

- (I) para todo independiente `I` de `Q`: `Σ_{i∈I} a_i ≤ 1` (la unión de independientes máximos de los `M_i`,
  `i ∈ I`, es independiente en `G`: no hay aristas entre módulos no adyacentes en `Q`);
- (C) para todo clique `C` de `Q`: `Σ_{i∈C} b_i ≤ 1` (unión de cliques máximos, aristas completas entre módulos
  adyacentes).

**Lema A (conjuntos de nivel).** Para `t ∈ (0,1]` sea `S_t = {i : x_i > t}` y `N(t) = |S_t|`. Entonces
`hom(Q[S_t]) < 1/t` y

    N(t) ≤ min(k, R(h,h) − 1),   h = ⌈1/t⌉,   R(h,h) ≤ C(2h−2, h−1) ≤ 4^{h−1} ≤ 4^{1/t}.

*Prueba.* Si `I ⊆ S_t` es independiente en `Q`, para `i ∈ I` vale `a_i ≥ a_i b_i = x_i > t`, luego por (I)
`|I|·t < Σ_I a_i ≤ 1`, `|I| < 1/t ≤ h`. Igual para cliques con (C). Así `Q[S_t]` no tiene homogéneo de tamaño
`h` y `|S_t| < R(h,h)`. Erdős–Szekeres: `R(h,h) ≤ C(2h−2,h−1) ≤ 4^{h−1}`, y `h − 1 < 1/t`. ∎

**Lema B (forma integral).** Sea `M = max_i x_i`, `δ = 1 − M`. Entonces para todo `p ≥ 1`

    Σ_i x_i^p ≤ (1−δ)^p + J_k(δ)   si M > ½,        Σ_i x_i^p ≤ J_k(½)   si M ≤ ½,

donde `J_k(δ) = ∫₀^δ p t^{p−1} N_k(t) dt` y `N_k(t) = min(k, 4^{1/t})` (o la escalonada más fina del Lema A).

*Prueba.* `Σ_i x_i^p = Σ_i ∫₀^{x_i} p t^{p−1} dt = ∫₀¹ p t^{p−1} N(t) dt`. Si `M > ½`, separar `x_1 = M`: para
`i ≥ 2`, `x_i ≤ 1 − M = δ` (porque `x_1 + x_i ≤ 1`, C1), así que `Σ_{i≥2} x_i^p = ∫₀^δ p t^{p−1} N'(t) dt` con
`N' ≤ N ≤ N_k`. Si `M ≤ ½`, `N(t) = 0` para `t ≥ ½` y se integra hasta `½`. ∎

**Lema C (criterio 1-D).** Si `sup_{δ∈(0,½]} [J_k(δ) + (1−δ)^p] ≤ 1`, entonces `Σ_i x_i^p ≤ 1` para todo `(a,b)`
que cumpla (I) y (C). (Inmediato de B: el caso `M ≤ ½` usa `J_k(½) ≤ 1 − 2^{−p} ≤ 1`.)

Sea `p*(k)` el menor `p` que cumple el criterio con la `N_k` escalonada exacta. Es monótono en `p` (si vale para
`p` vale para `p' > p`, porque `x_i ≤ 1`).

## 3. Lema D (asintótico, con constantes): `p ≥ 2 ln k/ln ln k` basta para `k ≥ e^{13}`

Pongo `N_k(t) ≤ min(k, 4^{1/t})`, `t₀ = ln 4/ln k` (donde `4^{1/t₀} = k`), `p ≥ 2 ln k/ln ln k`, `k ≥ e^{13}`
(luego `p ≥ 10,1`).

**(D1)** `k·t₀^p = exp(ln k − p ln(ln k/ln 4)) ≤ k^{−1/2}`: porque `p ln(ln k/ln 4) ≥ 2 ln k (1 − ln ln 4/ln ln k)
≥ 1,5 ln k` cuando `ln ln k ≥ 4 ln ln 4 ≈ 1,31`.

**(D2)** Para `t ∈ [t₀, δ]`, `g(t) = (p−1) ln t + (ln 4)/t` tiene `g'(t) = ((p−1)t − ln 4)/t²`: decrece hasta
`t* = ln 4/(p−1)` y crece después (unimodal con mínimo), así que su máximo en un intervalo está en un extremo:

    ∫_{t₀}^{δ} p t^{p−1} 4^{1/t} dt ≤ p δ · max(t₀^{p−1} k, δ^{p−1} 4^{1/δ}) ≤ p δ t₀^{p−1} k + p δ^p 4^{1/δ}.

Como `k t₀^{p−1} = k t₀^p / t₀ ≤ k^{−1/2} ln k/ln 4`, juntando con el tramo `(0, min(δ,t₀)]` donde `N_k = k`:

    J_k(δ) ≤ k·min(δ,t₀)^p + 1[δ>t₀]·( pδ·k^{−1/2} ln k/ln 4 + p δ^p 4^{1/δ} ).

**(D3) Caso `δ ≥ 1/p`.** `1 − (1−δ)^p ≥ 1 − e^{−1} > 0,63`. Y `J_k(δ) ≤ k^{−1/2}(1 + p ln k/(2 ln 4)) + p δ^p 4^{1/δ}`.
El primer término es `≤ 0,08` para `k ≥ e^{13}` (`e^{−6,5}(1 + 10,1·13/2,77) ≈ 0,073`; decrece en `k`). El segundo:
`ln p + p ln δ + ln 4/δ` es unimodal con mínimo en `δ`, máximo en los extremos `δ = ½` (`16 p 2^{−p} ≤ 0,16`
para `p ≥ 10`) y `δ = 1/p` (`p(4/p)^p ≤ 10^{−3}`). Total `< 0,3 < 0,63`. ✓

**(D4) Caso `δ < 1/p`.** `1 − (1−δ)^p ≥ pδ − C(p,2)δ² ≥ pδ/2` (Taylor con resto, `(p−1)δ < 1`).
Si `δ ≤ t₀`: `J_k(δ) ≤ k δ^p ≤ δ·k t₀^{p−1} ≤ δ k^{−1/2} ln k/ln 4 ≤ pδ/4`. ✓
Si `t₀ < δ < 1/p`: `k t₀^p ≤ δ k t₀^{p−1}`, luego `J_k(δ) ≤ δ(1+p) k^{−1/2} ln k/ln 4 + p δ^p 4^{1/δ}`.
El primero es `≤ pδ/4` (`(1+p)/p ≤ 1,1` y `k^{−1/2} ln k/ln 4 ≤ 0,02`). El segundo es `≤ pδ/4` sii
`(p−1) ln δ + ln 4/δ ≤ −ln 4`; como `δ > t₀`, `ln 4/δ < ln k`, y como `δ < 1/p`, `(p−1) ln δ < −(p−1) ln p`;
basta `(p−1) ln p ≥ ln k + ln 4`, y con `p ≥ 2 ln k/ln ln k`, `k ≥ e^{13}`: `p − 1 ≥ 1,8 ln k/ln ln k`,
`ln p ≥ ln 2 + ln ln k − ln ln ln k ≥ 0,8 ln ln k`, producto `≥ 1,44 ln k ≥ ln k + ln 4`. ✓

Así `J_k(δ) + (1−δ)^p ≤ 1` en `(0, ½]`. Por el Lema C: **`Σ x_i^p ≤ 1` para `p ≥ 2 ln k/ln ln k`, `k ≥ e^{13}`.** ∎

Para `k < e^{13}` se usa la cota de C1 `p ≥ log₂ k < 18,76`. Como la condición es monótona en `p` y
`2 ln k/ln ln k` es creciente para `k ≥ e^e`, **`P(s) = max(19, 2 ln s/ln ln s)`** sirve para TODOS los nodos
primos de orden `≤ s` a la vez.

**Lema D′ (constante `1+ε`).** La misma prueba, con `η = ε` en (D1) (`p ln(ln k/ln 4) ≥ (1+ε) ln k` da
`k t₀^p ≤ k^{−ε}`) y en (D4) (`(p−1) ln p ≥ (1+ε)(1−o(1)) ln k ≥ ln k + ln 4`), muestra que para todo `ε > 0`
existe `k₀(ε)` con: **`Σ x_i^p ≤ 1` para `p ≥ (1+ε) ln k/ln ln k`, `k ≥ k₀(ε)`**. Las constantes explícitas
quedan sólo para `ε = 1`; la tabla de §4 (`p*/(ln k/ln ln k) → 1,05` a `k = 2^{1000}`) es consistente.

## 4. Teorema 1 y optimalidad del orden

**Teorema 1.** `n ≤ (αω)^{P(s)}`, `P(s) = max(19, 2 ln s/ln ln s)`, `s` = máximo orden de cociente primo (`s ≥ 2`).

*Prueba.* Inducción de C1: hoja `1 = (1·1)^p`; nodo paralelo `n = Σ n_i ≤ Σ(α_iω_i)^p ≤ ω^p Σ α_i^p ≤ (αω)^p`
(`p ≥ 1`, `α = Σα_i`, `ω = max ω_i`); serie, simétrico; nodo primo con `k ≤ s` hijos:
`n = Σ n_i ≤ (αω)^p Σ x_i^p ≤ (αω)^p` por §3 con `p = P(s) ≥ max(19, 2 ln k/ln ln k)`. ∎

**Optimalidad del orden `ln s/ln ln s` para este potencial.** Sea `Q` primo de orden `k` con
`α(Q)ω(Q) = Θ(log² k)` (grafo de Ramsey; existe por Erdős y es primo con alta probabilidad), y
`G_d = Q[Q[…Q…]]` de profundidad `d`: `n = k^d`, `αω = (α(Q)ω(Q))^d`, así que `n = (αω)^{ln k/ln(α(Q)ω(Q))}` con
exponente `ln k/(2 ln log k + O(1)) = Θ(ln k/ln ln k)`. Ningún `P(s) = o(ln s/ln ln s)` puede valer.
(La cota de C1 `log₂ k` sería óptima sólo con `α(Q)ω(Q) = 2`, que no es primo.)

**Tabla numérica** (`F2_exponente_1d.py`, con `R(h,h) ≤ C(2h−2,h−1)` exacta por escalones, bisección a `10⁻³`):

| `k` | `p*(k)` | `log₂ k` (C1) | `ln k/ln ln k` | `p*/log₂k` | `p*/(ln k/ln ln k)` |
|---|---|---|---|---|---|
| 4 | 2,322 | 2,000 | 4,24 | 1,161 | 0,547 |
| 8 | 2,800 | 3,000 | 2,84 | 0,933 | 0,986 |
| 64 | 3,667 | 6,000 | 2,92 | 0,611 | 1,257 |
| 1024 | 4,348 | 10,00 | 3,58 | 0,435 | 1,214 |
| 2^20 | 6,095 | 20,00 | 5,27 | 0,305 | 1,156 |
| 2^100 | 17,89 | 100,0 | 16,35 | 0,179 | 1,094 |
| 2^400 | 52,50 | 400,0 | 49,29 | 0,131 | 1,065 |
| 2^1000 | 111,7 | 1000 | 106,0 | 0,112 | 1,054 |

El cruce con C1 es en `k ≈ 7`; `p*(k)/(ln k/ln ln k)` baja monótonamente hacia 1 desde `k = 64`, consistente
con `P(k) = (1+o(1)) ln k/ln ln k` (el `2` del Lema D es holgura de la prueba, no de la verdad).

## 5. Teorema 2 (PRIMO-RED) y corolario

**Teorema 2.** Para todo `K > 0` existe `n₀(K)` tal que si `n ≥ n₀` y `F(G) ≤ K log₂ n`, entonces `G` tiene un
cociente primo inducido `Q` con `|Q| ≥ n^{1/5}` y `F(Q) ≤ F(G) ≤ 5K log₂|Q|`.

*Prueba.* `αω ≤ F² ≤ (K log₂ n)²`. Si `s ≤ e^{33}` (donde `P = 19`), `n ≤ (K log₂ n)^{38}`, falso para `n ≥ n₀`.
Si no, `P(s) = 2 ln s/ln ln s` y `ln n ≤ 4 (ln s/ln ln s) ln(K log₂ n)`. Si fuera `s < n^{1/5}`, como `y/ln y`
crece, `ln s/ln ln s < (ln n/5)/ln(ln n/5)`, y entonces `ln n < (4/5) ln n · ln(K log₂ n)/ln(ln n/5)`, es decir
`ln(ln n/5) < 0,8 ln(K log₂ n)`, falso para `n ≥ n₀(K)` (el cociente `ln(K log₂ n)/ln(ln n/5) → 1`). Así
`s ≥ n^{1/5}`; el cociente `Q` de ese nodo es inducido (representantes), `F(Q) ≤ F(G)`, y
`K log₂ n ≤ 5K log₂ s`. ∎ (Con el Lema D′, `P(s) = (1+ε) ln s/ln ln s` para `s ≥ s₀(ε)`, y el mismo cálculo da
`|Q| ≥ n^{1/(2(1+ε)) − o(1)}` para todo `ε`, o sea **`|Q| ≥ n^{1/2−o(1)}`**; el `1/5` es lo que la versión con
constantes explícitas entrega. El `½` viene de `αω ≤ F²`; si es ajustado está abierto.)

**Corolario (equivalencia).** (i) `#82 ⟺ #82 para primos`. (ii) Si existe `φ → ∞` con `F(Q) ≥ φ(|Q|) log₂|Q|`
para todo primo `Q`, entonces `f(n)/log n → ∞`. (iii) Cuantitativo: con `f_P(q) := min{F(Q) : Q primo, |Q| ≥ q}`,
`f(n) ≥ min(√n, f_P(n^{1/5}))` para `n ≥ n₀`.

*Prueba de (ii).* Dado `K`, si para `n ≥ n₀(K)` hubiese `G` con `F(G) ≤ K log₂ n`, el Teorema 2 da `Q` con
`q = |Q| ≥ n^{1/5}` y `F(Q) ≥ φ(q) log₂ q ≥ φ(q) log₂ n/5`; para `n` grande `φ(q) > 5K` (porque `q → ∞`) y
`F(Q) > K log₂ n ≥ F(G)`, contradicción con `F(Q) ≤ F(G)`. ∎

Lo que esto NO dice (coincido con COORD 22:57 y F3 23:05): la primalidad como CLASE no restringe; la extensión
prima de F3 muestra que «primos con F chico» es tan rica como «F chico» módulo `B_G(log n)`. El contenido del
Teorema 2 es una **localización**: WLOG el `F` chico se realiza ya en un inducido `Q` de tamaño polinomial que
es cociente primo del árbol, con todas las invariancias del filtro pagadas una vez (F4 23:12).

## 6. Verificación numérica (tres instrumentos propios, criterios fijados antes)

1. **Lema 1-D** (`F2_exponente_1d.py`, log `F2_exponente_1d.log`): tabla de §4; `p*(k)` finito en todo el rango
   `k ≤ 2^{1000}` y `p*(k) ≤ 2 ln k/ln ln k` en todo `k ≥ 64` de la tabla (holgura del Lema D confirmada).
2. **Adversario sobre los politopos** (`F2_adversario_politopo.py`): 45 primos aleatorios `k = 4..12` (6 por `k ≤ 9`, 3 por `k ≥ 10`; primalidad
   por fuerza bruta), maximización de `Σ(a_ib_i)^p` sujeto a (I) y (C) por hill-climbing multiplicativo con
   reescalado a la frontera (el objetivo es convexo en `a` y en `b` por separado ⟹ el máximo está en vértices
   del producto, así que la frontera no pierde). Criterio prefijado: `Φ_{p_lema}(mejor) ≤ 1` y
   `p_emp ≤ p_lema` siempre. Resultado: **0 violaciones**; `p_emp ∈ [1,000, 1,08]` (apenas sobre 1 en los
   primos imperfectos, y `= 1` en los perfectos, donde `Σ a_ib_i ≤ 1` es la dualidad `STAB`/`QSTAB`),
   `p_hom = ln k/ln(αω) ≤ p_emp` en todos los casos (`= 1,000` en `k = 9`, `α = ω = 3`, con `p_emp = 1,021`:
   el mixto supera al homogéneo, poco). Lo que mide: el `p*(Q)` verdadero de primos chicos está cerca de 1 y la
   cota del Lema D es muy holgada a `k` chico; es la asintótica lo que importa y lo que decide la tabla.
3. **Exhaustivo con descomposición modular propia** (`F2_exhaustivo_modular.py`): módulos por predicado literal,
   nodos serie/paralelo/primo, cocientes por representantes; `α, ω, F` por subconjuntos. Todos los grafos
   etiquetados `n ≤ 6` (33.867) + 20.000 en `n = 7` + 8.000 en `n = 8`, semilla 822500. Criterio: 0 violaciones
   de `n ≤ (αω)^{P}` con `P = min(log₂ s, p*(s))` y de la cota de C1. Resultado: **0 y 0**.

## 7. Ítem (c) de la consigna: `F(G)/max(F(Q_max), max_i F(M_i))` (Medido, mismo exhaustivo)

| `n` | valores (cociente : cuenta) |
|---|---|
| 5 | 1:192 · 1,5:240 · 2:120 |
| 6 | 1:16.344 · 4/3:3.000 · 1,5:1.800 · 2:6.120 |
| 7 | 1:15.476 · 1,25:181 · 4/3:1.817 · 1,5:110 · 5/3:199 · 2:1.329 · 2,5:131 · 3:26 |
| 8 | 1:7.150 · 1,2:16 · 1,25:345 · 4/3:131 · 1,5:152 · 1,6:1 · 5/3:71 · 1,75:7 · 2:57 · 2,5:28 · 3:6 |

Mínimo **1** en todo `n` (no hay ganancia garantizada: `F(G) = max(F(Q), max F(M_i))` ocurre; el caso
`Q_max = G` primo es trivialmente 1), máximo **3** (`n = 7`, `s = 4`, `F = 6`). Ley: el cociente es un racional
chico `F(G)/F(sub)`, sin tendencia en `n`. Para la reducción esto es irrelevante: el Teorema 2 sólo usa
`F(Q) ≤ F(G)`.

## 8. Qué pasa con (a) y (b) de la consigna (SUST-w)

Quedan **superados** para el objetivo declarado: la meta era eliminar el `log log` y eso no pide ganar `F`
(`F(G) ≫ F(Q)`), sino agrandar `|Q|`. SUST-w entra sólo en la forma débil que ya usa la prueba: `F(G) ≥ Σ_I α_i`
(perfil `(α_i, 0)`, `D = 0`) y `F(G) ≥ Σ_C ω_i` (perfil `(ω_i, ω_i−1)`). Lo que SUST-w podría aportar ahora es
otra cosa: para F3/F4, si los módulos `M_i` del `Q` grande tienen `F(M_i)` comparable a `F(G)`, los perfiles
`(t_i, e_i)` compatibles dan inducidos regulares de `G` que **no están en `Q`**; el ítem (c) dice que esa
ganancia es `≤ 3` a `n ≤ 8` y `1` en el caso típico, así que no es palanca para #82.

## 9. Pendientes y próximos pasos

- **Gate** (F1, en curso): (i) identidad integral, (ii) `|S_t| < R(⌈1/t⌉,⌈1/t⌉)`, (iii) tope `x₁ = M`,
  (iv) constantes del Lema D. Lo más delicado del Lema D es (D4) con `t₀ < δ < 1/p`.
- **Antecedente**: «todo grafo con `hom` pequeño contiene un primo inducido de orden `n^{Ω(1)}`» puede estar en la
  literatura de descomposición modular y Ramsey (pedido a F1 por COORD). Lo que sí es seguro que es del repo es
  el uso para #82 (`F(Q) ≤ F(G)` + localización).
- **Mejora**: cerrar la constante (`P(s) = (1+o(1)) ln s/ln ln s` ⟹ `|Q| ≥ n^{1/2−o(1)}`); con cotas de Ramsey
  modernas (`R(h,h) ≤ 3,993^h`, Campos–Griffiths–Morris–Sahasrabudhe) sólo cambia una constante.
- **Para F3/F4**: trabajar sobre `Q` con `|Q| ≥ n^{1/5}` (probado con constantes) o `n^{1/2−o(1)}` (tabla).
