# (SW-2) típico PROBADO por switching monótono en σ — y la doble reducción de régimen que achica (n3)

> **Qué es esto (27/08).** El ataque a (SW-2) — el único residuo técnico de (n3) según
> `vara_n3_decorrelacion_2026-08-26.md` §4. Salen: **(§1)** dos reducciones de régimen
> (Cuenta) que bajan el blanco de «C absoluta, todo `t ≤ εk`» a «cualquier costo
> `e^{o(k/log k)}` por flip, sólo `t ≤ Θ(log k)`»; **(§2–3)** la prueba de **(SW-2) en el
> caso típico** (banda angosta de ventanas), por switching monótono en
> `σ = e(N(v₁),N(v₂))` con dos mecanismos: inanición del backward y presupuesto de grados;
> **(§4)** la cuantificación de la tipicalidad en forma de fracción (`e^{−Θ(k²)}` de peso
> excepcional); **(§5)** los tests (exhaustivo + MCMC a `k=20`, criterios prefijados,
> TODOS pasados donde son evaluables); **(§6)** los residuos nombrados.
>
> Etiquetas: §1 **Cuenta** · §2–3 **Probado — GATEADO 27/08** · §4 **Cuenta** ·
> §5 **Medido (criterios prefijados)** · §6 **Abierto (nombrado)**.
> Supersede a `vara_sw2_ataque_2026-08-26.md` (el estado interrumpido de anoche).
>
> ⚠ **Gate adversarial (27/08), TRES agentes: casos I/II, andamiaje, y consumición.
> Saldo total: 1 BLOQUEANTE + 6 GRAVES + ~12 menores, TODOS corregidos en esta versión;
> el MECANISMO sobrevivió entero.** Detalle: `documentos/gate_sw2_2026-08-27.md`.
> Los graves de los gates 2–3 (consumición en `𝒞_w` bajo la medida `den²`, la tercera
> clase de pares «core salvaje / S₀ limpio», y el spec de (SW-2w) unificado) están
> integrados en §4 y §6. Del gate de casos: el bloqueante era de
> ENUNCIADO: faltaba la hipótesis `t ≤ δ₂²q̄/16`, y sin ella el teorema es FALSO
> (contraejemplo ejecutado, `codigo/vara_sw2_gate_contraejemplo_t.py`: `S₀ ⊇ N₁∪N₂`
> congela `σ` en `σ_max` con fibra enorme). Graves: (a) los vértices salvajes DENTRO de
> `D`/`A∪B` no estaban contabilizados en el caso II (tres lugares; cierran vía
> `δ₅r² ≤ (δ₅/ε₀²)q̄²`), (b) la jerarquía decía `δ ≪ δ₂²` y el caso I pide `δ ≤ δ₂⁴/100`.
> Lo VERIFICADO con cuenta reconstruida: (*) y sus órdenes, `Δσ = −2` exacto en ambos
> casos, conteo doble sin multicobertura (la diferencia simétrica determina el
> movimiento), backward bien parametrizado en ambos casos, «cada par `D×D` faltante
> gasta 2» correcto, infactibilidad del caso II (vía Markov), partición EXHAUSTIVA sin
> hueco (la franja `[δ₂q̄, δ₆q̄)` del bloque grande la cubre el caso II, que sólo usa
> `≤ δ₆q̄`), y `σ_max` nunca chico (`v₁,v₂ ∉ W` es hipótesis).

## 1. Dos reducciones de régimen — **Cuenta**

**(1a) El lema de fibras sólo se consume a `t ≤ t₂ = Θ(log k) = Θ(loglog m)`.**
El ensamblaje de (n3) §2 cubre `t ≥ t₂ = Θ(lnln m)` con la cota CRUDA `P_t ≤ P`, que no
usa tipicalidad ni fibras. Los dos regímenes deben solaparse, no extenderse: el lema de
fibras sólo hace falta para `t < t₂`. (La versión previa lo pedía hasta `t₁ = Θ(ln m)`
porque usaba el régimen fino en todo su rango de validez; es innecesario.)
La suma sobre `t ≥ t₂` es geométrica de razón `k²t/M ≪ 1`, dominada por `t₂` (gate 3,
verificado). ⚠ La constante de `t₂` es `β·c'`, donde `1/P = e^{βk ln k}` y `k = c'·ln m`
(T2: `c' ≈ 0,75`): **β es un `Θ` anónimo en (n3) §2 y hay que FIJARLO** para que el spec
de (SW-2w) sea numérico (gate 3).

