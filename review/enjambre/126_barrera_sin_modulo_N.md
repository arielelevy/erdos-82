# 126 · Quitar el «módulo N» de la barrera del informe 13

24/12/2026. Procedencia: un agente (Fable 5.2), **sin gate**. La sesión se cortó una vez y se retomó.

**Aviso sobre el criterio.** El encargo pide cotejar «contra el Lean línea por línea». La nota N **no está
formalizada**: el Lean de `~/howe82` (existe; no lo abrí para esto) es la prueba ajena de #82 y no trata el modelo
aleatorio de N. No hay Lean contra el cual cotejar N″; `ESTADO: PROBADO` no es alcanzable con ese criterio. Lo que
se entrega es la cuenta escrita y cotejada contra las fuentes en texto.

**Qué leí en la fuente** (todo en esta copia del repo):
- `review/2026-12-23/N_solapamiento_lineal.md`, entera; `H_hipotesis_4_1.md`, entera; `I_hipotesis_4_3.md`, entera.
- `review/2026-12-23/v3_propuesta.tex`: l. 100–362 (enunciados, ec. `eq:c`, prueba del teorema) y l. 363–440 y
  560–780 (prueba de `prop:llt`, enunciado de `prop:onecopy`, `lem:xi`, `lem:tilt`, `lem:common`, grados fijos, suma
  sobre grados).
- `paper/publicados/regular_induced_typebased.tex` l. 613–670: Lemas `lem:anti`, `lem:bigoverlap` (4.8), `lem:hyp`
  (4.9) de la v2, con sus pruebas.
- `review/enjambre/13_techo_bajo_raiz_de_n.md` §4 y `18_gate_techo_bajo_raiz.md` §3.

**Qué NO leí y doy por bueno:** la prueba de `prop:onecopy` (K1; v3 l. 440–560, pasos 1–4), sólo su enunciado y un
grep de sus citas; `K_llt_una_copia.md` salvo las líneas donde aparece la ventana; Barvinok–Hartigan 1.4 e
Isaev–McKay 4.4/4.9 (fuentes externas, no están en el repo).

---

## 1. Enunciado (N″, un poco afinado)

Sea `p₀ ∈ (0,1/2]`, `v₀ = p₀(1−p₀)`, `ω₀ := √(v₀/8)`. Sean `c₀, C₀, K₀` las constantes de `prop:cor` (N1) y `C₁ ≥ 1`
la del Lema 4.8; todas dependen sólo de `p₀`. Se definen

    C₂ = ln C₁ + ½ln(1/c₀) + ½ln(2π) + 1/10,   β = (c₀/e)·e^{−(C₂+1)/c₀},   A = 2/β,
    A* = e^{2+C₀c₀},   K' = K₀e^{C₀A*²} + K₀ + 2.

**N″.** Existe `y₀ = y₀(p₀)` tal que **para todo** `y ≥ y₀`, **todo** grafo aleatorio sobre un conjunto de vértices
con aristas independientes y `p_e ∈ [p₀,1−p₀]`, y **todo** conjunto de vértices `B` con `M = |B| ≥ A·y^{3/2}` y

    (OSC)   |p_uv − p_u'v| ≤ λ := ω·y^{−1/2}   para todos u, u', v ∈ B distintos, con algún ω ≤ ω₀,

vale `P(G[B] tiene un subgrafo inducido regular de orden y) ≥ 1/K'`.

Diferencias con el enunciado del informe 13 §4.1, ninguna de fondo:
- 13 escribe `A = ω/(2c²)` con `c² = min((c₀ω/4e)e^{−(C₂+1)/c₀}, ω/4)`. Como `c₀ ≤ 1/32`, el mínimo es el primer
  término y **`ω` se cancela**: `A = (2e/c₀)e^{(C₂+1)/c₀} = 2/β`. `A` no depende de `ω`. (PROBADO, cuenta de una línea.)
- La hipótesis (OSC) es una cota superior, así que vale para todo `ω ≤ ω₀`; no hace falta `ω ≤ 1/2` aparte
  (`ω₀ ≤ √(1/32) < 1/2`).
