# Frente P (ola 4) — cota inferior de F en spread acotado, desde la técnica de AKS

> **Gateado el 13/11 por GA** (`../GA/INFORME.md`; un agente, no multiagente). **P9 cae tal como está
> escrita** (bloqueante): con la secuencia de grados `d+2, d, d+1, …, d+1` todo grafo tiene
> `h₁ ≥ m−1`. **Grave:** (LOC) tiene que cubrir `k ∈ [m^β, m]`, no sólo `k ≤ m^{0,85}`; eso afecta a P9 y
> P10. Menores en P1(i) (Markov da `2n/K`), P8 (`hom = m^{o(1)}`) y P11 (pide `h₁ ≥ m₀`). P2–P7
> quedan. Las citas de AKS y el rango de McKay 2011 Thm 7 coinciden con el PDF. El texto de abajo
> se conserva sin cambios.
>
> **Corregido el 10/12** (INFORME A §5.1–5.2, del objetivo del 13/11, después del gate G de un agente:
> `../../objetivo_2026-11-13/G/INFORME.md`). P9 y P10 ya no dependen de (LOC): A5–A7 cubren todo
> `k ∈ [m^{2/3+δ}, m]`. Los enunciados vigentes están en los recuadros de §5.

**Procedencia:** frente P de la ola 4 del objetivo «Erdős #82: halving en hosts casi-extremales» (ficha
`docs/factory/olas/erdos82-ab6c5cbfba82/ola-04-tc2-endgame-prueba-contra-gadget.md`, sección P).
Autor: Claude (Claude Code), 13/11/2026, una sesión. **SIN GATE** (ni cruzado ni multiagente).
Sin cómputo: sólo lectura, cuentas a mano y un `sha256sum`. **#82 sigue abierto; Q y TC-2 siguen abiertos.**

**PDF usado:** `documentos/factory_2026-11-13/P/aks_0710.2106v2.pdf` (arXiv:0710.2106v2, 25/02/2008,
14 páginas; bajado de arxiv.org el 13/11; sha256 `82584ccf…b792df1`). Todas las citas de §1 son
**textuales del PDF, leídas página por página en esta sesión**; los números de página son los
impresos al pie, que coinciden con los del PDF.

**Etiquetas:** Probado (prueba completa acá, sin revisión independiente) / Reducción / Condicional /
Abierto / Medido (no hay mediciones nuevas; las citadas son de otros frentes). Antes de escribir:
`grep` de «claw», «K_{1,3}», «line graph», «Thm 1.2», «1002.3018» en `documentos/` e `historia/`.
Lo que ya estaba en el repo se cita como tal.

## 0. Resumen por enunciado