**(1b) La tolerancia por flip a esos `t` es enorme — pero con la constante ATADA.**
El término `t` del ensamblaje aguanta `F(t) ≤ m^{t/2}` de costo de fibra (⚠ gate 3: el
`t/2` usa `0,242(k−w) < ln m/2`, específico de la constante de T2; con `k ≥ 4,13·ln m`
fallaría en `t=1` — declarado). Con `F(t) = C₁^{t²}` (C₁ = costo por flip), la
restricción VINCULANTE es la de `t = t₂` (el exponente del término es una parábola
convexa en `t`: basta chequear los extremos, y la suma queda dominada por `t = 1` —
gate 3, verificado): `ln C₁ ≤ ln m/(2t₂)`. ⟹ **spec correcto: `C₁ = e^{o(k/log k)}`, o
`e^{θk/log k}` con `θ ≤ 1/(2βc'²)` EXPLÍCITO** — ⚠ gate 3: NO «`e^{Θ(k/log k)}`» con
constante libre (con `θ` grande el alcance del fino cae por debajo de `t₂` y se reabre
la franja intermedia; la versión pre-gate tenía TRES specs distintos). En particular
`C₁ = k^{O(1)}` sobra, y para eso (SW-2) sólo necesita su **forma débil**: fracción
buena `g ≥ k^{−O(1)}` por fibra (el conteo agregado del 3bis da `C₁ = c₂/(c₁·g)`;
⚠ gate 3 verificó que `c₁ = c₁(δ)` NO se degrada con `g` — es propiedad puntual de cada
`G` no excepcional).

**Consecuencia estructural**: hay ahora DOS rutas al lema de fibras completo:
- **Ruta A (cita)**: enumeración con aristas especificadas. ✅ **LEÍDA (27/08)**: la
  cita correcta es **McKay 2011 (arXiv:1002.3018, Thm 3–4)** — no MW1990, que no admite
  pins — y cubre el lema entero con `C` absoluta: `vara_rutaA_mckay_2026-08-27.md`
  (spread `O(n^{1/2+ε})`, pins hasta `O(n^{1+2ε})` aristas: banca incluso filas enteras
  de salvajes ⟹ esquema para (SW-2w) con la misma cita).
- **Ruta B (autocontenida)**: los flips del 3bis + (SW-1) + (SW-2). De ésta, el caso
  típico queda PROBADO abajo; el rincón salvaje es (SW-2w), §6.

## 2. Setup y el enunciado probado

**Clase.** Sub-fibra `𝒱`: grafos sobre `V`, `|V| = r`, con (i) filas de `v₁, v₂` fijas
(⟹ `N₁ = N(v₁)∖{v₂}`, `N₂ = N(v₂)∖{v₁}` conjuntos fijos, `n_i = |N_i|`; ⚠ gate 2:
`n_i ∈ [q̄(1−ε)−1, q̄(1+ε)+1]` es AUTOMÁTICO en toda sub-fibra si `v₁,v₂ ∉ W` — la
ventana de ancho 2 fuerza filas típicas; el `−1` es el caso `v₁∼v₂`), (ii)
`G[S₀] = H` fijo (`t = |S₀|`, `v₁,v₂ ∈ S₀`), (iii) ventanas `deg(u) ∈ {γ_u, γ_u+1}` con
el conteo global de altos fijo. **Hipótesis de banda angosta (típico)**: hay `q̄` con
`ε₀r ≤ q̄ ≤ (1−ε₀)r` tal que todo `u` salvo un conjunto `W` con `|W| ≤ δ₅r` cumple
`γ_u ∈ [q̄(1−ε), q̄(1+ε)]`, y `v₁, v₂ ∉ W`. Jerarquía de constantes:
`δ ≪ δ₂⁴ ≪ δ₂ ≪ ε₀` y `ε, δ₅ ≪ δ₂·δ` (cada desigualdad usada se lista en §3).
⚠ Gate 27/08: la jerarquía decía `δ ≪ δ₂²` y NO alcanza — el caso I pide `δ ≤ δ₂⁴/100`.
El orden de elección es consistente y sin circularidad: `ε₀ → δ₂(ε₀) → δ → ε, δ₅`.

