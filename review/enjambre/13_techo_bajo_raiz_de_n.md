# 13 · El otro lado de la brecha: ¿se puede bajar el techo de `√n`?

24/12/2026. Encargo 13 del enjambre en erdos4. Autor: una sesión de `claude-opus-5-6`, sola y sin subagentes.
**Sin gate.** El trabajo empezó en una sesión que se cortó por límite de uso y siguió en otra. Todo es en papel. El único
cómputo son los controles chicos de §7, que no prueban nada asintótico.

Lean de Howe: `~/howe82` existe; no lo usé, porque la prueba formal no toca la cota superior ni da tasa.

## 0. Resumen

| # | Enunciado | Etiqueta |
|---|---|---|
| U | En **todo** modelo de aristas independientes con `p_e ∈ [p₀,1−p₀]` vale `P(G[U] regular) ≤ k·(√(π/(8v₀δk)))^{⌊(1−δ)k⌋}` para todo `k`-conjunto `U`. Por eso `F(G) ≤ n^{2/3+ε}` a.a.s. | PROBADO (§1.2) |
| N″ | La prueba de N usa los tipos sólo a través de una cota de oscilación dentro del bloque: «una ventana con `≥ A y^{3/2}` vértices da un regular inducido de orden `y` con probabilidad `≥ 1/K'`» | PROBADO **por lectura de N** (§4.1). Depende de N, que tiene gate de un agente; el punto de lectura va al gate |
| B | **Barrera.** `m` bloques disjuntos de oscilación `≤ ω y^{−1/2}` y tamaño `≥ A y^{3/2}` dan `P(F < y) ≤ (1−1/K')^m`. Las constantes dependen sólo de `p₀` | PROBADO módulo N″ (§4.2) |
| B1 | Núcleo `L`-Lipschitz sobre una etiqueta escalar en un intervalo de largo `R`, con etiquetas **arbitrarias** (deterministas, adversariales, dependientes de `n`): `F ≥ c(p₀)·√(n/(LR))` con probabilidad `≥ 1 − e^{−c'n^{1/4}}`. Cubre `σ(a_u+a_v)` con cualquier elección de las `a_u`, el β-modelo acotado y Dyson–McKay | PROBADO módulo N″ |
| B2 | Etiquetas en dimensión `D`: `F ≥ c·n^{2/(D+3)}`. Para `D ≥ 2` queda por debajo de `√n` | PROBADO módulo N″ |
| P | `F(G₁∗G₂) ≥ F(G₁)F(G₂)` para los productos cartesiano, tensorial, fuerte y lexicográfico. Ningún producto ni sustitución baja el exponente de sus factores | PROBADO (§3.2). El lexicográfico ya estaba en el repo |
| H | Con núcleos de dimensión `D ≥ 2`, el orden heurístico es `√n` si existen «hipersuperficies de equilibrio», y podría bajar hasta `n^{2/(D+3)}` si no existen | Heurística, no cota (§3.1) |
| O | Modelos de ruido sobre un grafo fijo `H` (`p_uv = ½ ± ε` según `H`): la barrera B no los cubre | ABIERTO; es el escape mejor definido (§3.4) |

**Respuesta corta.** Dentro de los modelos de aristas independientes, el `√n` sale de un balance de tres costos por vértice:
la entropía `log(n/k)`, la LLT `½ log k` y la ventana `½ log k`. Los dos últimos son, respectivamente, universal
(Lema U) y forzado por la heterogeneidad de una etiqueta escalar. La barrera B muestra que **ninguna** elección de
etiquetas escalares, por adversarial que sea, baja de `√n` mientras el núcleo sea Lipschitz con constante fija. Para
bajar hay que romper alguna de estas tres cosas:

1. que la dependencia sea de baja dimensión. Con `D ≥ 2` la barrera probada cae a `n^{2/(D+3)}`, y la heurística
   todavía sugiere `√n`; la brecha está en §5;
2. que el núcleo sea Lipschitz. Con constante `n^a` la barrera queda en `n^{(1−a)/2}`;
3. que las aristas sean independientes, o que la parte estructurada no sea una función suave de etiquetas: grafos
   algebraicos o ruido sobre un grafo fijo.