- `y₀` depende sólo de `p₀`: en N el umbral depende de `L` sólo a través de `Lw√y = Lω ≤ ω₀` (ver paso P3).

## 2. Prueba, paso por paso

Convención: «sólo (OSC)» quiere decir «sólo (OSC), `p_e ∈ [p₀,1−p₀]` e independencia de aristas dentro de `B`».
`A_S` = «`G[S]` es regular»; `A_{S,t}` = «`G[S]` es `t`-regular»; `μ_u(S) = Σ_{z∈S∖u} p_uz`; `μ̄_S` su promedio.

**P0. Tres consecuencias de (OSC).** PROBADO.
- (a) `|p_e − p_e'| ≤ 2λ` para pares `e, e' ⊂ B`. Si `e = uv`, `e' = u'v'` disjuntos: `uv → u'v → u'v'`, dos
  aplicaciones de (OSC) con la simetría `p_ab = p_ba`. Si comparten un vértice, una.
- (b) `|μ_u(S) − μ_v(S)| ≤ (y−2)λ` para `u, v ∈ S ⊆ B`, `|S| = y`: `μ_u − μ_v = Σ_{z∈S∖{u,v}}(p_uz − p_vz)`; el
  término `p_uv` aparece en las dos sumas y se cancela. Es `eq:drift`.
- (c) `yλ² = ω² ≤ v₀/8`.

**P1. Cota inferior local (`prop:llt`, = H).** Para `y ≥ y₁(p₀)`, todo `S ⊆ B`, `|S| = y`, y todo entero `t` con `ty`
par y `|t − μ̄_S| ≤ 2`: `P(A_{S,t}) ≥ (2πy)^{−(y−1)/2}`.
- `q = t/(y−1)`; `μ̄_S/(y−1)` es el promedio de los `p_e`, luego `|q − p_e| ≤ 2λ + 2/(y−1)` por P0(a). Sólo (OSC).
- Caso homogéneo `P_q`: `P_q(A_{S,t}) ≥ (2πy)^{−(y−1)/2}·γ₁2^y/(2√(πy))`. **Insumo externo: BH13 Teor. 1.4**, usado
  con error relativo ½ y uniforme en `q ∈ [p₀/2, 1−p₀/2]`. No ve los `p_e`. No lo cotejé: CITA (H tiene gate de un
  agente que dice haberlo cotejado).
- Cambio de medida + Jensen: `ln[P(A)/P_q(A)] ≥ −Σ_e (q−p_e)²/(p_e(1−p_e)) ≥ −K`, con
  `K ≤ (2·4λ² + 2·4/(y−1)²)·C(y,2)/v₀ ≤ (4λ²y² + 8)/v₀ = (4ω²y + 8)/v₀ ≤ y/2 + 8/v₀`. Rehecho: usa P0(a), P0(c),
  que `P_q` es constante en `A_{S,t}` y que la marginal de cada arista en el uniforme sobre `t`-regulares es `q`.
- Cierre: exponente `y(ln2 − ½) − ½ln(4πy) + ln γ₁ − 8/v₀ > 0` para `y` grande en términos de `p₀`.
- Consecuencia: `P(A_S) > 0`, porque siempre hay un `t` admisible a distancia `≤ 2` de `μ̄_S`.

**P2. Lemas de la v2, leídos con su prueba.** PROBADO (elementales, releídos).
- 4.7 (`lem:anti`): Bernoullis independientes en `[p₀,1−p₀]`, `sup_t P(S_κ = t) ≤ C/√(κv₀)`. Fourier.
- 4.8 (`lem:bigoverlap`): `P(A_S∩A_{S'}) ≤ P(A_S)·y·(C₁/√κ)^{y−κ}` para `κ ≥ 2`. Usa sólo independencia y el rango de
  `p_e`: se condiciona a todo salvo las aristas entre `T = S∩S'` y `S'∖T`; cada `v ∈ S'∖T` impone una suma de `κ`
  Bernoullis sobre aristas disjuntas. **No usa (OSC) ni la ventana.** `C₁ = C₁(p₀)`; se toma `≥ 1`.