> **Teorema (SW-2 típico).** Bajo la banda angosta, para `δ ≤ δ₀(ε₀)`, **`t ≤ δ₂²q̄/16`**,
> `q̄ ≥ q₀(ε₀)` y `δq̄² ≥ C₀` (⚠ gate 2: sin esto el régimen `δσ_max = O(1)` es vacuo):
> `#{G ∈ 𝒱 : e(N₁,N₂) ≥ (1−δ)·σ_max} ≤ e^{−c·δ·q̄²}·|𝒱|`, con `σ_max` el total de pares
> cruzados ordenados y `c = c(ε₀) > 0`. (Muchísimo más fuerte que la forma débil de §1b.)
> ⚠ **La hipótesis sobre `t` es NECESARIA, no cosmética** (gate 27/08): con `S₀ ⊇ N₁∪N₂`
> (basta `t ≈ q̄`) todas las aristas que `σ` cuenta quedan congeladas por `H`, los
> movimientos de §3 no existen, y hay sub-fibras ENORMES clavadas en `σ = σ_max`
> (contraejemplo ejecutado: `codigo/vara_sw2_gate_contraejemplo_t.py` — `D`-clique dentro
> de `S₀`, parte `X` libre, banda exacta). En la aplicación `t = Θ(log k) ≪ q̄`: sobra.

**Herramienta.** 2-switches (borrar `xy, uw`; agregar `xu, yw`) con los cuatro vértices
fuera de `{v₁,v₂}` (automático: `A,B,D ⊆ N₁∪N₂ ∌ v₁,v₂`, y `X'` excluye `S₀`) y sin
tocar pares `S₀`-internos — borrar/agregar aristas `S₀`–exterior SÍ está permitido:
`G[S₀]` fija sólo las internas (gate 2, punto filoso resuelto a favor): **preservan
todos los grados exactamente** ⟹ quedan en `𝒱` (verificado sin excepción, §5-T3).
`σ(G) = #{(x,y) ∈ N₁×N₂, x≠y, x∼y}` (ordenados); `ω{p,q} ∈ {0,1,2}` el peso cruzado.
Convención (gate 2): los movimientos se cuentan ORIENTADOS en los DOS lados del conteo
doble — en el caso II las dos orientaciones dan grafos destino distintos y sin fijarla
hay un factor ≤ 4 suelto. El conteo doble es una inyección genuina: la diferencia
simétrica `E(G)ΔE(G′)` (4 pares, de tipos distinguibles) determina el movimiento; y
`N_bwd` cuenta un SUPERCONJUNTO de las reversas — legítimo como cota superior.

## 3. La prueba (cadena monótona con contracción `O(δ)` por paso)

Se compara `|𝒱_σ|` con `|𝒱_{σ−2}|` para `σ ≥ (1−2δ)σ_max` por conteo doble sobre una
familia de movimientos que bajan `σ` en EXACTAMENTE 2. La partición en casos depende sólo
de `(N₁, N₂)` (constantes en la sub-fibra). `A = N₁∖N₂`, `B = N₂∖N₁`, `D = N₁∩N₂`;
`n₁, n₂ ∈ [q̄(1−ε)−1, q̄(1+ε)+1]` (automático, §2).