Productos y sustituciones no sirven (P).

---

## 1. Por qué `√n`: los dos argumentos lado a lado

Notación: `v₀ = p₀(1−p₀)`; `A_U` es el evento «`G[U]` es regular»; `μ_u(U) = Σ_{v∈U∖u} p_uv`.

### 1.1 Las cuentas

| | Techo (primer momento, AKS / Dyson–McKay) | Piso (N, segundo momento) |
|---|---|---|
| Hipótesis | `G(n,W)`, `W` heterogéneo; DM usa `p_ij = σ(x_i+x_j)` con tipos iid (cita: `documentos/objetivo_2026-11-13/B/FILTRO_2.md` §5; teorema DM v3 Thm 1.1, **no releído acá**) | `W` simétrico, valores en `[p₀,1−p₀]`, `L`-Lipschitz; tipos iid uniformes; aristas independientes dados los tipos |
| Entropía | `C(n,k) ≈ (en/k)^k`: `log(n/k)` por vértice | Ventana de `M ≈ ωn y^{−1/2}` tipos: `log(M/y)` por vértice |
| LLT | `P(grados = t·1) ≲ (C/√k)^k`: `−½ log k` por vértice. **Universal: Lema U** | Prop. llt de la v3 (H): `P(A_{S,t}) ≥ (2πy)^{−(y−1)/2}`: `−½ log y` |
| Ventana | Si `G[U]` es regular, los grados medios `μ_u(U)` deben coincidir a `O(√k)`. Con núcleo monótono en una etiqueta, eso fuerza las etiquetas de `U` a una ventana de ancho `k^{−1/2}`. Cuenta para el primer momento con `(n k^{−1/2}/k)^k` en lugar de `(n/k)^k`: `−½ log k` por vértice | La ventana se **elige** de ancho `ωy^{−1/2}`, y entonces la deriva es `≤ yLw = Lω√y`, del orden de una desviación estándar |
| Balance | `log n − 2 log k + O(1) < 0` ⟺ `k ≫ √n` | `log(ωn/y²) + O(1) > 0` ⟺ `y ≲ c√n`; el segundo momento queda acotado por una constante (Prop. cor) y se repite en `Θ(n^{1/4})` ventanas |
| Estado | Teorema (DM: `(√(2e)+o(1))√n`). La forma de la cuenta en la columna es **heurística mía**, no la prueba de DM | Teorema N (gate de un agente) |

Lectura: las dos columnas son **la misma cuenta leída en sentidos opuestos**. El techo dice que todo regular inducido
paga tres costos, y el piso, que hay suficientes conjuntos que pagan sólo esos tres. Sin heterogeneidad no hay costo de
ventana y la cuenta da `n^{2/3}` (KSW en `G(n,½)`; Teorema A del repo con spread ≤ 2, que es techo y no piso).

**Regla para bajar de `√n`.** Una construcción con `F = o(√n)` necesita que la fracción de `k`-conjuntos «balanceados»
(los `μ_u(U)` a `O(√k)` unos de otros), en `k ≈ √n`, sea `≤ k^{−(½+η)k}` con `η > 0`. Si no, el primer momento no
muerde por debajo de `√n`. Es una condición necesaria **para el método**, no un teorema sobre `F`: el primer momento
da sólo cotas superiores de `F`.

### 1.2 Lema U (costo LLT universal) — PROBADO

**Enunciado.** Sean las aristas independientes, con `p_e ∈ [p₀,1−p₀]` arbitrarias. Para todo `k`, todo `U` con
`|U| = k`, todo `t` y todo `δ ∈ (0,1)`,

    P(G[U] es t-regular) ≤ (√(π/(8v₀δk)))^{⌊(1−δ)k⌋},

y `P(A_U) ≤ k·(√(π/(8v₀δk)))^{⌊(1−δ)k⌋}`.

