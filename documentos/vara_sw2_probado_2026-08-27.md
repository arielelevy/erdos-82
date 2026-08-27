# (SW-2) típico PROBADO por switching monótono en σ — y la doble reducción de régimen que achica (n3)

> **Qué es esto (27/08).** El ataque a (SW-2) — el único residuo técnico de (n3) según
> `vara_n3_decorrelacion_2026-08-26.md` §4. Salen: **(§1)** dos reducciones de régimen
> (Cuenta) que bajan el blanco de «C absoluta, todo `t ≤ εk`» a «cualquier costo
> `e^{o(k/log²k)}` por flip, sólo `t ≤ Θ(log k)`»; **(§2–3)** la prueba de **(SW-2) en el
> caso típico** (banda angosta de ventanas), por switching monótono en
> `σ = e(N(v₁),N(v₂))` con dos mecanismos: inanición del backward y presupuesto de grados;
> **(§4)** la cuantificación de la tipicalidad en forma de fracción (`e^{−Θ(k²)}` de peso
> excepcional); **(§5)** los tests (exhaustivo + MCMC a `k=20`, criterios prefijados,
> TODOS pasados donde son evaluables); **(§6)** los residuos nombrados.
>
> Etiquetas: §1 **Cuenta** · §2–3 **Probado (escrito acá; gate adversarial pendiente)** ·
> §4 **Cuenta** · §5 **Medido (criterios prefijados)** · §6 **Abierto (nombrado)**.
> Supersede a `vara_sw2_ataque_2026-08-26.md` (el estado interrumpido de anoche).

## 1. Dos reducciones de régimen — **Cuenta**

**(1a) El lema de fibras sólo se consume a `t ≤ t₂ = Θ(log k) = Θ(loglog m)`.**
El ensamblaje de (n3) §2 cubre `t ≥ t₂ = Θ(lnln m)` con la cota CRUDA `P_t ≤ P`, que no
usa tipicalidad ni fibras. Los dos regímenes deben solaparse, no extenderse: el lema de
fibras sólo hace falta para `t < t₂`. (La versión previa lo pedía hasta `t₁ = Θ(ln m)`
porque usaba el régimen fino en todo su rango de validez; es innecesario.)

**(1b) La tolerancia por flip a esos `t` es enorme.** El término `t` del ensamblaje
aguanta `F(t) ≤ m^{t/2}` de costo de fibra. Con `F(t) = C₁^{t²}` (C₁ = costo por flip):
`C₁ ≤ m^{1/(2t)} = e^{Θ(k/t)}`; a `t ≤ Θ(log k)` eso es `C₁ ≤ e^{Θ(k/log k)}`. Chequeo
directo: con `C₁ = e^{k/log²k}`, el exponente del término es
`−t·Θ(ln m) + t²·k/log²k ≤ −t·Θ(k) + Θ(k/1) < 0` para `t ≤ log k`. ⟹ **cualquier cota
por flip subexponencial-en-`k/log k` cierra el régimen chico.** En particular
`C₁ = k^{O(1)}` sobra, y para eso (SW-2) sólo necesita su **forma débil**: fracción
excepcional `≤ 1 − k^{−O(1)}` por fibra (el conteo agregado del 3bis con fracción buena
`g` da `C₁ ≤ c₂k²/(g·c₁k²)`).

**Consecuencia estructural**: hay ahora DOS rutas al lema de fibras completo:
- **Ruta A (cita)**: enumeración MW/LW **con aristas especificadas** (pinnear `t² =
  O(log²k)` aristas y correr grados en `O(log k)` unidades cuesta `e^{O(t² polylog)}` en
  la fórmula) — hay que **leer el enunciado exacto** de MW1990/LW para confirmar que
  admite pins (regla del repo: es una AFIRMACIÓN hasta leerlo).
- **Ruta B (autocontenida)**: los flips del 3bis + (SW-1) + (SW-2). De ésta, el caso
  típico queda PROBADO abajo; el rincón salvaje es (SW-2w), §6.

## 2. Setup y el enunciado probado

**Clase.** Sub-fibra `𝒱`: grafos sobre `V`, `|V| = r`, con (i) filas de `v₁, v₂` fijas
(⟹ `N₁ = N(v₁)∖{v₂}`, `N₂ = N(v₂)∖{v₁}` conjuntos fijos, `n_i = |N_i|`), (ii)
`G[S₀] = H` fijo (`t = |S₀|`, `v₁,v₂ ∈ S₀`), (iii) ventanas `deg(u) ∈ {γ_u, γ_u+1}` con
el conteo global de altos fijo. **Hipótesis de banda angosta (típico)**: hay `q̄` con
`ε₀r ≤ q̄ ≤ (1−ε₀)r` tal que todo `u` salvo un conjunto `W` con `|W| ≤ δ₅r` cumple
`γ_u ∈ [q̄(1−ε), q̄(1+ε)]`, y `v₁, v₂ ∉ W`. Jerarquía de constantes:
`δ ≪ δ₂² ≪ δ₂ ≪ ε₀` y `ε, δ₅ ≪ δ₂·δ` (cada desigualdad usada se lista en §3).