- 4.9 (`lem:hyp`): `M ≥ 3y` ⟹ `h(κ) ≤ (eμ̃/κ)^κ`, `μ̃ = y²/(M−2y)`. Combinatoria pura.

**P3. Correlación hasta solapamiento lineal (`prop:cor`, = N1).** Para `y ≥ y₀(p₀)`, `S, S' ⊆ B`,
`2 ≤ κ ≤ c₀y`: `P(A_S∩A_{S'}) ≤ K₀e^{C₀κ²/y}P(A_S)P(A_{S'})`. Cotejado contra v3 l. 610–773, salvo K1.
1. *Primera inclinación.* `g_u = μ_u(S_j) − t_j`, `|g_u| ≤ |Δ_j| + (y−2)λ ≤ δ₁y + ω√y ≤ c₃y` para `y ≥ y₀(p₀)`
   (P0(b); acá es donde el umbral de N «depende de `L`», y sólo por `Lω ≤ ω₀`). `lem:tilt` (K3) da `η_j` único con
   `‖η_j‖_∞ ≤ C₃‖g‖_∞/y ≤ CR_j`, `R_j = λ + (1+|Δ_j|)/y`. `lem:tilt` está enunciado para `p_e ∈ [2δ,1−2δ] =
   [p₀/2,1−p₀/2]` **arbitrarias**: no ve tipos. Su prueba usa `eq:floor`/`eq:inv`, que salen del paso 1 de K1 y de
   IM18 Lema 4.9 (no leído).
2. *Identidad por aristas comunes* (`lem:common`). Exacta; usa independencia y que la densidad `dP/dP^j` es constante
   sobre los `t_j`-regulares. Peso total `Π_{e∈E_I}[1 + (p¹_e−p_e)(p²_e−p_e)/(p_e(1−p_e))] ≤ e^{Cκ²R₁R₂}`, por
   `|p^j_e − p_e| ≤ ½‖η_j‖_∞`. De (OSC) usa sólo el `R_j` del punto 1.
3. *Grados fijos* (`eq:Gj`). Segunda inclinación `ζ` soportada en `I`, `‖g‖_∞ ≤ κ ≤ c₃y`, costo `e^{Λ(ζ)} ≤ 1`
   (mínimo de una convexa que vale 0 en 0). K1 dos veces (sobre `O` y sobre `K_y`), `lem:xi` para determinantes y
   correcciones. **Nada de (OSC)**: todo para `p` arbitrarias en `[δ,1−δ]`. Da `G_j/P^j(A) ≤ 2e^{Cκ²/y}`.
4. *Suma sobre grados.* `κ²R_j² ≤ C(κ²λ² + κ²/y² + (κ/y)²Δ_j²)` y `κ²λ² = ω²κ²/y ≤ κ²/y` (P0(c)).
   - Centrales (`|Δ| ≤ log y`): `(κ/y)²Δ² ≤ κ²/y`. Nada más.
   - Intermedios: `Λ_t(η_t) ≤ Λ_{t⁰}(η⁰) + Δ̃Ση⁰_u − Δ̃²` (convexidad, derivada segunda `≤ ¼`), y `|Ση⁰_u| ≤ C`.
     **Este es el único lugar donde (OSC) entra de un modo distinto de `R_j`:** se usa `|v̂_e − v̄| ≤ CR` con `v̄`
     constante, que sale de P0(a) («todos los `p_e` a distancia `≤ 2λ`») y de `‖η⁰‖_∞ ≤ CR`. Cuenta rehecha:
     `(y−1)v̄|Ση⁰| ≤ y/2 + C·C(y,2)·R·R`, y `y²R² ≤ 2(yω² + 1)`, luego `|Ση⁰| ≤ C(1 + ω²) ≤ C`. Sólo (OSC).
     Comparación de prefactores entre `t` y `t⁰`: K1 y `eq:inv`; sin tipos.
   - Extremos: Hoeffding (independencia) contra P1.
   Con `c₀ = min(1/32, c₃, (8C₄)^{−1/2})`, las tres franjas dan N1. `c₀, C₀, K₀` dependen sólo de `p₀`.