**Prueba.**
1. *Anticoncentración.* Si `ξ₁,…,ξ_m` son Bernoulli independientes con parámetros en `[p₀,1−p₀]`, entonces
   `max_s P(Σξ = s) ≤ √(π/(8v₀m))`. Esto se sigue de
   `|E e^{iθξ}|² = 1 − 2p(1−p)(1−cos θ) ≤ e^{−2v₀(1−cos θ)}`, de `1−cos θ ≥ 2θ²/π²` en `[−π,π]` y de la inversión:
   `P(Σ=s) ≤ (1/2π)∫_ℝ e^{−2v₀mθ²/π²}dθ = √(π/(8v₀m))`. Es el Lema `lem:anti` de la v2, con la constante calculada.
2. *Exposición.* Se ordena `U = {u₁,…,u_k}` y se llama `E_i` al conjunto de los pares `u_iu_j` con `j > i`. Dados
   `E_1,…,E_{i−1}`, el grado de `u_i` en `G[U]` es una cantidad ya fijada más `|E_i ∩ G|`. Que valga `t` fija `|E_i∩G|`,
   que es una suma de `k−i` Bernoulli independientes del pasado. Para `i ≤ ⌊(1−δ)k⌋` vale `k−i ≥ δk`, así que cada
   factor es `≤ √(π/(8v₀δk))`.
3. *Torre y unión.* La propiedad de torre multiplica los factores. La unión sobre los `≤ k` valores de `t` da la
   segunda cota. ∎

**Corolario U′ (PROBADO).** En ese modelo, para todo `ε ∈ (0,1/3]`, `P(F(G) ≥ n^{2/3+ε}) → 0`.

*Prueba.* Para `K ≤ k ≤ n` con `K = ⌈n^{2/3+ε}⌉`, tomo `δ = ε`:

    E#{U : |U| = k, A_U} ≤ (en/k)^k · k · (π/(8v₀εk))^{((1−ε)k−1)/2}.

El logaritmo es `≤ k[log n − (3/2 − ε/2) log k] + O_ε(k) + O(log n)`. Con `log k ≥ (2/3+ε) log n`, el corchete es
`≤ log n·(−3ε/2 + ε/3 + ε²/2) ≤ −ε log n`. La suma sobre `k ≤ n` tiende a 0. ∎

Es la cuenta estándar de KSW llevada a probabilidades arbitrarias. **No reclamo novedad.** Su papel acá es fijar que
el costo `½ log k` por vértice vale en todo modelo con ruido acotado: todo lo que baje el exponente de `2/3` sale de la
estructura del modelo (§1.1, «Regla»).

---

## 2. Hipótesis de N y qué modelo viola cada una

Leídas en la v3 (`review/2026-12-23/v3_propuesta.tex`, apéndice completo) y en la v2
(`paper/publicados/regular_induced_typebased.tex`, Def. `def:model`, ec. `eq:drift`, Lemas `lem:anti`,
`lem:bigoverlap` y `lem:hyp`).