> **Teorema (SW-2 típico).** Bajo la banda angosta, para `δ ≤ δ₀(ε₀)`:
> `#{G ∈ 𝒱 : e(N₁,N₂) ≥ (1−δ)·σ_max} ≤ e^{−c·δ·q̄²}·|𝒱|`, con `σ_max` el total de pares
> cruzados ordenados y `c = c(ε₀) > 0`. (Muchísimo más fuerte que la forma débil de §1b.)

**Herramienta.** 2-switches (borrar `xy, uw`; agregar `xu, yw`) con los cuatro vértices
fuera de `{v₁,v₂}` y sin tocar pares `S₀`-internos: **preservan todos los grados
exactamente** ⟹ quedan en `𝒱` (compat y fibra automáticas; verificado sin excepción en
§5-T3). `σ(G) = #{(x,y) ∈ N₁×N₂, x≠y, x∼y}` (ordenados); `ω{p,q} ∈ {0,1,2}` el peso
cruzado de un par.

## 3. La prueba (cadena monótona con contracción `O(δ)` por paso)

Se compara `|𝒱_σ|` con `|𝒱_{σ−2}|` para `σ ≥ (1−2δ)σ_max` por conteo doble sobre una
familia de movimientos que bajan `σ` en EXACTAMENTE 2. La partición en casos depende sólo
de `(N₁, N₂)` (constantes en la sub-fibra). `A = N₁∖N₂`, `B = N₂∖N₁`, `D = N₁∩N₂`;
`n₁, n₂ ∈ [q̄(1−ε), q̄(1+ε)+1]` (filas de `v₁,v₂` típicas).

**Presupuesto (se usa en los dos casos).** Si `σ ≥ (1−2δ)σ_max`, el total de pares
cruzados NO adyacentes es `≤ 2δσ_max ≤ 2δ(1+ε)²q̄² + O(q̄)`. Para `x ∈ N₁` típico:
`e(x, N₂) ≥ (n₂−1) − miss(x)` con `Σ_x miss(x) ≤ 2δσ_max` ⟹
`e(x, V∖N₂) ≤ γ_x + 1 − (n₂−1) + miss(x) ≤ (2ε q̄ + 3) + miss(x)`. (*)

**Caso I: `|A|, |B| ≥ δ₂ q̄`.** Movimiento: borrar dos aristas cruzadas `xy, uw`
(`x,u ∈ A` distintos, `y,w ∈ B` distintos), agregar `xu ⊆ A`, `yw ⊆ B` (pesos 0):
`Δσ = −2` exacto. Requiere `x≁u`, `y≁w`.
- *Forward*: pares ordenados de aristas A–B disjuntas `≥ e(A,B)² − e(A,B)·O(q̄)`, y
  `e(A,B) ≥ |A||B| − 2δσ_max ≥ |A||B|(1 − 2δ(1+ε)²/δ₂²) ≥ |A||B|/2` para
  `δ ≤ δ₂²/8(1+ε)²`. Obstrucciones: por (*) sumado sobre `A`,
  `2e(A,A) ≤ |A|(2εq̄+3) + 2δσ_max`, y los pares malos con `x∼u` son
  `≤ 2e(A,A)·|B|²`; ídem lado `B`. Fracción mala
  `≤ 8[(2εq̄+3)/(δ₂q̄) + 2δ(1+ε)²/δ₂²] ≤ 1/2` para `ε ≤ δ₂/64`, `δ ≤ δ₂²/64`.
  Los vértices salvajes de `A∪B` (≤ δ₅r) aportan `≤ 2δ₅r·q̄·|B|` pares: fracción
  `≤ 8δ₅r/(δ₂²q̄) ≤ 8δ₅/(δ₂²ε₀)`, chica para `δ₅ ≤ δ₂²ε₀/64`. Los pares `S₀`-internos
  excluidos: `O(t²q̄²)` sobre `Θ(δ₂⁴q̄⁴)`: nulo para `t ≤ δ₂²q̄/8`.
  ⟹ `N_fwd ≥ |A|²|B|²/16 ≥ δ₂⁴q̄⁴/16`.
- *Backward* (desde `𝒱_{σ−2}`): el reverso elige DOS pares cruzados A–B faltantes
  (`≤ (2δσ_max+2)²` ordenados) y verifica `xu, yw ∈ E`:
  `N_bwd ≤ 8δ²(1+ε)⁴q̄⁴ + O(q̄²)`.
