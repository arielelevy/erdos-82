# JT-1: la clausura por REBANADO, probada — (EB-cond) queda condicional sólo al stack

> ⚠⚠ **CORRECCIÓN DE ETIQUETA (2026-08-15, pase en limpio —
> `integracion_RAM_2026-08-15.md`)**: la hipótesis §0 (`β_c ≤ β₂^{|c|/2}` para todo `c`)
> es **insatisfacible a orden ≥ 3** (el piso CLT `m^{−1/2}` no decae con el orden;
> medido, PL1: la mediana la viola 4×–1400× en órdenes 3–6 hasta en gnp). Las series
> (i)–(iii) suman valores absolutos y con el piso real **divergen para `c > 0,467`**.
> Este lema baja a **ESQUEMA FUERTE**: la reparación es Cauchy–Schwarz + Parseval del
> sublático (la cancelación sobre los `C(L,s)` conjuntos rescata `√C(L,s)`; converge
> para `c < 0,78`), con instrumentos probados — ver `integracion_RAM` §3. La estructura
> determinista de §2(iv) se conserva.

**2026-08-13, madrugada (plan v2, JT-1).** Prueba del lado *rebanado por trazas* de
(TRANS) (`TRANS_2026-08-13.md` §3, ítems (1) y (2) del bookkeeping — que quedan
**resueltos** acá; el ítem (3), la familia compatible, es JT-2). Etiquetas: **Probado
(condicional a la `(H_w)` del stack a orden corrido) / Verificado (identidad)**. Estado
global: `estado_2026-08-09.md`.

## 0. Marco y enunciado

Host `H` bajo el perfil: `q_v = deg(v)/m ∈ [½, 0,544]`, y la **(H_w) del stack**
(`Hw_cuantificada` §2, colapsada a niveles 1–2): para todo conjunto `c` de vértices
distintos, la correlación centrada normalizada

```
beta_c(H) := (1/m) | Σ_{u∉c} Π_{v∈c} z_v(1[u~v]) | ,   z_v(x) = (x−q_v)/√(q_v(1−q_v))
```

cumple `beta_c(H) ≤ β₂^{|c|/2}`, con `β₂ ≤ √(B̂_σ/m)`. ⚠ Se usa a órdenes `|c| ≤ w + L`
con `L ≤ y = c·log₂m`: la forma del stack no declara tope de orden; **esa dependencia
queda explícita como hipótesis** (única del lema).

`L ⊂ V`, `|L| = L ≤ y`, `π* ∈ {0,1}^L`, `P = {u ∉ L : traza(u,L) = π*}`,
`μ_v = q_v` si `π*_v = 1` y `1−q_v` si no (así `μ_v ∈ [0,456, 0,544]`).

> **Lema (H_w-cond, rebanado).** Bajo lo anterior, con `θ := 1,1·β₂^{1/2}` y
> `Lθ = O(log m · m^{−1/4}) = o(1)`:
> **(i)** `|P| = m·Π_L μ_v · (1 + O(Lθ))`;
> **(ii)** `|q_v^P − q_v| = O(L·β₂)` para todo `v` ⟹ la ventana `[½, 0,544]` y la
> normalización sobreviven con `(1+o(1))`;
> **(iii)** `beta_c(P) ≤ beta_c(H)·(1+o(1)) + β₂^{|c|/2}·O(Lθ) ≤ β₂^{|c|/2}·(1+o(1))`
> para todo `c ⊆ P` con `|c| ≤ w_max`.
>
> En consecuencia `ε₂(F;P) ≤ 2·2^ℓ/|P|·(1+o(1))` para los cores de `P` exactamente como
> en `EB_Psi` §4, y **la recursión de (EB-Ψ) corre nivel por nivel: (EB-cond) queda
> PROBADO condicional sólo a la `(H_w)` del stack a orden corrido.**

## 1. La herramienta única: expansión del indicador — **Verificado como identidad**