| Hip. | Enunciado en N | ¿La necesita la prueba? | Modelos que la violan |
|---|---|---|---|
| N1 | Aristas independientes dados los tipos | **Sí**: el segundo momento, la identidad de aristas comunes y la independencia entre ventanas | Grados prescritos (uniforme en `𝒢(𝐝)`), regulares aleatorios, lifts, grafos deterministas (algebraicos, Cayley y sus perturbaciones) |
| N2 | `p_e ∈ [p₀,1−p₀]` | Sí: LLT, anticoncentración, inclinaciones | Ralos o densos con `p → 0,1`; núcleos que tocan `0` o `1` (en el límite, el propio #82). Va **en contra** de bajar `F`: ver §3.5 |
| N3 | Tipos en `[0,1]`, una dimensión | Sólo vía la oscilación por bloque (§4.1). Con dimensión `D`, B2 da `n^{2/(D+3)}` | Núcleos de dimensión `D ≥ 2` que no factorizan por una etiqueta escalar (§3.1) |
| N4 | Tipos iid uniformes | **No** (B1): sirve cualquier configuración de tipos | — |
| N5 | `W` fijo, Lipschitz con `L` fijo | Sólo a través de `LR` (B1: `F ≳ √(n/(LR))`) | Núcleos ásperos, con `L = n^a`, que no se vuelven Lipschitz en otra etiqueta escalar |

---

## 3. Candidatos

### 3.1 Núcleos de dimensión `D ≥ 2` — heurística, más B2 como cota probada

*Cota probada (B2).* `F ≥ c n^{2/(D+3)}` para cualquier configuración de tipos en `[0,R]^D`, con núcleo Lipschitz en
`‖·‖_∞`. La prueba usa cubos de lado `ω/(L√y)`, y su número `(LR√y/ω)^D` es lo que baja el exponente.

*Heurística (no es cota).* La condición de balance es **escalar**: `f_U(x_u) := Σ_{v∈U} W(x_u,x_v) ≈ t` para todo
`u`, con error `O(√k)`. Con `ρ` la medida empírica de `U`, los tipos de `U` deben estar cerca del conjunto de nivel
`{x : Wρ(x) = τ}`. Es codimensión 1, de espesor `k^{−1/2}` y medida `≈ k^{−1/2}`, no `k^{−D/2}`. Si existe una medida
`ρ` soportada en una hipersuperficie `Σ` con `Wρ` constante sobre `Σ` (una **hipersuperficie de equilibrio**), la cuenta
de §1.1 vuelve a dar `√n`.
- *Ejemplo con equilibrio.* `W(x,y) = c − ε(|x₁+y₁|² + |x₂+y₂|²)` sobre un disco centrado: `Wρ(x) = c' − ε|x + m|²`, con
  `m` la media de `ρ`. La medida uniforme sobre un círculo centrado en 0 tiene `m = 0` y potencial constante sobre su
  soporte. Hay equilibrios de codimensión 1, y la heurística da `√n`.
- *Núcleo bilineal centrado.* `W = ½ + ε⟨x,y⟩` con tipos centrados: casi todo `U` cumple `|Σ x_v| = O(√k)`, el balance
  es automático y la heurística da `n^{2/3}`, como KSW.
- *Lo que haría falta para bajar de `√n`.* Un núcleo cuyos equilibrios aproximados (a escala `k^{−1/2}`) estén todos
  concentrados cerca de puntos. Así el balance costaría `k^{−D/2}` y la heurística daría `n^{2/(D+3)}`, que coincide con
  B2. **No encontré ese núcleo ni probé que no exista.** Es el candidato más definido dentro de los modelos de tipos.
  Pregunta (EQ): ¿todo `W` Lipschitz de dimensión `D` admite, a cada escala, equilibrios aproximados de dimensión
  `D−1` y masa `≳ k^{−1/2}`?

### 3.2 Productos y sustituciones — PROBADO que no bajan el exponente

**Lema P.** Si `U_i ⊆ V(G_i)` induce un subgrafo `d_i`-regular (`i = 1, 2`), entonces `U₁×U₂` induce un subgrafo
regular en los cuatro productos:
- cartesiano: grado `d₁+d₂`;
- tensorial: grado `d₁d₂`;
- fuerte: grado `(d₁+1)(d₂+1)−1`;
- lexicográfico `G₁[G₂]`: grado `d₂ + d₁|U₂|`.

Por lo tanto `F(G₁∗G₂) ≥ F(G₁)F(G₂)`.

*Prueba.* El vecindario de `(a,b)` dentro de `U₁×U₂` se escribe en términos de `N_{U₁}(a)` y `N_{U₂}(b)`, y su tamaño
depende sólo de `d₁, d₂, |U₂|`. ∎

El caso lexicográfico, y en general la sustitución `Q[G]`, ya estaba: `F(Q)F(G) ≤ F(Q[G]) ≤ |Q|F(G)`
(`documentos/factory_2026-11-11/CIERRE.md`, gate A2 con 21.780 pares). **No es mío.**

*Consecuencia.* Si `F(G_i) ≥ c_i|G_i|^γ`, entonces `F(G₁∗G₂) ≥ c₁c₂(|G₁||G₂|)^γ`. Iterar `t` veces un grafo con
`F = q` y `s` vértices da `F ≥ n^{log q/log s}`. Un producto no crea un exponente menor que el de sus factores. Para
bajar de `√n` así, algún factor ya tiene que estar por debajo.

### 3.3 Grafos algebraicos — sin candidato

- Vértice-transitivos (Cayley, etc.): son regulares, `F = n`.
- Arco-transitivos: `G[N(v)]` es vértice-transitivo, luego regular, y `F ≥ d`.
- Perturbaciones mínimas («regular menos un vértice»): las cotas del repo son `(m−1)/2` para SRG, `≈ √m` para
  arco-transitivos y `√m` para Cayley abeliano de orden compuesto (`F_Q0_y_techo.md`). Ninguna baja de `√m`. Los
  circulantes de orden primo siguen abiertos, y el censo `p ≤ 31` no dice nada sobre el orden.
- Cuasialeatorios (Paley con ruido, polaridad): las sumas de caracteres dan desvíos de grado de orden `√k`, como en
  `G(n,½)`. Heurística: `n^{2/3}`, peor que DM. **Sin cuenta probada.**

### 3.4 Ruido sobre un grafo fijo — el escape real de B (ABIERTO)

El modelo es `p_uv = ½ + ε(2·1_{uv∈H} − 1)` con `H` fijo. La oscilación es `2ε` en todo bloque que no sea homogéneo en
`H`, así que B sólo usa cliques o independientes de `H`, de tamaño `≥ A y^{3/2}`. Da `F ≳ (log n)^{2/3}`: vacío.
- Heurística: `F` se gobierna por `N_k(H)`, el número de `k`-conjuntos con `spread(H[U]) ≤ C√k`, porque el ruido pasa
  de spread `√k` a regular exacto a costo `k^{−k/2}e^{O(k)}` (Lema U y la Prop. llt).
- Si `H` es un grafo de tipos, se recupera DM: `N_k ≈ C(n,k)k^{−k/2}`. Si `H = G(n,½)`, `G` es `G(n,½)`.
- Para `F = o(√n)` haría falta un `H` con `N_k(H)/C(n,k) ≤ k^{−(½+η)k}` en `k ≈ √n`. Es decir: los inducidos de `H`
  con spread `√k` tendrían que ser más raros que en la construcción de Dyson–McKay. **No sé si existe.** Es el «#82 con
  spread `√k`», a la escala de `√n`.

### 3.5 Grados muy dispersos, ralos y extremos — heurística en contra

- Con `p → 0` aparecen independientes grandes (en `G(n,p)`, `α ≈ 2 log(np)/p`), que son 0-regulares: sube `F`.
- Los núcleos con valores `0` o `1` meten partes deterministas, y en el límite son el #82 mismo.
- El β-modelo (`p = σ(β_u+β_v)`) con `|β| ≤ R` es aditivo: lo cubre B1, `F ≳ √(n/R')`.
- El uniforme con grados prescritos es, heurísticamente, ese β-modelo condicionado. Con spread ≤ 2, el Teorema A da
  sólo un techo, `m^{2/3}`. **No probé la transferencia.**

---

## 4. La barrera

### 4.1 N″: lo que usa la prueba de N — PROBADO por lectura de N

Leí el apéndice completo de la v3 y la sección 4 de la v2: los Lemas `lem:anti`, `lem:bigoverlap` y `lem:hyp`, y la
ecuación `eq:drift`. Los tipos `x` entran sólo a través de tres desigualdades sobre el bloque `B`:
1. `|p_uv − p_u'v| ≤ Lw` para `u, u', v ∈ B`. De ahí sale `eq:drift`, `|μ_u(S)−μ_v(S)| ≤ yLw`.
2. `|p_e − p_e'| ≤ 2Lw` para pares dentro de `B`: es la cota de `eq:qdev` y la de «all the p_e lie within 2Lw».
3. `p_e ∈ [p₀,1−p₀]`.

Las dos primeras salen de (OSC): `|p_uv − p_u'v| ≤ Lw` para todos `u, u', v ∈ B`. La v3 dice además, en la Prop. cor
y al final del apéndice, que «no property of `x` was used».

En la prueba de N2, el tamaño `M` de la ventana entra sólo en dos lugares:
- `μ̃ = y²/(M−2y) ≤ 4c²√y/ω` (ec. `eq:mu`), que vale si `M ≥ ωy^{3/2}/(2c²)` y `y` es grande;
- `M ≥ 3y`.

La cota de primer momento (Prop. 4.5) no interviene en la desigualdad de Cauchy–Schwarz.

**N″.** Sean `L = 1`, `ω = ω(p₀,1)` con `ω² ≤ v₀/8`, y `c, c₀, C₀, K₀, K'` las constantes de N (ec. `eq:c`), con
`A := ω/(2c²)`. Todas dependen sólo de `p₀`. Existe `y₀(p₀)` tal que se cumple lo siguiente:
- **para** todo `y ≥ y₀`,
- todo modelo de aristas independientes con `p_e ∈ [p₀,1−p₀]`,
- y todo conjunto de vértices `B` con `|B| ≥ A y^{3/2}` que cumpla (OSC) con `Lw = ω y^{−1/2}`,

**vale** `P(G[B] tiene un inducido regular de orden y) ≥ 1/K'`.

*Etiqueta.* PROBADO por lectura, y depende de N (gate de un agente). El gate tiene que confirmar que ningún paso de N,
H, I o K use los tipos fuera de (OSC). Los informes H, I y K los leí en su versión de la v3, no los originales.

### 4.2 Teorema B — PROBADO módulo N″

**Enunciado.** Sean las aristas independientes, `p_e ∈ [p₀,1−p₀]`, `y ≥ y₀(p₀)`, y `B₁,…,B_m` conjuntos de vértices
disjuntos que cumplen las hipótesis de N″. Entonces `P(F(G) < y) ≤ (1 − 1/K')^m ≤ e^{−m/K'}`.

*Prueba.* Los subgrafos `G[B_i]` dependen de conjuntos de aristas disjuntos, así que son independientes. Se aplica N″ a
cada uno. ∎

**Corolario B2 (dimensión `D`; con `D = 1` es B1).** Sean:
- `W : [0,R]^D × [0,R]^D → [p₀,1−p₀]` simétrico, con `|W(x,z) − W(x',z)| ≤ L‖x−x'‖_∞`;
- `x_1,…,x_n ∈ [0,R]^D` **arbitrarios**: deterministas, o aleatorios con cualquier ley, siempre que las aristas sean
  independientes dados los tipos;
- `G` con aristas independientes, `P(uv) = W(x_u,x_v)`.

Pongo `c_B := ½·((ω/(2LR))^D/(4A))^{2/(D+3)}` e `y := ⌈c_B n^{2/(D+3)}⌉`. Entonces, para `n` grande (en términos de
`p₀`, `D`, `LR`),

    P(F(G) < y) ≤ exp(−n^{D/(D+3)} / (4K'A(2c_B)^{3/2})).

*Prueba.*
1. Se parte `[0,R]^D` en cubos de lado `s = ω/(L√y)`. Hay a lo sumo `(R/s + 1)^D ≤ (2LR/ω)^D y^{D/2}` cubos (para
   `√y ≥ ω/(LR)`). Dentro de un cubo vale (OSC) con `Lw = ω y^{−1/2}`, porque `L·s = ωy^{−1/2}`.
2. Cada cubo con `n_Q` vértices se corta en `⌊n_Q/⌈Ay^{3/2}⌉⌋` bloques disjuntos. El total es
   `≥ n/⌈Ay^{3/2}⌉ − #cubos ≥ n/(2Ay^{3/2}) − (2LR/ω)^D y^{D/2}`.
3. Para `n` grande, `y ≤ 2c_B n^{2/(D+3)}`. El primer término es `≥ n^{D/(D+3)}/(2A(2c_B)^{3/2})` y el segundo es
   `≤ (2LR/ω)^D (2c_B)^{D/2} n^{D/(D+3)}`.
4. La elección de `c_B` da `(2c_B)^{(D+3)/2} = (ω/(2LR))^D/(4A)`, de modo que el segundo término es a lo sumo la mitad
   del primero. Quedan `m ≥ n^{D/(D+3)}/(4A(2c_B)^{3/2})` bloques.
5. Se aplica el Teorema B. ∎

**Lecturas de B1 (`D = 1`).**
- `c_B ∝ (LR)^{−1/2}`, de modo que `F ≥ c(p₀)√(n/(LR))`. Como `A`, `K'` e `y₀` dependen sólo de `p₀`, la dependencia
  en `LR` es explícita.
- *Etiqueta escalar.* Si `p_uv = W̃(a_u,a_v)` con `W̃` Lipschitz en `[0,R]²`, se toma `x = a`. Esto cubre el modelo de
  Dyson–McKay con **cualquier** elección de las aptitudes `a_u` (iid o no, dependientes de `n`, adversariales) y el
  β-modelo acotado. Elegir mejor las etiquetas no baja el techo de DM.
- *Núcleos ásperos.* Con `L = n^a` (y `R` fijo) la barrera queda en `n^{(1−a)/2}`. Un diente de sierra que factoriza
  como `σ(h(x)+h(y))` se reparametriza por `h`, con `L` acotado, y vuelve a `√n`.

**Atribución.** Las ventanas disjuntas son del borrador de Charroin (N §8). Lo único que agrego es el palomar sobre
tipos arbitrarios y la lectura (OSC). La conclusión de la v2 (l. 854) ya menciona tomar bloques con deriva controlada
«por palomar» en el problema determinista. No reclamo novedad sin comparar.

---

## 5. Qué queda probado, qué no, y dónde falla

**Qué queda probado.**
- El Lema U y su corolario U′, con prueba completa.
- El Lema P (el caso lexicográfico es del repo).
- Módulo N″, que es lectura de N y tiene a su vez gate de un agente: el Teorema B y los corolarios B1 y B2. En
  particular, **todo modelo de aristas independientes que dependa de forma Lipschitz de una etiqueta escalar, con
  cualquier configuración de etiquetas, tiene `F ≥ c√(n/(LR))` a.a.s.**

**Qué no.**
- Que alguna construcción tenga `F = o(√n)`.
- La barrera `√n` en dimensión `D ≥ 2`, donde sólo vale `n^{2/(D+3)}`.
- Cualquier cosa sobre modelos con aristas dependientes, grafos deterministas o ruido sobre un `H` fijo.
- La heurística de §3.1 (equilibrios) no es cota en ninguna dirección.

**Primer paso que falla para llevar B2 a `√n`.** El bloque natural en dimensión `D` es una capa de espesor `k^{−1/2}`
alrededor de una hipersuperficie de equilibrio. Ahí las `p_e` varían `Θ(1)`, aunque los grados medios estén
balanceados a `O(√y)`, y la prueba de N se rompe en dos lugares:
1. *Prop. llt.* La cota de Jensen paga `Σ_e KL(q‖p_e) = Θ(y²)`, porque `q` es constante. Hay que reemplazarla por una
   inclinación hacia el β-modelo más la Prop. A.1 (`prop:onecopy`), que ya admite `p_e` arbitrarias. Es plausible, no
   lo escribí.
2. *Prop. cor, grados intermedios.* El paso `|Σ_u η⁰_u| ≤ C(1+L²yw²) ≤ C` usa que todas las `p_e` están a `2Lw` unas de
   otras (`v̂_e ≈ v̄`). Con `p_e` variables, `Σ_u η⁰_u ≈ Σ_u g_u/D_u` puede ser `Θ(√y)`. Entonces el factor
   `e^{−Δ̃² + Δ̃Σ_uη⁰_u}` deja de ser sumable alrededor de `t⁰` sin recentrar. **Este es el primer paso que falla.**

**Siguiente paso concreto.**
1. Gate de N″: verificar línea por línea que N, H, I y K usan los tipos sólo a través de (OSC). Si pasa, B y B1 suben a
   la misma etiqueta que N.
2. Reescribir la suma sobre grados de la Prop. cor recentrando en `t* = argmax_t P(A_{S,t})` en lugar de `μ̄_S`, en un
   bloque β-balanceado con `p_e` variables. Con eso, más el ejemplo del círculo de §3.1, el piso `√n` saldría para ese
   núcleo de dimensión 2.
3. Decidir (EQ) para un núcleo explícito de dimensión 2 que no tenga la simetría del ejemplo. Un núcleo sin equilibrios
   de codimensión 1 sería el primer candidato serio a `o(√n)` dentro de los modelos de tipos.

---

## 6. Fuentes: leído y supuesto

- **Leído en el repo:**
  - N (`review/2026-12-23/N_solapamiento_lineal.md`), la v3 completa, la sección 4 de la v2;
  - `F_Q0_y_techo.md`, el INFORME A, `T5_segundo_momento`, `teorema_pendiente` §3;
  - el lema de sustitución (factory 11/11);
  - FILTRO_2 §5, que cita DM v3.
- **Supuesto, sin releer la fuente:** el teorema de Dyson–McKay (techo `(√(2e)+o(1))√n`) y KSW (`Θ(n^{2/3})` en
  `G(n,½)`).
- **Gate de un agente, no mío:** N, H, I y K. Lo que acá depende de N hereda ese estado.

## 7. Controles (segundos, local, biblioteca estándar)

`python3 -I ctl.py` → `casos 240 fallas 0 control negativo (debe ser >0): 10`, más la tabla de bloques con
`bloques ≥ cota` en `True` para `D = 1, 2, 3` y `n = 10⁸, 10¹², 10¹⁶`.
- Fuerza bruta de `F` en los cuatro productos de grafos al azar con factores de orden 2–4: el Lema P, sin fallas. El
  control negativo (`+1`) falla, como debe.
- La aritmética del palomar de B2 con constantes **inventadas** (`A = 50`, `ω = 0,1`): controla el álgebra, no las
  constantes reales.

```python
import itertools, random
def F(n, adj):
    best=0
    for mask in range(1,1<<n):
        k=bin(mask).count('1')
        if k<=best: continue
        d=None; ok=True
        for v in range(n):
            if mask>>v&1:
                c=bin(adj[v]&mask).count('1')
                if d is None: d=c
                elif c!=d: ok=False;break
        if ok: best=k
    return best
def rnd(n,r):
    A=[0]*n
    for i in range(n):
        for j in range(i+1,n):
            if r.random()<.5: A[i]|=1<<j; A[j]|=1<<i
    return A
def prod(A,n,B,m,kind):
    N=n*m; C=[0]*N
    for (a,b),(c,d) in itertools.product(itertools.product(range(n),range(m)),repeat=2):
        if (a,b)==(c,d): continue
        ea=bool(A[a]>>c&1); eb=bool(B[b]>>d&1)
        if kind=='cart': e=(a==c and eb) or (b==d and ea)
        elif kind=='tens': e=ea and eb
        elif kind=='strong': e=(a==c or ea) and (b==d or eb)
        else: e=ea or (a==c and eb)   # lexicografico A[B]
        if e: C[a*m+b]|=1<<(c*m+d)
    return C
r=random.Random(13); fallas=0; casos=0
for _ in range(60):
    n=r.choice([2,3,4]); m=r.choice([2,3,4]); A=rnd(n,r); B=rnd(m,r)
    fa,fb=F(n,A),F(m,B)
    for kind in ['cart','tens','strong','lex']:
        casos+=1
        if F(n*m,prod(A,n,B,m,kind))<fa*fb: fallas+=1; print('FALLA',kind,A,B)
neg=0
for _ in range(30):
    A=rnd(3,r);B=rnd(3,r)
    if F(9,prod(A,3,B,3,'tens'))<F(3,A)*F(3,B)+1: neg+=1
print('casos',casos,'fallas',fallas,'control negativo (debe ser >0):',neg)
import math
for D in (1,2,3):
  A_,om=50.0,0.1
  for n in (1e8,1e12,1e16):
    cp=min(1.0,(om**D/(2*A_))**(1/(D/2+1.5)))*0.5
    y=cp*n**(2/(D+3)); w=om/math.sqrt(y)
    chunks=n/(A_*y**1.5)-w**-D
    print(D,'%.0e'%n,'y=%.3g'%y,'bloques>=%.3g'%chunks,'cota=%.3g'%(n**(D/(D+3))/(2*A_*cp**1.5)), chunks>=n**(D/(D+3))/(2*A_*cp**1.5)-1)
```

ESTADO: PARCIAL — Barrera probada módulo N (que tiene gate de un agente): ninguna configuración de etiquetas escalares
con núcleo Lipschitz baja de `√n`. En dimensión `D ≥ 2` sólo se prueba `n^{2/(D+3)}`, y no se encontró ninguna
construcción con `F = o(√n)`.