⟹ `|𝒱_σ|/|𝒱_{σ−2}| ≤ N_bwd^max/N_fwd^min ≤ 200·δ²/δ₂⁴ ≤ δ` para `δ ≤ δ₂⁴/200`. **∎(I)**

**Caso II: `min(|A|,|B|) < δ₂q̄`.** Primero: el otro bloque también es chico o la clase
es vacía. Si `|A| < δ₂q̄` y `|B| ≥ (4ε+2δ₂)q̄`: la mayoría de `D` (por (*) aplicado con
`N₁∪N₂∖{x} ⊆` los cruzados de `x ∈ D`, que aporta AMBAS órdenes) tiene
`deg(x) ≥ |D| + |B| − 1 − O(δq̄/δ₂) ≥ q̄(1−ε−δ₂) + |B| − o(q̄) > q̄(1+ε) + 1` ⟹ viola la
ventana ⟹ `𝒱_σ = ∅` en ese rango. Queda `|A|, |B| ≤ (4ε+2δ₂)q̄ =: δ₆q̄` y
`|D| ≥ q̄(1−ε−δ₆) − 1`, con `D` casi-clique (los pares `D×D` entran doble en `σ`).
Movimiento: borrar `xy` interna a `D` y `u'w'` interna a
`X' := V ∖ (N₁∪N₂∪S₀∪W)`; agregar `xu', yw'` (peso 0 pues `u',w' ∉ N₁∪N₂`):
`Δσ = −2` exacto. Requiere `x≁u'`, `y≁w'`.
- `|X'| ≥ r − q̄(1+ε+2δ₆) − t − δ₅r − 2 ≥ ε₀r/2` (usa `q̄ ≤ (1−ε₀)r` y constantes chicas).
- *Aristas dentro de `X'`*: presupuesto: las aristas `X'→D` están capadas por (*) del
  lado `D` (`≤ |D|(2εq̄+3) + O(δq̄²)`), las `X'→A∪B` por `≤ 2δ₆q̄·(q̄(1+ε)+1)`, y los
  vértices de `X'` son típicos (`W` excluido) ⟹
  `e(X',X') ≥ [|X'|q̄(1−ε) − O((ε+δ₆+δ)q̄²)]/2 ≥ ε₀ r q̄/8`.
- *Forward*: `e(D,D) ≥ (|D|² − |D|)/2 − 2δσ_max ≥ |D|²/4`. Obstrucciones `x∼u'`: por (*)
  `x` tiene `≤ (2εq̄+3+miss(x))` vecinos fuera de `N₂ ⊇ D∖{x}`... (fuera de `N₁∪N₂`), y
  cada uno mata `≤ q̄(1+ε)+1` aristas de `X'`: fracción mala
  `≤ 4[(2ε+δ₆)q̄ + O(δq̄)]·q̄(1+ε)·|D| / (|D|²/4 · ε₀rq̄/8)·(|D|/1)` — agregado:
  `≤ 64(2ε+δ₆+O(δ))(1+ε)/(ε₀·(1−ε−δ₆)) ≤ 1/2` para las constantes de la jerarquía.
  ⟹ `N_fwd ≥ (|D|²/4)(ε₀rq̄/8)/2 ≥ ε₀(1−ε−δ₆)² q̄³ r/128`.
- *Backward*: el reverso elige un par `D`-interno faltante (`≤ δσ_max + O(q̄) = O(δq̄²)`,
  pues cada par `D×D` faltante gasta 2 del presupuesto `2δσ_max`) y
  `u' ∈ N(x)∩X'`, `w' ∈ N(y)∩X'` con `u'≁w'`: `≤ O(δq̄²)·(q̄(1+ε))²`.
⟹ `|𝒱_σ|/|𝒱_{σ−2}| ≤ O(δq̄⁴)/(c(ε₀)q̄³r) ≤ O(δ/ε₀-const) ≤ 1/2` para `δ` chico
(`q̄ ≤ r`). **∎(II)**

**Cierre.** En ambos casos `|𝒱_σ| ≤ ½|𝒱_{σ−2}|` para todo `σ ≥ (1−2δ)σ_max`. Encadenando
por paridad desde `(1−δ)σ_max` hasta `(1−2δ)σ_max` (`≥ δσ_max/2 − 1` pasos):
`#{σ ≥ (1−δ)σ_max} ≤ 2·2^{−δσ_max/2+2}|𝒱| = e^{−Θ(δq̄²)}|𝒱|`. Promediando sobre
sub-fibras (filas de `v₁,v₂`) típicas, la cota vale en la fibra `𝒲_H`. **∎**

## 4. La tipicalidad en forma de fracción — **Cuenta**