**P4. Una ventana.** PROBADO dado P1–P3 (álgebra rehecha, con `β` en lugar de `4c²/ω`).
- `M ≥ Ay^{3/2}` y `y ≥ 16/A²` dan `M ≥ 4y`, luego `M ≥ 3y` y `M − 2y ≥ M/2`:
  `μ̃ = y²/(M−2y) ≤ 2y²/M ≤ (2/A)√y = β√y`. Como `β ≤ 1`: `μ̃²/y ≤ 1`.
- `X̃ = Σ_{S⊆B,|S|=y} 1_{A_S}/P(A_S)` (bien definida por P1), `E X̃ = N = C(M,y)`,
  `E X̃² = Σ_{S,S'} ρ(S,S') ≤ N² Σ_κ h(κ)ρ̄(κ)`.
- `κ ≤ 1`: sin aristas comunes, `ρ = 1`. Aporta `≤ 1`.
- `2 ≤ κ ≤ min(A*μ̃, c₀y)`: P3 da `ρ̄ ≤ K₀e^{C₀κ²/y} ≤ K₀e^{C₀A*²μ̃²/y} ≤ K₀e^{C₀A*²}`; `Σh ≤ 1`.
- `A*μ̃ < κ ≤ c₀y`: `κ²/y ≤ c₀κ`, `hρ̄ ≤ K₀(eμ̃e^{C₀c₀}/κ)^κ < K₀e^{−κ}`. Suma `≤ K₀`.
- `c₀y < κ ≤ y`: de 4.8 y P1, `ρ̄ ≤ y(C₁/√κ)^{y−κ}(2πy)^{(y−1)/2}`. Con `ln κ ≥ ln y − ln(1/c₀)` y `C₁ ≥ 1`:
  `ln ρ̄ ≤ (κ/2)ln y + ½ln y + y[ln C₁ + ½ln(1/c₀) + ½ln 2π] ≤ (κ/2)ln y + C₂y` si `y/10 ≥ ½ln y`.
  `ln h ≤ κ(1 + ln(μ̃/(c₀y))) ≤ κ(ln(eβ/c₀) − ½ln y) = −κ(C₂+1)/c₀ − (κ/2)ln y`. Los `ln y` se cancelan:
  `ln(hρ̄) ≤ −κ(C₂+1)/c₀ + C₂y ≤ −y`. Suma `≤ ye^{−y} ≤ 1`.
- Total `E X̃² ≤ K'N²`. Cauchy–Schwarz: `P(X̃ > 0) ≥ (E X̃)²/E X̃² ≥ 1/K'`, y `X̃ > 0` da un inducido regular de orden
  `y` en `G[B]`. ∎

`n` no aparece en ningún paso. La Prop. 4.5 (primer momento) no se usa.

## 3. Qué pasos de N usan algo más que la cota de oscilación

| Paso de N / v3 | Qué usa | ¿Más que (OSC)? |
|---|---|---|
| Chernoff: toda ventana tiene `≥ wn/2` tipos | tipos i.i.d. uniformes en `[0,1]` | **Sí.** En N″ se reemplaza por la hipótesis `|B| ≥ Ay^{3/2}` |
| `y = ⌈c√n⌉`, `M ≥ wn/2` ⟹ `eq:mu` | relación entre `n`, `y`, `M` | **Sí** (del modelo). En N″: `μ̃ ≤ β√y` directo de `|B|` |
| «Dado `x`, aristas independientes» | independencia condicional | Es hipótesis del modelo en N″ |
| `W` Lipschitz en ℓ¹ + ancho `w` ⟹ `|p_uv − p_u'v| ≤ Lw` | estructura de `W` | **Sí**, y es exactamente lo que (OSC) sustituye |
| Independencia entre ventanas | conjuntos de aristas disjuntos | No es de N″; es el Teorema B de 13 |
| H / `prop:llt` | P0(a), P0(c) + **BH13 1.4** (homogéneo) | No de tipos; sí un insumo externo |
| K1 / `prop:onecopy` | `p_e` arbitrarias en `[δ,1−δ]` + **IM18 4.4, 4.9, Obs. 4.5** | No de tipos; sí insumo externo, prueba no leída |
| K2 `lem:xi`, K3 `lem:tilt` | `p_e` arbitrarias; `eq:inv`, `eq:floor` | No |
| Primera inclinación, `R_j` | P0(b) | No |
| `lem:common` | independencia; `R_j` | No |
| `Ση⁰ = O(1)` | P0(a) con `v̄` constante; P0(c) | No, pero es el uso más fino: pide que **todos** los `p_e` de `S` estén a `2λ`, no sólo deriva de medias |
| Lemas 4.7–4.9 de la v2 | independencia, rango de `p_e`, combinatoria | No (ni siquiera (OSC)) |
| Umbral `y₀(p₀,L)` | `L` sólo por `Lω ≤ ω₀` | No: en N″ `y₀ = y₀(p₀)` |