**Presupuesto (se usa en los dos casos).** Si `σ ≥ (1−2δ)σ_max`, el total de pares
cruzados NO adyacentes es `≤ 2δσ_max ≤ 2δ(1+ε)²q̄² + O(q̄)`. Para `x ∈ N₁` típico:
`e(x, N₂) ≥ (n₂−1) − miss(x)` con `Σ_x miss(x) ≤ 2δσ_max` ⟹
`e(x, V∖N₂) ≤ γ_x + 1 − (n₂−1) + miss(x) ≤ (2ε q̄ + 3) + miss(x)`. (*)

**Caso I: `|A|, |B| ≥ δ₂ q̄`.** Movimiento: borrar dos aristas cruzadas `xy, uw`
(`x,u ∈ A` distintos, `y,w ∈ B` distintos), agregar `xu ⊆ A`, `yw ⊆ B` (pesos 0):
`Δσ = −2` exacto. Requiere `x≁u`, `y≁w`.
- *Forward*: pares ordenados de aristas A–B disjuntas `≥ e(A,B)² − e(A,B)·O(q̄)` (el
  `O(q̄³)` se absorbe con `q̄ ≥ q₀`), y
  `e(A,B) ≥ |A||B| − 2δσ_max ≥ |A||B|(1 − 2δ(1+ε)²/δ₂²) ≥ |A||B|/2` para
  `δ ≤ δ₂²/8(1+ε)²`. Obstrucciones: por (*) sumado sobre la parte TÍPICA de `A`,
  `2e(A,A) ≤ |A|(2εq̄+3) + 2δσ_max + (salvajes, abajo)`, y los pares malos con `x∼u`
  son `≤ 2e(A,A)·|B|²`; ídem lado `B`. Fracción mala
  `≤ 8[(2εq̄+3)/(δ₂q̄) + 2δ(1+ε)²/δ₂²] ≤ 1/4` para `ε ≤ δ₂/128`, `δ ≤ δ₂²/256`,
  `q̄ ≥ 10³/δ₂`. Los vértices salvajes de `A∪B` (≤ δ₅r, cap trivial `e(x,A) ≤ |A|`)
  aportan `≤ 2δ₅r(1+ε)q̄·|B|²` ternas malas (⚠ gate: acá faltaba un factor `|B|`):
  fracción `≤ 16(1+ε)δ₅r/(δ₂²q̄) ≤ 16(1+ε)δ₅/(δ₂²ε₀) ≤ 1/8` para `δ₅ ≤ δ₂²ε₀/256`.
  Los pares `S₀`-internos excluidos: `≤ 4t²(1+ε)²q̄²` sobre el baseline `|A|²|B|²/4`:
  fracción `≤ 16t²(1+ε)²/(δ₂⁴q̄²) ≤ 1/8` para `t ≤ δ₂²q̄/16` (la hipótesis del teorema;
  ⚠ gate: con el `t ≤ δ₂²q̄/8` previo esta fracción era `1/4`, no «nula»).
  Presupuesto total `≤ 1/4 + 1/8 + 1/8 = 1/2`
  ⟹ `N_fwd ≥ (|A|²|B|²/4)/2 ≥ δ₂⁴q̄⁴/8`.
- *Backward* (desde `𝒱_{σ−2}`): el reverso elige DOS pares cruzados A–B faltantes
  (`≤ (2δσ_max+2)²` ordenados) y verifica `xu, yw ∈ E`:
  `N_bwd ≤ 8δ²(1+ε)⁴q̄⁴ + O(q̄²)`.
⟹ `|𝒱_σ|/|𝒱_{σ−2}| ≤ N_bwd^max/N_fwd^min ≤ 64(1+ε)⁴·δ²/δ₂⁴ ≤ 100δ²/δ₂⁴ ≤ δ` para
`δ ≤ δ₂⁴/100` (⚠ gate: esta condición es la que fija `δ ≪ δ₂⁴` en la jerarquía). **∎(I)**