| # | Enunciado | Etiqueta |
|---|---|---|
| P1 | El paso de AKS (Prop 2.2) es un halving **unilateral** de `Δ` con retención `1 − 1/K`, gratis por Markov. El análogo **bilateral** (spread) tiene retención universal **a lo sumo ½**: es la barrera `H_r` | **Probado** (cuenta + lemas ya gateados de A/A2) |
| P2 | El paso 2 de AKS (Prop 2.1, pelado por debajo de `αd`) no sirve con `α ≥ ½` (Remark 1 de AKS); testigo explícito: todo árbol | **Probado** (elemental) |
| P3 | **Q_mult(γ,ε) ⟺ EFS polinomial:** «todo host `(1+ε)`-nearly regular tiene `F ≥ |H|^γ`» equivale a `f(n,1) ≥ c·n^γ`; y es **falso para `γ > ½`** | **Probado** (AKS Thm 1.2 + complemento; Thm 1.4) |
| P4 | **#82 ⟺ endgame en spread lineal:** para `η > 0` chico fijo, #82 equivale a «`F(H)/ln|H| → ∞` sobre los hosts con `spr(H) ≤ η|H|`» | **Probado** (misma reducción que el preprocesado AKS del repo, enunciada como equivalencia) |
| P5 | Ubicación exacta de Q: entre P4 (spread `η m`, ⟺ #82) y Q (spread ≤ 1) está **sólo** la cadena de halvings; retención `ρ` constante por halving da `F ≥ m^{γ·log₂(2ρ)}`, vacía en `ρ = ½` | **Reducción** (es la cadena de C3 §3 leída en la escala de AKS) |
| P6 | Forma (b), clases sin hipótesis de spread: grafos `K_{1,t}`-libres `F ≥ m^{1/t} − t`; grafos de líneas `F ≥ √m − ½` | **Probado** (elemental; casos triviales de Erdős–Hajnal) |
| P7 | Forma (b) en `R ∪ M` con `R` unión disjunta de cliques `K_{d+1}` y `M` matching: `F ≥ m/3` | **Probado** (orientación balanceada) |
| P8 | Obstrucción para (b) no trivial: toda clase donde el lado (b) es nuevo debe admitir `hom = O(log m)`; ahí la única cota conocida es Ramsey | **Probado** (como enunciado de obstrucción) |
| P9 | Corregido 10/12: con spread 2 balanceado (cada valor extremo en `≥ θm` vértices), `h₁ ≤ m^{2/3+o(1)}` w.h.p. | **Probado módulo gate de un agente** (Corolario A-h₁ con el arreglo G-A1) |
| P10 | Corregido 10/12: spread ≤ 2, no constante, densidad constante ⟹ `F ≤ m^{2/3+o(1)}` w.h.p. | **Probado módulo gate de un agente** (Teorema A) |
| P11 | Lo que sí vale de `h₁ ≥ m/2` en spread 2: casos `δ ≤ 1` (E2/T3) y su complemento; y la observación de la coordinadora sólo necesita `h₁ ≥ (L ln m)^{1/γ}·ω(1)`, no `m/2` | **Probado** (reformulación) / **Abierto** (la forma débil) |

**Lo que no se obtuvo:** ninguna cota de forma (a) (`F ≥ c·log m·ω(1)` en spread ≤ 1) ni de forma (c)
(Q); ninguna clase **sin** homogéneos polinomiales con `F ≥ m^γ` probado; ni la partición
`V = S₁ ⊔ S₂` en spread 2 sin hipótesis sobre `δ`. La §6 nombra la obstrucción exacta.

---

## 1. AKS: los enunciados exactos (textuales del PDF)

Alon, Krivelevich, Sudakov, *Large nearly regular induced subgraphs*, arXiv:0710.2106v2.
Notación de AKS (p. 1): «`Δ(G)`, `δ(G)` and `d(G) = 2|E|/|V|` denote its maximum degree, minimum degree
and average degree». **Definition 1 (p. 1):** «A graph `G` is *c-nearly regular* if `Δ(G) ≤ c·δ(G)`.»
`f(G,c) = max{|U| : G[U] is a c-nearly regular graph}`; (p. 2) `f(n,c) = min{f(G,c) : |V(G)| = n}`.

- **Theorem 1.2 (p. 2).** «Let `ε > 0` be a small real, and let `p` satisfy `0 < p < 1`. Then, for every
  sufficiently large `n`, any graph `G = (V,E)` on `n` vertices with density at least `p` contains an
  induced `(1+ε)`-nearly regular subgraph on at least `0.5 (ε/6)^{(144/ε²) ln(1/p)} · n` vertices.»
- **Theorem 1.3 (p. 2).** «Let `ε > 0` be a sufficiently small constant. Then
  `f(n, 1+ε) ≥ n^{ε²/(250 ln(1/ε))}`, for all sufficiently large `n`.»
- **Theorem 1.4 (p. 2).** «`f(n,1) ≤ O(n^{1/2} log^{3/4} n)`.»
- **Proposition 1.5 (p. 2).** «For every constant `K ≥ 2`, `f(n,K) ≤ 7K n/log n`.» Construcción
  (§3.2, p. 11): «`n = (s+1)2^s` … partition it into `s+1` disjoint equally sized subsets
  `V₀,…,V_s`, `|V_i| = 2^s` … For `i = 0,…,s` the set `V_i` spans `2^{s−i}` disjoint cliques of size
  `2^i` each.»
- **Proposition 2.1 (p. 3).** «Let `K > 1, α < 1/2` be constants. Then every graph `G = (V,E)` on
  `|V| = n` vertices with `Δ(G) ≤ K d(G)` contains an induced `(K/α)`-nearly regular subgraph `G*` with
  at least `((1−2α)/(K−2α)) n` vertices and at least `((K−2Kα)/(2K−4α)) nd` edges.» Prueba: «delete
  repeatedly vertices of degree less than `αd` till there are none left».
- **Remark 1 (p. 4).** «It is instructive to observe that the above argument breaks down completely for
  `α ≥ 1/2`. Therefore, when estimating `f(n,c)` from below for small `c`, in particular for `c < 2`,
  we will adapt a different strategy.»
- **Proposition 2.2 (p. 4).** «Let `K > 1` be a constant. Every graph `G = (V,E)` on `|V| = |V(G)| = n`
  vertices contains an induced subgraph `G*` on at least `n^{1+log₂(1−1/K)}` vertices, for which
  `Δ(G*) ≤ K d(G*)`.» Seguido de: «For large `K` the above estimate behaves like `n^{1−Θ(1/K)}`.»
  Prueba (p. 4; **el PDF la encabeza por error «Proof of Proposition 2.1»**): «Set `G₀ = G`,
  `k* = log₂ n`. For `i = 0,…,k*` repeat the following loop. … If `Δ_i ≤ K d_i`, abort the loop.
  Otherwise delete repeatedly vertices of degree at least `K d_i/2` from `G_i` till there are none left.
  … at iteration `i` we delete at most `|E(G_i)|/(K d_i/2) = n_i/K` vertices, and thus
  `n_{i+1} ≥ (1−1/K) n_i`. … we have `Δ_{i+1} ≤ K d_i/2` and `d_i ≤ Δ_i/K`, implying
  `Δ_{i+1} ≤ Δ_i/2`.» La p. 4 dice que la prueba «resembles that of one of the results in [4]»
  ([4] = Erdős–Simonovits 1970, p. 14).
- **Lemma 2.3 (p. 5)** (incremento de densidad) y **Lemma 2.5 (p. 6)**: «`G` contains an induced subgraph
  `G*` on at least `(1 − ε − 2√ε)n > n/2` vertices with maximum degree `Δ(G*) ≤ (1+3√ε)pn` and
  minimum degree `δ(G*) ≥ (1−2√ε)np`. In particular, `G*` is c-nearly regular for `c = (1+6√ε)`.»
- **Remark 2 (p. 8).** «Every graph on `n` vertices contains either an independent set of size at least
  `n^{ε²/(250 ln(1/ε))}`, or a `(1+ε)`-nearly regular induced subgraph on at least `0.5 n^{1/3}`
  vertices.»
- **§4 Open Problems (pp. 11–12).** «The most intriguing open problem is that of obtaining a better
  estimate for `f(n,1)`. In particular, the conjecture of Erdős, Fajtlowicz and Staton that
  `f(n,1)/ln n` tends to infinity as `n` tends to infinity remains open. The values of `f(n,1)` for
  `n ≤ 17` have been determined by the authors of [5] and by McKay …» (p. 11). «Our upper and lower
  bounds for `f(n,c)` for `c > 1` are also rather far from each other, and it will be nice to understand
  the behavior of this function better.» (p. 12). El resto de §4 (Thm 4.1, pp. 12–14) es la variante
  **no inducida** `g(n,m,c)` por el método de Pyber; no se usa acá.

Coincide con el registro de G3 §1.2 (que no tenía Prop 2.2 textual ni la errata del encabezado).

---

## 2. Qué da la técnica de AKS en la coordenada aditiva (spread)

### P1 — Unilateral contra bilateral (Probado)

**Enunciado.** (i) [AKS Prop 2.2, reescrita] Para todo `K > 1`, en todo grafo hay un paso de borrado
que reduce `Δ` a la mitad conservando una fracción `≥ 1 − 1/K` de los vértices, salvo que ya valga
`Δ ≤ K·d`. (ii) Para el spread no existe ninguna constante universal `ρ > ½` tal que todo host grande
de spread `s > 1` tenga un inducido con `≥ ρ|H|` vértices y spread `≤ s/2`.

*Prueba.* (i) es la cuenta de AKS p. 4 citada arriba: los vértices de grado `≥ K d_i/2` son a lo sumo
`n_i/K` por Markov sobre los grados (que son `≥ 0`), y tras borrarlos todo grado es `< K d_i/2 ≤ Δ_i/2`
porque borrar vértices **nunca sube** un grado. (ii) es el Lema R de `factory_2026-11-11/A` §2 (gate
A2, literal G1): `H_r(G)` tiene retención `≤ ½ + 1/(2r) − 1/(2rn)` en todo halving, uniforme en `G`;
con `r > 1/(2ρ − 1)` no hay paso `ρ`. ∎

**Lectura.** Los dos argumentos de AKS usan **monotonía unilateral**. Borrar vértices sólo baja grados.
Eso basta para acotar `Δ` (Prop 2.2) y para subir `δ` pelando por debajo de un umbral (Prop 2.1). Bajar
el spread pide las dos cosas a la vez: borrar los altos baja los grados de los bajos y el spread puede
**subir** desde abajo. AKS esquiva esto porque su coordenada es el cociente `Δ/δ`, y el pelado de
Prop 2.1 cuesta sólo un factor constante mientras `α < ½`. En spread aditivo `≤ 1` con grado `d` se pide
`α = d/(d+1) → 1`. Ahí está Remark 1, y P2 lo muestra con testigo.

**Consecuencia cuantitativa.** Si la iteración de AKS se hace con halvings **bilaterales** de retención
`ρ`, quedan `≥ m·ρ^{log₂ s} = m·s^{log₂ ρ}` vértices al llegar a spread ≤ 1. Desde `s ≤ m` eso es
`m^{1+log₂ρ} = m^{log₂(2ρ)}`, el exponente `a` de C3 §3 con `θ = ½`. Con `ρ = 1 − 1/K` (el de AKS) sería
`n^{1+log₂(1−1/K)}`, exactamente el de Prop 2.2. **La diferencia entre AKS y #82 es que la retención
unilateral es `1 − 1/K` gratis y la bilateral es `½ + ε` con `ε` el problema entero.** Por (ii), ningún
`ε` constante es universal.

### P2 — El pelado de Prop 2.1 con `α ≥ ½` (Probado; testigo de Remark 1)

**Enunciado.** Para todo `α > ½·n/(n−1)` y todo árbol `T` de orden `n`, el pelado «borrar
repetidamente los vértices de grado `< α·d(T)`» vacía `T`. Y `Δ(T) ≤ K·d(T)` vale con `K = Δ(T)/d(T)`,
acotado para caminos (`K → 1`).

*Prueba.* `d(T) = 2(n−1)/n`, así que `α d(T) > 1` y toda hoja (grado `≤ 1`) se borra. Todo bosque no vacío
tiene un vértice de grado `≤ 1`, así que el pelado sigue hasta vaciar. ∎

Para spread ≤ 1 el pelado tendría que usar `α = d/(d+1)`. El camino `P_n` (`d ≈ 2`, spread 1) muestra que
pelar «hasta que el mínimo sea casi el máximo» puede no dejar nada, aunque `P_n` ya tenga spread 1 y
`F(P_n) ≥ ⌈n/2⌉`. El problema no es encontrar el inducido sino que el **certificado por pelado** no existe.

---

## 3. Formas (a) y (c): qué son exactamente

Notación: `F` = mayor inducido regular; `f(n) = f(n,1)`; `hom` = mayor clique o independiente;
`spr = Δ − δ`. **Q** (ficha): los hosts de spread ≤ 1 tienen `F ≥ m^γ`. **(Q-cl)** (C §1, gate A2):
para cada `L` hay `m_L` tal que ningún host de spread ≤ 1 y orden `≥ m_L` tiene `F ≤ L ln m`. La forma
(a) de la ficha es (Q-cl).

### P3 — El endgame en ventana multiplicativa es EFS polinomial (Probado)

**Definiciones.** `Q_mult(γ,ε)`: existe `m₀` tal que todo `H` con `|H| ≥ m₀` y `Δ(H) ≤ (1+ε)δ(H)` cumple
`F(H) ≥ |H|^γ`. `PEFS(γ)`: existe `c > 0` con `f(n,1) ≥ c·n^γ` para todo `n`.

**Enunciado.** (i) `PEFS(γ) ⟹ Q_mult(γ',ε)` para todo `ε > 0` y todo `γ' < γ`.
(ii) Si `ε` es suficientemente chico para AKS Thm 1.2, `Q_mult(γ,ε) ⟹ PEFS(γ)`, con
`c = c(ε)^γ` y `c(ε) = 0,5(ε/6)^{(144/ε²) ln 2}` (para `n` grande; los `n` chicos se absorben en `c`).
(iii) Para todo `ε` chico, `Q_mult(γ,ε)` es **falso si `γ > ½`**.

*Prueba.* (i) `F(H) ≥ f(|H|,1) ≥ c|H|^γ ≥ |H|^{γ'}` para `|H|` grande. (ii) Dado `G` de orden `n`,
`e(G) + e(Ḡ) = C(n,2)`, así que `G` o `Ḡ` tiene densidad `≥ ½`; llamémoslo `G'`. Como el complemento de
un regular es regular, `F(G) = F(Ḡ) = F(G')`. AKS Thm 1.2 con `p = ½` (p. 2) da `Y ⊆ V` con `G'[Y]`
`(1+ε)`-nearly regular y `|Y| ≥ c(ε)n`; para `n` grande `|Y| ≥ m₀`, y `Q_mult` da
`F(G) ≥ F(G'[Y]) ≥ |Y|^γ ≥ c(ε)^γ n^γ`. (iii) Por (ii) daría `f(n,1) ≥ c·n^γ`, contra AKS Thm 1.4 (p. 2),
`f(n,1) = O(n^{1/2} log^{3/4} n)`. ∎

**Variante aditiva lineal.** `Q_lin(γ,η)`: todo `H` grande con `spr(H) ≤ η|H|` tiene `F ≥ |H|^γ`. Un host
`(1+ε)`-nearly regular tiene `spr ≤ εδ < ε|H|`, así que `Q_lin(γ,ε) ⟹ Q_mult(γ,ε) ⟹ PEFS(γ)`, y
`PEFS(γ) ⟹ Q_lin(γ',η)` trivialmente. **Q_lin(γ,η) con `η > 0` fijo ⟺ EFS polinomial.** Es la
traducción AKS-ad-1 de G3 §1.3, llevada a equivalencia.

### P4 — #82 es el endgame a spread lineal (Probado)

**Enunciado.** Para todo `η > 0` suficientemente chico son equivalentes: (a) #82; (b) para cada `L`
existe `m_L` tal que ningún `H` con `|H| ≥ m_L` y `spr(H) ≤ η|H|` tiene `F(H) ≤ L ln|H|`.

*Prueba.* (a)⟹(b): `F(H) ≥ f(|H|) > L ln|H|` para `|H|` grande. (b)⟹(a): como en P3(ii), `Y` con
`|Y| ≥ c(η)n` y `spr(G'[Y]) ≤ η|Y|`. Para `n` grande, (b) da `F(G) ≥ F(G'[Y]) > L ln|Y| ≥ L(ln n − ln(1/c(η)))`,
y como `L` es arbitrario, `f(n)/ln n → ∞`. ∎

**Procedencia.** Es el «Paso de host» de `consolidacion_RAM_2026-08-08.md` §1 (AKS Thm 1.2 con `p = ½` y
complemento), allá usado como preprocesado y acá enunciado como equivalencia. No es nuevo como técnica.

### P5 — Dónde vive Q (Reducción)

Entre P4 y Q (Q-cl en spread ≤ 1) la única diferencia es la escala del spread: `η m` contra `1`. La
cadena de C3 §3 / Teorema U de C (gate A2) va de una a otra con `log₂(η m)` halvings. Con retención
`(1+ε_L)/2`, `sup L·ε_L = ∞` y (Q-cl) al final, sale #82. Visto desde AKS:

- Arriba (spread `≥ η m`), AKS Thm 1.2 da un paso de **retención constante** `c(η)` que lleva el spread a
  `ε|Y|` con `ε` arbitrario (G3 §1.5, «A1′ en spread lineal»). Ese tramo es gratis.
- En el medio (`√(m ln m) ≪ s ≪ ηm`), E §4 (C3) da retención `½ − o(1)` gratis. El `+ε` es P_L.
- Abajo (`s ≤ √(m ln m)`) no hay herramienta: el muestreo deja de concentrar y la retención ½ deja de ser
  gratis (P9).
- En spread ≤ 1, Q.

**Q no es implicado por nada de AKS.** P3 dice que la forma polinomial **multiplicativa** del endgame es
EFS polinomial. La forma aditiva de Q (spread ≤ 1, `F ≥ m^γ`) es más débil (pide menos hosts) y no se
deduce de AKS. Ni Thm 1.2 ni Thm 1.3 producen spread aditivo acotado: dan `spr ≤ ε·δ`, y con `ε = 1/δ`
sus exponentes (`(144/ε²)ln(1/p)` en Thm 1.2; `ε²/(250 ln(1/ε))` en Thm 1.3) se degeneran.

---

## 4. Forma (b): clases donde `F ≥ m^γ` sí se prueba

### P6 — Grafos sin estrellas inducidas y grafos de líneas (Probado; elemental)

**Enunciado.** (i) Si `H` no tiene `K_{1,t}` inducido (`t ≥ 2`), entonces `F(H) ≥ m^{1/t} − t`.
(ii) Si `H = L(G)` es un grafo de líneas con `m` vértices, entonces `F(H) ≥ √m − ½`.
No hace falta ninguna hipótesis de spread.

*Prueba.* (i) Sea `ω = ω(H)`. Para todo `v`, `N(v)` no tiene independiente de tamaño `t` (sería un
`K_{1,t}` inducido con centro `v`) ni clique de tamaño `ω` (con `v` daría `ω+1`). Por Erdős–Szekeres,
`|N(v)| < R(ω,t) ≤ C(ω+t−2, t−1) ≤ (ω+t)^{t−1}`. Turán: `α ≥ m/(Δ+1) ≥ m/(ω+t)^{t−1}`. Cliques e
independientes son regulares, así que `F ≥ max(ω, α)`. Si `ω + t ≥ m^{1/t}`, entonces `F ≥ m^{1/t} − t`.
Si no, `α > m/m^{(t−1)/t} = m^{1/t}`. (ii) Los vértices de `H` son las aristas de `G`. La estrella del
vértice de grado máximo es una clique de tamaño `Δ(G)`. Un matching de `G` es un independiente de `H`,
y por Vizing `ν(G) ≥ m/χ'(G) ≥ m/(Δ(G)+1)`. Luego `F ≥ max(x, m/(x+1))` con `x = Δ(G)`, y el mínimo en
`x` es `≥ (√(4m+1) − 1)/2 ≥ √m − ½`. ∎

Son casos triviales de la propiedad de Erdős–Hajnal (homogéneos polinomiales ⟹ `F` polinomial). Los
grafos sin garra aparecen en el repo sólo como clase de la conjetura de Scott (O1 §1); esta cota no
estaba escrita, y no se reclama novedad.

### P7 — `R ∪ M` con `R` unión de cliques (Probado)

**Enunciado.** Sea `R` la unión disjunta de `k` cliques `K_{d+1}` (`d ≥ 1`, `m = k(d+1)`) y `M` un
matching de aristas que no están en `R` (así que cada arista de `M` une dos cliques distintas). Entonces
`H = R ∪ M` tiene spread ≤ 1 y `F(H) ≥ ⌊(d+1)/2⌋·k ≥ m/3`.

*Prueba.* Multigrafo auxiliar `Γ`: un vértice por clique y una arista por cada arista de `M` (sin
lazos). Todo multigrafo admite una orientación con `|in − out| ≤ 1` en cada vértice (Euler, tras emparejar
los vértices de grado impar con un vértice auxiliar). Orientada así, la clique `j` con `w_j` vértices
cubiertos por `M` recibe `≥ ⌊w_j/2⌋` aristas entrantes. Sea `S_j` = sus `d+1−w_j` vértices no cubiertos
más las cabezas de sus aristas entrantes: `|S_j| ≥ d+1−w_j+⌊w_j/2⌋ ≥ ⌊(d+1)/2⌋`. Una arista de `M` tiene
en `⋃S_j` a lo sumo su cabeza (la cola pertenece a otra clique, es cubierta y no es cabeza de esa
arista). Tomar exactamente `t = ⌊(d+1)/2⌋` vértices de cada `S_j`: `H[S] = R[S]` es la unión de `k`
cliques `K_t`, que es regular. Para `d ≥ 1`, `t/(d+1) ≥ 1/3`. ∎

Es el caso «cluster» de la clase `R ∪ M` de la ficha. No es profundo: `hom ≥ max(d+1, k) ≥ √m` ya da `F`
polinomial. Sirve como control de que la clase `R ∪ M` sólo es interesante con `R` Ramsey.

### P8 — La obstrucción para (b) (Probado como enunciado)

**Enunciado.** Si `𝒦` es una clase hereditaria de hosts de spread ≤ 1 con `hom(H) ≥ |H|^c` para todo
`H ∈ 𝒦`, entonces `F ≥ m^c` en `𝒦` sin usar el spread. Luego una forma (b) que no sea un corolario de
Erdős–Hajnal tiene que valer en una clase con miembros de `hom = O(log m)`. En esa clase la única cota
inferior conocida de `F` es `hom ≥ ½ log₂ m` (Ramsey), y (a) pide ganarle por un factor `ω(1)`.

*Prueba.* `F ≥ hom`. ∎

**Candidata que la ficha propone, `R ∪ M` con `R` regular arbitrario.** Si `S` no contiene ninguna arista
de `M`, entonces `H[S] = R[S]`, así que `F(R∪M) ≥ max{|S| : S M-independiente, R[S] regular}`. Con `R`
un regular de Ramsey, esa cantidad es el problema de `F` sobre una familia de inducidos de un regular,
sin estructura visible. **Hueco nombrado (H-b):** acotar por abajo
`max{|S| : S ⊆ V ∖ (una punta por arista de M), R[S] regular}` para `R` regular con `hom(R) = O(log m)`.
No veo cómo hacerlo sin resolver Q en la misma clase.

---

## 5. Secundario: `h₁ ≥ m/2` en spread 2

### P9 — Falso asintóticamente, condicional a (LOC)

> **P9 (corregido 13/11 y 10/12, Camino A).** Si `𝐝` tiene spread 2, cada valor extremo en `≥ θm`
> vértices y `q ∈ [q₀,1−q₀]`, el grafo uniforme cumple `h₁ ≤ m^{2/3+o(1)}` w.h.p. *Probado módulo gate
> de un agente* (gate G del 10/12, `documentos/objetivo_2026-11-13/G/INFORME.md`): Corolario A-h₁ de
> `documentos/objetivo_2026-11-13/A/INFORME.md`, **con el arreglo G-A1** (A7 sobre ventanas de grados
> en vez de sumar sobre los patrones σ). Ya no es condicional a (LOC): A5–A7 cubren todo
> `k ∈ [m^{2/3+δ}, m]` (grave G1 de GA). El balance es necesario (testigo B1 de GA). El texto de abajo
> es el original.

**(LOC) — hipótesis nombrada.** Sea `𝐝` una secuencia de grados en `{d, d+1, d+2}` (o `{d, d+1}`) con
`d ∈ [m/3, 2m/3]`, `G` uniforme con secuencia `𝐝`, y `k ≤ m^{0,85}`. Para todo `S` fijo con `|S| = k`:

    P( spr(G[S]) ≤ 1 ) ≤ exp( −(¼ − o(1))·k·ln k ).

*Por qué es plausible.* En `G(k, ½)` la probabilidad de que todos los grados caigan en una ventana de
ancho 2 es `exp(−(½ − o(1)) k ln k)`. Es la cuenta de AKS Lema 3.2 (p. 9), exposición secuencial más
anticoncentración (Prop 3.1), que da `n(c₁/k)^{k/2}` para «regular» en `G(n,p̄)` con aristas
independientes; pedir ventana de ancho 2 en vez de 1 sólo cambia `c₁`. (LOC) pide la mitad de ese
exponente en el modelo de grados prescritos. McKay 2011, Thm 7 (arXiv:1002.3018, citado textual en
`vara_rutaA_mckay_2026-08-27.md` §1ter), da la probabilidad de un subgrafo inducido prescrito como
`λ^X(1−λ)^{C(k,2)−X}·exp(O(k²/n) + …)`, **pero sólo para `k = O(n^{1/2+ε})`** con `ε = ε(a,b)` chico.
(LOC) se necesita hasta `k ≈ m^{4/5+δ}` (o `m^{2/3+δ}` en su forma fuerte): **ese es el hueco**, fuera
del rango de Thm 7.

**Enunciado.** Bajo (LOC), con probabilidad `1 − o(1)` el host `G` (spread ≤ 2, no sustitución) cumple
`h₁(G) ≤ m^{4/5+o(1)}`; bajo la forma fuerte de (LOC) (exponente `½` en vez de `¼`), `h₁(G) ≤ m^{2/3+o(1)}`. En particular, «todo host de spread 2 tiene `h₁ ≥ m/2`» es falso para `m` grande.

*Prueba (módulo LOC).* Primer momento: `E #{S : |S| = k, spr(G[S]) ≤ 1} ≤ C(m,k)·e^{−(¼−o(1))k ln k}
≤ exp(k ln(em/k) − (¼−o(1)) k ln k)`. Con `k = m^{β}`: `ln(em/k) = (1−β)ln m + 1` y `¼ k ln k = (β/4) k ln m`.
El exponente es negativo si `1 − β < β/4`, o sea `β > 4/5`. Con el exponente `½` de `G(k,½)` (en lugar de
`¼`) el umbral es `β > 2/3`. Con (LOC) como está escrito, `h₁ ≤ m^{4/5+o(1)}`, siempre que el rango
de (LOC) cubra `k = m^{4/5+o(1)}`; con la forma fuerte de exponente `½`, `m^{2/3+o(1)}`, y alcanza el
rango `k ≤ m^{0,7}`. ∎

**Consistencia con lo medido.** T midió `h₁ ≥ ⌊n/2⌋+1` exacto hasta `n = 11` y testigos hasta 24. E §4
(C3) ya decía que «un casi-regular aleatorio de spread 2 no tiene inducidos de spread ≤ 1 de tamaño
lineal», sin prueba. A `m ≤ 28` el primer momento no muerde: con `k = m/2`,
`C(m,m/2) ≈ 2^m` contra `e^{−¼(m/2)ln(m/2)}`, que cruza recién cuando `(1/8)ln(m/2) > ln 2`, es decir
`m ≳ 2e^{8 ln 2} ≈ 512` (con constantes `O(k)` que pueden correrlo). **Trampa del `m` chico, octava
vez:** la medición `n ≤ 28` está por debajo del cruce estimado.

### P10 — Consecuencia para el frente G (Condicional)

> **P10 (corregido 10/12).** El uniforme con secuencia en `{d, d+1}` (o de spread ≤ 2, no constante,
> densidad constante) tiene `F ≤ m^{2/3+o(1)}` w.h.p. *Probado módulo gate de un agente* (Teorema A,
> gate G del 10/12: 0 bloqueantes, 0 graves). El texto de abajo es el original.

Bajo (LOC) (o su versión con ventana de ancho 1 para «regular»), un grafo uniforme con secuencia de
grados en `{d, d+1}` (mitad y mitad, `d ≈ m/2`) tiene `F ≤ h₀ ≤ m^{4/5+o(1)}` con probabilidad
`1 − o(1)`. Es una familia de spread 1, no sustitución, con `F` sublineal: el primer hito de G. Falta
(LOC) para que sea teorema. El frente G puede usarlo como **predicción a contrastar** con CP-SAT.
No sirve contra TC-2 ni contra Q: esos hosts tienen `F` polinomial (se espera `F ≈ m^{2/3}` como en KSW
para `G(n,½)`), así que están fuera de toda clase `F ≤ L ln m`.

### P11 — Lo que queda de la observación de la coordinadora (Probado / Abierto)

La ficha dice: «bajo Q, la clase de hipótesis de TC-2 es vacía para `m` grande en cuanto `h₁ ≥ m/2`».
Lo que la cuenta necesita en realidad es menos:

**Enunciado (Probado).** Si vale Q con exponente `γ`, entonces todo host `H` de spread 2 cumple
`F(H) ≥ c·h₁(H)^γ` (constante `c > 0` de Q; corregido el 13/11 por el gate GA, M3). Luego la clase de TC-2 (`F ≤ L ln m`) es vacía en el orden `m` en cuanto
`h₁ > (L ln m)^{1/γ}` para todos los hosts de spread 2 de ese orden.
*Prueba.* El `S` óptimo de `h₁` induce un host de spread ≤ 1 de orden `h₁`, y `F(H) ≥ F(H[S]) ≥ h₁^γ`. ∎

**Abierto (forma débil, la que importa).** ¿Todo host de spread 2 tiene `h₁ ≥ (ln m)^{ω(1)}`? Lo único
probado es `h₁ ≥ hom ≥ ½ log₂ m`. P9 dice que `m/2` es demasiado pedir; `m^{c}` es compatible con todo
lo conocido. Bajo Q esta forma débil vaciaría TC-2. **Es un paso de halving `2 → 1` con retención
polinomial** (`ρ = m^{−(1−c)}`, `a < 0` en el sentido de C3): no es P_L, pero tampoco sale de nada
escrito.

**La partición `V = S₁ ⊔ S₂` (spread ≤ 1 en las dos partes).** Probada sólo cuando `Δ ≤ 2D+1` con
`D = 1`, es decir `δ ≤ 1` (o `m−1−Δ ≤ 1` por complemento): es E2/T3 (Lovász 1966). P9 dice que, bajo
(LOC), la partición **falla** en hosts aleatorios de spread 2 grandes, porque una de las dos partes
tendría `≥ m/2` vértices. Para `m ≤ 11` está medida sin excepción (T §0.7). Las herramientas de
partición conocidas no la dan: Lovász acota `Δ` de las partes, Stiebitz acota `δ`, Gallai controla la
paridad; ninguna controla las dos puntas a la vez. Es el mismo fenómeno unilateral/bilateral de P1.

---

## 6. La obstrucción exacta, en una línea por forma

- **(a) = (Q-cl).** Pide ganarle a Ramsey por `ω(1)` en hosts de spread ≤ 1. Por P8 basta mirar
  hosts con `hom = O(log m)`, y por Turán más complemento (`F ≥ m/(min(Δ, m−1−δ)+1)`) hosts con
  `min(d, m−d) ≥ m/(L ln m)`. No hay técnica: AKS trabaja en ventana multiplicativa y P3 muestra que su
  endgame polinomial es EFS polinomial. **Equivale a** la pieza Q de la cadena; no es #82 (no se conoce
  Q ⟹ #82 sin P_L/EST_σ; C, Teorema U).
- **(b).** En clases Erdős–Hajnal es trivial (P6, P7). Fuera de ellas es el hueco (H-b) de P8.
- **(c) = Q con `γ`.** Implica (a). Su versión con ventana `η m` (o multiplicativa) **equivale a EFS
  polinomial** (P3), y por Thm 1.4 sólo puede valer con `γ ≤ ½`. Q en spread ≤ 1 es la versión más
  débil de esa familia.
- **El hilo que une P4 con Q** es la cadena de halvings bilaterales. La técnica de AKS es la versión
  unilateral de esa cadena y por eso no cruza: P1.

## 7. Qué haría el turno siguiente

1. Atacar (LOC) en el rango `n^{1/2+ε} ≤ k ≤ n^{2/3+δ}`. Por switching sobre el modelo de grados
   prescritos (la Ruta B del repo, `vara_sw2_probado_2026-08-27.md`), o aceptando un exponente menor
   (`¼` alcanza para `m^{4/5}`). Con eso, P9 y P10 pasan a Probado y G tiene una familia probada.
   Rango: con exponente `¼`, (LOC) se usa en `k = m^{4/5+o(1)}` (por eso está escrito con
   `k ≤ m^{0,85}`); la forma fuerte, de exponente `½`, sólo hace falta hasta `k ≤ m^{0,7}`.
2. Medir, en la VM, `h₁` de grafos aleatorios con secuencia `{d, d+1, d+2}` a `m = 64..512` contra la
   predicción `m^{4/5}` o `m^{2/3}` y el cruce `m ≈ 512` de P9. Eso es del frente S/G, no de P.
3. La forma débil de P11 (`h₁ ≥ (ln m)^{ω(1)}` en spread 2) como blanco de prueba más chico que Q. Bajo
   Q vacía TC-2.
4. Gate de P3, P4, P6, P7, P11 (cortos) con instrumento propio.