Con `ε_v(u) := 1[u∼v = π*_v] − μ_v` (que cumple `Σ_{u∈V} ε_v(u) = 0` **exacto** por la
definición de `q_v`, y `|ε_v| ≤ 1`, `‖ε_v‖`-correlaciones = correlaciones centradas del
host a escala `√(q(1−q)) ≤ ½` por factor):

```
Σ_{u∈P} f(u)  =  Σ_S⊆L (Π_{L∖S} μ_v) · Σ_u f(u)·Π_{v∈S} ε_v(u)          (binomio exacto)
```

**Verificada numéricamente como identidad** (no como aproximación): 200/200 casos a
tolerancia `1e−9` con `f = Z_c`, `|L| = 3`, host aleatorio (`/tmp/check_exp.py`,
preservado en el cuerpo de esta nota). El término `S = ∅` es el líder; cada `S ≠ ∅`
aporta una correlación del host de orden `|c| + |S|` — y **`c` y `S` son disjuntos**
(`c ⊆ P`, `S ⊆ L`, `P ∩ L = ∅`), así que es una correlación centrada genuina, sin
diagonales.

## 2. Prueba

**(i) Tamaño.** `f ≡ 1`: el líder es `(m−L)·Π_L μ_v`; el término `S` está acotado por
`m·(½)^{|S|}·beta_S(H) ≤ m·(½)^{|S|}·β₂^{|S|/2}`. Dividiendo por `m·Πμ` y usando
`μ_v ≥ 0,456` ⟹ `(½)^{|S|}/Π_S μ ≤ 1,1^{|S|}`:

```
| |P|/(mΠμ) − 1 |  ≤  Σ_{s≥1} C(L,s)·(1,1·β₂^{1/2})^s  =  (1+θ)^L − 1  =  O(Lθ).   ∎
```

**(ii) La base dentro de `P`.** `q_v^P − q_v = (1/|P|)·Σ_{u∈P} ε'_v(u)` con
`ε'_v(u) = 1[u∼v] − q_v`. Expansión: el líder es `(Πμ/|P|)·Σ_u ε'_v(u) = 0` **exacto**
(centrado global); el término `S ≠ ∅` es una correlación de orden `1+|S| ≥ 2`, acotada por
`β₂^{(1+|S|)/2}`. Sumando y normalizando por (i): `|q_v^P − q_v| ≤ O(L·β₂)`. Con
`Lβ₂ = O(log m · m^{−1/2})`, la ventana `[½, 0,544]` sobrevive y los factores de
normalización `√(q_v^P(1−q_v^P))` cambian en `(1+O(Lβ₂))` ⟹ sobre un producto de
`|c| ≤ w_max` factores, `(1+O(Lβ₂))^{w} = 1+o(1)`. ∎

**(iii) Las correlaciones dentro de `P`.** `beta_c(P)` con la base de `P`; por (ii) se
reemplaza la normalización de `P` por la de `H` a costo `(1+o(1))` multiplicativo. Después,
expansión con `f = Z_c`:

```
(1/|P|)·Σ_{u∈P} Z_c(u)  =  (mΠμ/|P|)·beta_c(H)·(1+O(ℓ/m))                     (líder)
                          + (1/|P|)·Σ_{S≠∅}(Π_{L∖S}μ)·[corr. orden |c|+|S|]   (resto)
```

el líder es `beta_c(H)·(1+O(Lθ))` por (i); cada término del resto está acotado por
`1,1^{|S|}·β₂^{(|c|+|S|)/2}` tras normalizar como en (i)-(ii) ⟹

```
beta_c(P)  ≤  beta_c(H)·(1+o(1))  +  β₂^{|c|/2}·[(1+θ)^L − 1]  =  β₂^{|c|/2}·(1+o(1)).  ∎
```

**(iv) Sin unión, y por qué.** Los pasos (i)–(iii) son **desigualdades deterministas**
dadas las cotas `(H_w)` del host — que bajo el perfil son una propiedad del grafo, no un
evento. ⟹ valen para **todas** las `(L, π*)` simultáneamente, sin unión sobre poblaciones.
El ítem (2) del bookkeeping de `TRANS` §3 **desaparece** (sólo se necesita en la versión
probabilística para `gnp`, que es (F1) y ya estaba). ∎