**Caso II: `min(|A|,|B|) < δ₂q̄`.** Primero: el otro bloque también es chico o la clase
es vacía. Si `|A| < δ₂q̄` y `|B| ≥ (4ε+2δ₂)q̄`: para `x ∈ D` todo no-vecino en
`N₁∪N₂∖{x}` es un par cruzado faltante (en la orden que corresponda; los de `D` aportan
AMBAS), así que `Σ_{x∈D}(miss₁+miss₂)(x) ≤ 4δσ_max` ⟹ por Markov la mitad de `D` tiene
`miss(x) ≤ 8δσ_max/|D| = O(δq̄/δ₂)`, y como `|D|/2 > δ₅r` (jerarquía) existe `x ∈ D`
**típico** con miss chico:
`deg(x) ≥ |D| + |B| − 1 − miss(x) ≥ q̄(1−ε−δ₂) + |B| − o(q̄) > q̄(1+ε) + 1` ⟹ viola la
ventana ⟹ `𝒱_σ = ∅` en ese rango. Queda `|A|, |B| ≤ (4ε+2δ₂)q̄ =: δ₆q̄` y
`|D| ≥ q̄(1−ε−δ₆) − 1`, con `D` casi-clique (los pares `D×D` entran doble en `σ`).
Movimiento: borrar `xy` interna a `D` y `u'w'` interna a
`X' := V ∖ (N₁∪N₂∪S₀∪W)`; agregar `xu', yw'` (peso 0 pues `u',w' ∉ N₁∪N₂`):
`Δσ = −2` exacto. Requiere `x≁u'`, `y≁w'`.
- `|X'| ≥ r − q̄(1+ε+2δ₆) − t − δ₅r − 2 ≥ ε₀r/2` (usa `q̄ ≤ (1−ε₀)r` y constantes chicas).
- *Aristas dentro de `X'`*: presupuesto: las aristas `X'→D` están capadas por (*) del
  lado `D` sobre la parte TÍPICA (`≤ |D|(2εq̄+3) + O(δq̄²)`) **más `≤ δ₅r·|X'| ≤ δ₅r²`
  por los salvajes de `D`** (⚠ gate: `W∩D ≠ ∅` es posible, sólo `v₁,v₂ ∉ W` es
  hipótesis); las `X'→A∪B` por `≤ 2δ₆q̄·(q̄(1+ε)+1) + δ₅r²` (ídem salvajes de `A∪B`);
  y los sumideros `X'→S₀ ≤ tr`, `X'→W ≤ δ₅r²`. Cada `δ₅r² ≤ (δ₅/ε₀²)q̄²` y
  `tr ≤ tq̄/ε₀`: todos `≪ ε₀rq̄` por la jerarquía (`δ₅ ≪ δ₂δ ≪ ε₀²`) y la hipótesis
  sobre `t`. Los vértices de `X'` sí son todos típicos (`W` excluido de `X'`) ⟹
  `e(X',X') ≥ [|X'|q̄(1−ε) − O((ε+δ₆+δ+δ₅/ε₀²)q̄² + tq̄)]/2 ≥ ε₀ r q̄/8`.
- *Forward*: `e(D,D) ≥ (|D|² − |D|)/2 − 2δσ_max ≥ |D|²/4`; las aristas `D`-internas con
  ambos extremos en `S₀` están congeladas y se excluyen: `≤ t² ≪ |D|²` (hipótesis de `t`;
  ⚠ gate: faltaba esta exclusión). Obstrucciones `x∼u'` (e ídem `y∼w'`, factor 2): las
  ternas malas se cuentan eligiendo el par adyacente `(x,u') ∈ D×X'` (`≤ e(D,X')`), el
  `y ∈ N(x)∩D` (`≤ |D|`) y el `w' ∈ N(u')∩X'` (`≤ q̄(1+ε)+1`, legítimo: `u'` es típico):
  malas `≤ 2·e(D,X')·|D|·q̄(1+ε)`, con
  `e(D,X') ≤ |D|(2εq̄+3) + 2δ(1+ε)²q̄² + δ₅r²` (parte típica por (*); salvajes de `D`
  con el cap trivial `|X'|`). Contra el baseline `(|D|²/4)(ε₀rq̄/8)`: fracción
  `≤ 64(1+ε)·[2ε + O(δ+δ₅/ε₀²)/(1−ε−δ₆)]/ε₀ ≤ 1/2` por la jerarquía
  (⚠ gate: la fórmula previa tenía un `·(|D|/1)` que no parseaba; ésta es la cuenta).
  ⟹ `N_fwd ≥ (|D|²/4)(ε₀rq̄/8)/2 ≥ ε₀(1−ε−δ₆)² q̄³ r/128`.