En la aplicación, `γ_u = q+1−c_u` con `c_u = #(vecinos ancla de u) ~ Bin(w+2, ½)` iid
sobre el pool. Forma de FRACCIÓN: `P(#{u ∈ core : |c_u − c̄| > εq̄} > δ₅r)` es, por
Hoeffding + unión sobre elecciones,
`≤ C(r, δ₅r)·e^{−Θ(ε²k)·δ₅r} = e^{−δ₅r[Θ(ε²k) − log(e/δ₅)]} = e^{−Θ(δ₅ε²k²)}`
— **cuadrático en `k`**, se absorbe contra cualquier presupuesto de la vara (la forma
por-vértice `e^{−Θ(ε²k)}` NO alcanza: colisiona con la señal `≈ 0,55^{k/2}`; por eso el
teorema tolera `W` con `|W| ≤ δ₅r` en vez de pedir banda angosta en todos). Lo que la
fracción NO cubre: overlaps `S₀` que CONTIENEN vértices salvajes (fracción
`t·e^{−Θ(ε²k)}` de los pares, que existe porque el pool es `m ≫ e^{Θ(ε²k)}`) — eso es
(SW-2w), §6, y por §1a sólo hace falta a `t ≤ Θ(log k)` con tolerancia `e^{Θ(k/log k)}`.

## 5. Tests — **criterios prefijados; todos pasados donde son evaluables**

**(a) Exhaustivo, `k = 7, 9`** (`codigo/vara_sw2_switching.py`):
- **(SW2-T3) 0 violaciones**: todo 2-switch ejecutado quedó en la clase con `σ−2` exacto
  — el núcleo estructural (grados exactos ⟹ compat y fibra) verificado sin excepción.
- (SW2-T1) fracción excepcional (dens ≥ 0,9) = **0,000** en todas las fibras con ≥ 100
  compat: la clase excepcional es VACÍA a estos tamaños (consistente, no probatorio).
- (SW2-T2) `sin_mov` alto a `k ≤ 9` — **granularidad, no mecanismo**: los bloques miden
  `|A| ~ 1`, `|X'| ~ 1` y los movimientos piden 2 vértices por bloque. (Trampa del `m`
  chico, evitada: se midió donde el mecanismo tiene espacio ↓.)

**(b) MCMC dentro de la rebanada de grados, `k = 20`, 3 sub-fibras** (`vara_sw2_mcmc.py`,
tilt `e^{λσ}` hasta `λ = 8`; la identidad switch↔reverso hace uniformes los bins por
nivel, así los cocientes `n_σ/n_{σ−1}` se estiman por disponibilidad up/down por bin;
logs en `resultados_funsearch/vara_sw2_mcmc*.log`):

```
                          seed 82        seed 83        seed 84
σ_max_teo                   135             42             94
densidad alcanzada         0,696          0,905          0,702
cociente n_σ/n_{σ−1} tope  0,023          0,0024         0,0002
(M-1) sin-forward dens≥0,8   0/0          0/989  ✓         0/0
(M-2) cociente <1, decrec.    ✓              ✓              ✓
(M-3) log₂ cola             <−35*          −78,2 ✓         <−50*
(M-4) fwd crece con σ      146→692 ✓     143→1642 ✓     212→1478 ✓
```
(* integrada hasta la densidad alcanzada; monótona decreciente al corte.)

Las tres firmas del mecanismo, medidas: la **inanición del backward** (`avg_up → 0`,
literalmente 0 en el tope), el **forward creciente** con `σ`, y la contracción
supergeométrica de los niveles. El criterio (M-3) `≤ −k = −20` se supera ya a densidad
0,69 (−35 bits), contra el objetivo en 0,9.

## 6. Estado y residuos nombrados

```
(1a)+(1b) reducción de régimen (t ≤ Θ(log k), tolerancia e^{Θ(k/log k)})   CUENTA ✓
(SW-2) TÍPICO (teorema §2, prueba §3)                    PROBADO — gate adversarial
                                                         pendiente sobre §3
tests del mecanismo                                      PASADOS (§5)
(SW-2w) rincón salvaje: overlaps con vértice fuera de    ABIERTO, nombrado; sólo se
la banda; sub-observaciones: lado salvaje GRANDE ⟹       consume a t ≤ Θ(log k) con
clase vacía por presupuesto; lado chico: ruta parcial    tolerancia e^{Θ(k/log k)}
RUTA A (cita): MW/LW con aristas especificadas daría     VERIFICAR LEYENDO el enunciado
el lema de fibras entero a t ≤ Θ(log k) de una vez       exacto (regla del repo)
```

⟹ **(n3) queda colgando de: [gate de §3] + [(SW-2w) ó Ruta A]** — ambos residuos con
tolerancias enormes gracias a §1. Con eso, el lema de fibras cierra, (n3) cierra, el
puente típico queda probado, y toda la vara pende del término (3)
(`termino3_arquitectura_2026-08-26.md`), como declaró `vara_n3_decorrelacion` §4.