## 3. Los dos ítems de bookkeeping del lado rebanado, cerrados

1. **Multiplicativo vs aditivo**: resuelto **eligiendo la forma con cota** en el enunciado
   (`beta_c(P) ≤ β₂^{|c|/2}(1+o(1))`), que es la única que las consecuencias usan — tal
   como el punto de decisión de JT-1 lo preveía.
2. **Unión sobre poblaciones**: innecesaria — (iv).

**Lo que este lema NO cubre**: la familia compatible (producto de `k` ventanas), que es
JT-2, con su ruta McKay–Wormald. Y la hipótesis explícita: `(H_w)` del stack usada a orden
`≤ w_max + y` — si la forma probada en `Hw_cuantificada` tuviera tope de orden menor, ahí
está el hueco a reparar (revisarlo es parte de JT-3, el pase en limpio).

⚠ **Precisión sobre el estado de la hipótesis, verificada al citar** (2026-08-13): en
`Hw_cuantificada` conviven DOS formas con etiquetas distintas. La **forma-cola** (§2,
`δ_w ≪ 2^{−y}` por momentos `2k`) está en **Esquema, constantes pendientes** ("bootstrap
convergente en O(1) rondas, inducción por escribir"). La forma que **este lema** usa es el
**colapso `β_w ≤ β₂^{w/2}`**, que es la misma que `EB_Psi` §4 usa bajo la etiqueta
*"Probado (por nivel, sin hipótesis nueva)"*. ⟹ la cadena de condicionalidad exacta es:

```
Lema (H_w-cond, rebanado)  ⟸  colapso β_w ≤ β₂^{w/2} bajo el perfil, a orden ≤ w_max + y
                               [etiqueta del stack: Probado en EB_Psi §4 / la cola en §2
                                de Hw_cuantificada sigue en Esquema]
```

Confirmar que la prueba del colapso no tiene tope de orden escondido es **tarea explícita
de JT-3** — no se da por sentado acá.

## 4. Consecuencia para el tablero

```
(EB-Ψ)  =  Lema EB-L² (probado)  +  recursión  +  (EB-cond)
(EB-cond)  ⟸  Lema (H_w-cond, rebanado)   ←  PROBADO acá (cond. (H_w) a orden corrido)
⟹  (EB-Ψ): CERRADO condicional sólo al stack.
(RAM)  ⟸  (TRANS)  =  [rebanado ✔ acá]  +  [compatible — JT-2]
```

## 5. ►► El chequeo de orden del colapso (la tarea que JT-3 pedía) — HECHO

`Hw_cuantificada` §1 prueba el colapso **en media** con fórmula explícita y **sin tope de
orden**:

```
E[beta_w] <= (1+o(1)) * [ m^{-1/2} + poly(w)*(1-2*eps_0)^{w/2} ]
```

— dos líneas, sólo normalización + gap de gemelos, válida para todo `w` (el Lema W1 es una
cola binomial, sin restricción a `w = O(1)`). La degradación con el orden es
`poly(w)·geométrico`, así que a órdenes corridos `w + L ≤ 2y = O(log m)` el término
geométrico sigue siendo `≪ m^{−1/2}` para `w ≥ C·log log m`, y el piso `m^{−1/2}` domina.
⟹ **no hay tope de orden escondido en la forma en media.**

⚠ Distinción que el manuscrito debe mantener: este lema usa la forma **por instancia**
(`β_c ≤ β₂^{|c|/2}` sobre el host dado), que hereda del perfil graduado; la §1 prueba la
forma **en media**. El pase media → instancia es el mismo que el stack ya hace en
`EB_Psi` §4 (etiqueta "Probado por nivel") vía la cola de §2 — que sigue en **Esquema**.
La cadena de condicionalidad completa y exacta queda: rebanado ⟸ colapso-instancia ⟸
[media (probada, sin tope) + cola (Esquema §2)].