- *Backward*: el reverso elige un par `D`-interno faltante (`≤ δσ_max + O(q̄) = O(δq̄²)`,
  pues cada par `D×D` faltante gasta 2 del presupuesto `2δσ_max`) y
  `u' ∈ N(x)∩X'`, `w' ∈ N(y)∩X'` con `u'≁w'`: `≤ O(δq̄²)·(q̄(1+ε))²` si `x,y` típicos.
  ⚠ gate: si un extremo del par faltante es salvaje el cap es `|X'| ≤ r`, y el cociente
  queda `O(δq̄²r²)/(ε₀q̄³r/128) = O(δ/ε₀²)` — cierra igual, con peor constante.
⟹ `|𝒱_σ|/|𝒱_{σ−2}| ≤ O(δq̄⁴)/(c(ε₀)q̄³r) ≤ O(δ/ε₀-const) ≤ 1/2` para `δ` chico
(`q̄ ≤ r`). **∎(II)**

**Cierre.** En ambos casos `|𝒱_σ| ≤ ½|𝒱_{σ−2}|` para todo `σ ≥ (1−2δ)σ_max`. Encadenando
por paridad desde `(1−δ)σ_max` hasta `(1−2δ)σ_max` (`≥ δσ_max/2 − 1` pasos):
`#{σ ≥ (1−δ)σ_max} ≤ 2·2^{−δσ_max/2+2}|𝒱| = e^{−Θ(δq̄²)}|𝒱|` (no trivial por
`δq̄² ≥ C₀`; y `N_fwd ≥ 1` es POR GRAFO ⟹ nivel alto no vacío arrastra el de abajo —
no existe la trampa del nivel vacío, gate 2). **∎**

**Promedio a la fibra `𝒲_H` (fuera del teorema).** La partición de `𝒲_H` por filas de
`v₁,v₂` es genuina y CADA sub-fibra es típica automáticamente (§2) ⟹ la cota vale en
`𝒲_H` con las mismas constantes — sin necesitar la Cuenta de §4 para esto (gate 2).
**Diccionario al consumidor** (gate 2, deuda de dos líneas al ensamblar): (SW-2) en
n3 §3bis usa `e(N(v₁),N(v₂))` NO ordenado contra `|N(v₁)||N(v₂)|` con `v₁,v₂`
incluidos; el cambio cuesta `O(1/q̄)` en `δ` y `O(q̄)` pares por sub-fibra — se absorbe
redefiniendo `δ`.

## 4. La tipicalidad en forma de fracción, Y su consumición — **Cuenta (gateada)**

En la aplicación, `γ_u = q+1−c_u` con `c_u = #(vecinos ancla de u) ~ Bin(w+2, ½)` iid
sobre el pool (gate 3 lo verificó contra `vara_1r_tipico` §1: los conjuntos de aristas
ancla son disjuntos por `u`; y las escalas cierran: `c̄ ≈ k/4`, `q̄ ≈ r/2`). Forma de
FRACCIÓN: `P(#{u ∈ core : |c_u − c̄| > εq̄} > δ₅r)` es, por Hoeffding + unión,
`≤ C(r, δ₅r)·e^{−Θ(ε²k)·δ₅r} = e^{−Θ(δ₅ε²k²)}` — cuadrático en `k` (pide
`ε²k ≫ log(1/δ₅)`: asintótico legítimo, constantes sin fijar). La forma por-vértice
`e^{−Θ(ε²k)}` NO alcanza; por eso el teorema tolera `W` con `|W| ≤ δ₅r`.

**La consumición en `𝒞_w = Σden²s²/Σden²`** (hueco GRAVE del gate 3, ahora escrito):
1. `s_celda ≤ 1` siempre (`X = η·sg·1[compat]`, `η,sg = ±1` ⟹
   `|E[X|ancla]| ≤ P[compat|ancla]`; verificado por gate 3).