Coincide con la tabla del gate 18 §3, con dos agregados: la cancelación de `ω` en `A` y la observación sobre `Ση⁰`.
**No encontré ningún paso que use los tipos fuera de (OSC).** La frase de la v3 «No property of `x` was used»
(l. 772) es consistente con lo leído.

## Qué queda probado

- PROBADO (cuenta escrita acá, cotejada con las fuentes del repo): la implicación
  **[P1 ∧ `prop:onecopy` ∧ `eq:inv`/`eq:floor`] ⟹ N″**, con `A = (2e/c₀)e^{(C₂+1)/c₀}` independiente de `ω`,
  `K'` e `y₀` dependientes sólo de `p₀`. En particular P0, P2, P4 y los puntos 2 y 4 de P3 están rehechos.
- PROBADO: los Lemas 4.7–4.9 de la v2 no usan la ventana.
- PROBADO por lectura: en H, `lem:xi`, `lem:tilt`, `lem:common`, grados fijos y suma sobre grados, la ventana entra
  sólo por P0(a)–(c).

## Qué no

- PARCIAL: N″ a secas. Hereda (i) BH13 Teor. 1.4, citado y no cotejado por mí; (ii) `prop:onecopy` (K1), cuya
  prueba (v3 l. 440–560) **no leí**, y que se apoya en IM18 Teor. 4.4, Lema 4.9 y Obs. 4.5, fuentes que no están
  en el repo. El gate 18 tampoco leyó los pasos 3–4 de K1.
- ABIERTO: el valor de `c₀` (luego de `A` y `K'`); sin él N″ es vacía a todo tamaño de cómputo.
- No hay cotejo contra Lean: no existe formalización de N.
- No corrí controles numéricos: nada de esta cuenta se decide con cómputo chico (los de `n_controles.py` usan
  constantes inventadas).

## Primer paso que falla o falta

Ninguno falla. **Falta** el primero que no está escrito ni leído de punta a punta: la prueba de `prop:onecopy`
(pasos 2–4: dos picos, cola, caja) con las hipótesis de IM18 4.4 verificadas uniformemente en `κ ≤ y/32` y en
`p_e ∈ [δ,1−δ]`. Todo lo demás de N″ está escrito arriba o es BH13 1.4.

## Siguiente paso concreto

1. Un gate de `prop:onecopy` con IM18 a la vista (Teor. 4.4, Lema 4.9, Obs. 4.5): es lo único entre N″ y «PROBADO
   módulo dos citas leídas». No depende de (OSC), así que sirve igual a N y a la barrera.
2. En 13 §4.1 y en el gate 18, reemplazar `A = ω/(2c²)` por `A = (2e/c₀)e^{(C₂+1)/c₀}` y `y₀(p₀)`: la barrera B/B1/B2
   queda con constantes que no dependen de `ω`. (No edité esos archivos.)
3. La barrera sigue siendo «módulo N» en el sentido de (i)–(ii); lo que este informe quita es el «por lectura»: la
   reducción de N″ a esos dos insumos ya no depende de la tesis de que N «sólo usa oscilación».

ESTADO: PARCIAL — N″ queda escrita paso por paso y reducida a BH13 1.4 y a la LLT de una copia (K1, sobre IM18 4.4), ninguna de las dos cotejada acá; no hay Lean de N contra el cual cotejar.