2. **Cambio de medida**: el peso `e^{−Θ(δ₅ε²k²)}` está calculado bajo la medida uniforme
   de anclas; en `𝒞_w` entra ponderado por `den²`, y el cociente `max den/den_típico`
   puede ser `e^{O(k log k)}` ⟹ contribución `≤ e^{−Θ(k²)}·e^{O(k log k)} = e^{−Θ(k²)}`.
   **El margen real es `k² ≫ k log k`** — ⚠ NO la comparación contra la señal
   `0,55^{k/2}` (cuenta pre-gate, hecha bajo la medida equivocada; gate 3).
3. ⚠ **Tercera clase de pares** (gate 3; ni §1a ni el §4 pre-gate la ruteaban): celdas
   típicas cuyo CORE tiene `> δ₅r` salvajes con `S₀` limpio — a `t < t₂` no tienen lema
   de fibras. Ruteo: crudo × fracción hipergeométrica de esos cores
   (`C(r,δ₅r)(|Bad|/M)^{δ₅r} = e^{−Θ(δ₅ε²k²)}`, con `|Bad|/M ≤ 2e^{−Θ(ε²k)}` por
   Chernoff sobre el pool), que mata al `e^{βk log k}` del crudo. ✓

Lo que la fracción NO cubre: overlaps `S₀` que CONTIENEN salvajes (fracción
`t·e^{−Θ(ε²k)}` de los pares — existe porque el pool es `m ≫ e^{Θ(ε²k)}`): eso es
(SW-2w), §6. ⚠ Gate 3: ahí el descuento `e^{−Θ(ε²k)}` NO ayuda materialmente — pierde
contra el `e^{βk log k}` del crudo por un log en el exponente ⟹ `F_w` debe cerrar solo,
dentro del spec de §1b.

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
(1a)+(1b) reducción de régimen (t ≤ Θ(log k))          CUENTA, gateada; ⚠ FIJAR β (la
                                                       cte de 1/P en n3 §2) para que t₂
                                                       y el spec sean numéricos
(SW-2) TÍPICO (teorema §2, prueba §3)                  PROBADO Y GATEADO — 3 gates:
                                                       1 bloqueante de enunciado +
                                                       6 graves + ~12 menores, todos
                                                       corregidos acá;
                                                       gate_sw2_2026-08-27.md
tests del mecanismo                                    PASADOS (§5)
(SW-2w) rincón salvaje                                 ⚠ ABIERTO de nuevo (27/08 noche:
                                                       el «DISUELTO por Ruta A» fue
                                                       RETIRADO por el gate de esa
                                                       composición — bloqueante de
                                                       umbrales). Esquema nuevo SIN
                                                       gate: mini-pinneo de las ≤ t
                                                       filas de S₀∩W (sin Thm 3) +
                                                       cota trivial base 2 + flips de
                                                       RUTA B con extremos típicos:
                                                       vara_rutaA_mckay §3. La
                                                       β-independencia se recupera por
                                                       la C absoluta del switching
                                                       (t ≤ δ₂²q̄/16 = Θ(k)).
RUTA A: McKay 2011 Thm 7 (subgrafo INDUCIDO)           GATEADA (1 bloqueante + 2 graves,
                                                       correcciones aplicadas): vale
                                                       como lema del caso TODO-MODERADO
                                                       (C = 2, t ≤ k^{1/5}) y
                                                       confirmación independiente; NO
                                                       cubre el rincón salvaje. PDF
                                                       archivado, «⋯» leídos.
                                                       vara_rutaA_mckay_2026-08-27.md
```

⟹ **(n3) queda colgando de: [gate del esquema mini-pinneo + Ruta B (rutaA §3)] +
[escribir (SW-1)] + las escrituras menores señaladas (diccionario del consumidor,
§3-cierre)**. Con eso el lema de fibras cierra, (n3) cierra, el puente típico queda
probado, y toda la vara pende del término (3) (`termino3_arquitectura_2026-08-26.md`).
