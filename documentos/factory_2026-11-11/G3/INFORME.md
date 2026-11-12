# Frente G3 — bibliografía: inducidos casi regulares, halving de spread, reformulaciones de #82, cografos

**Frente G3 · claude (claude-fable-5-2) · 2026-11-11 · bibliografía · SIN GATE.**
Esto **no es una afirmación de novedad**: es el registro de una búsqueda, con el nivel de lectura de
cada fuente. «No encontrado» significa «no apareció con las búsquedas listadas en §6», nada más.
Sin cómputo. Las cuentas de §1.3–§1.5 son de este frente, de una sesión, sin revisión independiente.

Niveles de lectura usados:
- **[T]** leído textual en el PDF de la fuente, en esta sesión.
- **[R]** leído a través del resumen que devuelve la herramienta de fetch sobre la página (ar5iv, abs
  de arXiv, páginas web). Es más débil que [T]: no vi el texto crudo.
- **[A]** sólo abstract o snippet de buscador.
- **[S]** fuente secundaria que cita el enunciado.
- **[M]** recuerdo, no abierto en esta sesión.
- **[repo]** ya leído y registrado en el repo (se indica el archivo).
- **[X]** no se pudo abrir.

## 0. Aviso previo: el candidato COLAPSO (A1) ya está refutado dentro de la factory

El encargo pide decidir si A1 de E es conocido. `B2/INFORME.md` (misma fecha, sin gate) lo declara
**refutado** para toda constante `C` (testigo T4, grafón de 4 partes; extensión por anclas) y deja en
pie la forma débil **A1′ (CAÍDA DE Ψ)**: existen `μ₀ > 0`, `κ < 1` absolutos tales que todo host con
`s ≫ √(m ln m)` tiene `Y`, `|Y| ≥ μ₀m`, `Ψ(Y) ≤ κ·Ψ(V)` (`Ψ = spr/|·|`). La bibliografía se evalúa
entonces contra tres objetos: A1 (refutado), A1′ (abierto) y la consecuencia «inducido polinomial con
spread `O(√(m log m))`», que se sigue de A1′ igual que de A1 (§1.4).

## 1. Pregunta 1 — inducidos casi regulares grandes

### 1.1 Qué estaba ya leído en el repo

| Fuente | Dónde | Qué quedó registrado |
|---|---|---|
| AKS 2008 (arXiv:0710.2106) | `barrido_prioridad_2026-08-20.md` §2; `nota_bootstrap_y_barreras_EN.md`; `consolidacion_RAM_2026-08-08.md` | Def., Prop 1.1, Thm 1.2, 1.3, 1.4, textual. **No** registraba Prop 1.5, Prop 2.2, Lema 2.5 ni Remark 2 |
| KSW (arXiv:0808.2023) | `barrido_prioridad`, O1 §6 | `n^{2/3}` en `G(n,½)` |
| CGMS 2023; Dyson–McKay arXiv:2604.08215 v3 | O1 §1.2, §5ter-C | enunciados textuales de DM v3 |
| Caro–Yuster arXiv:1811.07221; Liu–Zeng arXiv:2609.01681; Long–Ploscaru arXiv:2204.05932 | `equipo_2026-10-07/O1_literatura_rutas.md` §1.6 | leídos |
| Caro–Shapira–Yuster (`β(n)`), vía comentario de Hunter | O1 §1.1 | sólo la mención del foro |
| KSSS arXiv:2208.02874; Bukh–Sudakov; Kwan–Sudakov | O1 §5quinquies, `GATE3_cerrado` | leídos |
| APS 2001, CPST, survey de Chudnovsky | `F1_gate_ancho_modular.md`, PDFs en `codigo/equipo_2026-10-07/F1_lit/` | leídos |
| erdosproblems.com/82 y foro | O1 §1.1 (leído el 07/10: 24 comentarios, 0 proof claims) | leído |

Sin entradas en `documentos/` ni `historia/`: Kostochka, Balister, Stiebitz, Ban–Linial, Ji–Ma–Yan–Yu.
«Lovász» aparece sólo en `E`, `E2` (T3) y notas de grafones; «Shapira» y «Tomon» sólo en O1.

### 1.2 AKS 2008, enunciados exactos **[T]** (arXiv:0710.2106v2, 25/02/2008, 14 pp., leído completo)

Alon, Krivelevich, Sudakov, *Large nearly regular induced subgraphs*, SIAM J. Discrete Math. 22 (2008)
1325–1337 (datos de revista: [repo]).

- **Def. 1 (p. 1).** `G` es `c`-nearly regular si `Δ(G) ≤ c·δ(G)`. `f(G,c) = max{|U| : G[U]` es
  `c`-nearly regular`}`, `f(n,c) = min{f(G,c) : |V(G)| = n}`.
- **Prop 1.1 (p. 2).** Existe `b` absoluta tal que para `K ≥ 2,1`: `f(n,K) ≥ n^{1−b/K}`.
- **Thm 1.2 (p. 2).** `ε > 0` chico, `0 < p < 1`; para `n` grande, todo grafo de `n` vértices y densidad
  `≥ p` contiene un inducido `(1+ε)`-nearly regular con al menos `0,5·(ε/6)^{(144/ε²)·ln(1/p)}·n` vértices.
- **Thm 1.3 (p. 2).** Para `ε > 0` suficientemente chico y `n` grande, `f(n,1+ε) ≥ n^{ε²/(250 ln(1/ε))}`.
- **Thm 1.4 (p. 2).** `f(n,1) ≤ O(n^{1/2} log^{3/4} n)`. (Bollobás: `c(ε)n^{1/2+ε}`.)
- **Prop 1.5 (p. 2).** Para toda constante `K ≥ 2`: `f(n,K) ≤ 7K·n/log n`. (Construcción, §3.2: `s+1`
  bloques, el `i`-ésimo unión de `2^{s−i}` cliques de tamaño `2^i`.)
- **Prop 2.1 (p. 3).** `K > 1`, `α < ½`: si `Δ(G) ≤ K·d(G)` (grado medio), hay un inducido
  `(K/α)`-nearly regular con `≥ ((1−2α)/(K−2α))·n` vértices. **Remark 1:** el argumento «breaks down
  completely for `α ≥ ½`», por eso para `c < 2` usan otra estrategia.
- **Prop 2.2 (p. 4).** `K > 1`: todo grafo de `n` vértices contiene un inducido `G*` con
  `≥ n^{1+log₂(1−1/K)}` vértices y `Δ(G*) ≤ K·d(G*)`. Prueba: lazo de `log₂ n` iteraciones; en cada
  una, si `Δ_i > K d_i`, se borran los vértices de grado `≥ K d_i/2` (a lo sumo `n_i/K`), de modo que
  `n_{i+1} ≥ (1−1/K)n_i` y `Δ_{i+1} ≤ Δ_i/2`. Dicen que la prueba «resembles» una de Erdős–Simonovits
  1970 (su ref. [4]).
- **Lema 2.3 (p. 5).** Incremento de densidad: hay un inducido `G'` de densidad `p' ≥ p` con
  `n' ≥ ε^{(2/ε)ln(1/p)}·n` vértices donde todo conjunto de `t ≥ εn'` vértices tiene a lo sumo
  `C(t,2)·p'(1+ε)` aristas.
- **Lema 2.5 (p. 6).** Si `p ≥ n^{−a}` y vale esa condición (1), `G` contiene un inducido con
  `≥ (1−ε−2√ε)n > n/2` vértices, `Δ ≤ (1+3√ε)pn`, `δ ≥ (1−2√ε)np`; es `(1+6√ε)`-nearly regular.
- **Remark 2 (p. 8).** Lo probado de hecho: todo grafo tiene un independiente de tamaño
  `≥ n^{ε²/(250 ln(1/ε))}` **o** un inducido `(1+ε)`-nearly regular con `≥ 0,5·n^{1/3}` vértices.
- **§4 Open Problems (p. 11–12).** La conjetura EFS «remains open»; «Our upper and lower bounds for
  `f(n,c)` for `c > 1` are also rather far from each other». El resto de §4 es la variante **no
  inducida** `g(n,m,c)` (Thm 4.1: 5-nearly regular con `≥ d²/2^{12}` aristas, método de Pyber).

**Lo que AKS NO dice [T]:** en las 14 páginas no aparece ningún enunciado sobre la diferencia aditiva
`Δ − δ`, ni sobre submuestreo aleatorio de un inducido, ni una iteración hacia regular exacto. La única
coordenada es el cociente `Δ/δ`. Los buscadores devolvieron dos veces «`log^{1/4}`» para Thm 1.4
(resumen de la página de West y un snippet): es un error de transcripción; el PDF dice `ln^{3/4}` y la
introducción de KSW también **[R]**.

### 1.3 Traducción de AKS a spread aditivo (cuenta de este frente, sin gate)

`spr(H[S]) = spr(H̄[S])`, y `H` o `H̄` tiene densidad `≥ ½ − o(1)`. Si `Y` es `(1+ε)`-nearly regular en
`H` o en `H̄`, entonces `spr(H[Y]) ≤ ε·δ ≤ ε·|Y|`. Luego:

- **(AKS-ad-1, de Thm 1.2 con `p = ½`).** Todo grafo de orden `m` grande tiene `Y` con
  `|Y| ≥ c(ε)·m`, `c(ε) = 0,5·(ε/6)^{144 ln 2/ε²}`, y `spr(H[Y]) ≤ ε·|Y|`, o sea `Ψ(Y) ≤ ε`.
- **(AKS-ad-2, de Thm 1.3).** Todo grafo tiene `Y` con `|Y| ≥ n^{ε²/(250 ln(1/ε))}` y
  `spr ≤ ε·δ(G[Y])`. En grafos ralos es más fuerte que `ε·|Y|`, pero no es simétrico por complemento
  (lo observa West en su página de problemas **[R]**).

Qué formulaciones son triviales o conocidas y cuál no:

| Formulación | Estado en la literatura |
|---|---|
| spread `≤ k` constante, tamaño `g_k(n)` | Sólo Ramsey (`k = 0`, `½log₂ n`). No encontré nada mejor para `k` fijo; es tan abierto como #82 (es el endgame Q del repo) |
| `Δ/δ ≤ c`, `c > 2,1` | AKS Prop 1.1 y 1.5: `n^{1−b/c} ≤ f(n,c) ≤ 7cn/log n` |
| `Δ/δ ≤ 1+ε` | AKS Thm 1.3: `n^{Ω(ε²/ln(1/ε))}`; sin mejora posterior encontrada |
| spread `≤ ε·tamaño`, tamaño lineal `c(ε)m` | **Consecuencia directa de AKS Thm 1.2 + complemento** (AKS-ad-1) |
| retención ½ exacta con spread `≤ s/2 + O(√m)` | Trivial por discrepancia: Spencer, «Six standard deviations suffice», Trans. AMS 289 (1985) **[M]**; con Hoeffding da `O(√(m ln m))`, que es L1 de E |
| spread `O(√(r log r))` en un inducido de tamaño `r` | Trivial sólo si `s ≤ n^{1−c}`: un `r`-subconjunto al azar tiene `spr ≈ (r/n)s ± O(√(r ln r))`, y alcanza con `r ≈ (n/s)²`. **El muestreo conserva `Ψ = spr/tamaño`**; no lo baja |
| **Formulación no trivial:** bajar `Ψ` en un factor polinomial con retención polinomial (de `Ψ ≈ 1` a `Ψ ≈ m^{−1/2}`) | **No encontrado.** No sale de AKS: con `ε = n^{−β}` los exponentes de Thm 1.2/1.3 y del Lema 2.3 se van a 0 |

### 1.4 La consecuencia «inducido polinomial con spread `O(√(m log m))`» implicaría mejorar AKS Thm 1.3

Cuenta de este frente, sin gate.

(i) *A1′ la implica.* Iterando A1′ mientras `spr > C√(m ln m)`: tras `k` pasos `Ψ_k ≤ κ^k` y
`m_k ≥ μ₀^k n`. El proceso sigue mientras `m_k ≳ κ^{−2k}`; al parar, el orden anterior era
`≥ max(κ^{−2(k−1)}, μ₀^{k−1}n) ≥ n^c` con `c = 2ln(1/κ)/(2ln(1/κ) + ln(1/μ₀))`. Sale un inducido de
orden `≥ μ₀·n^c` con `spr ≤ C√(m ln m)`.

(ii) *Y esa consecuencia da `f(n,1+ε) ≥ n^{c'}` con `c' > 0` absoluto, para todo `ε > 0` fijo.* Sea
`Y` de orden `m ≥ n^c` con `spr(G[Y]) ≤ C√(m ln m)`. Si `Δ(G[Y]) ≥ m^{0,6}`, entonces
`Δ/δ ≤ 1 + O(m^{−0,1}√(ln m))`. Si no, Turán da un independiente de orden `≥ m^{0,4}` (0-regular).
En ambos casos hay un inducido `(1+o(1))`-nearly regular de orden `≥ n^{0,4c}`.

Como el exponente de AKS Thm 1.3 es `ε²/(250 ln(1/ε)) → 0`, eso sería una **mejora de AKS Thm 1.3 a un
exponente independiente de `ε`**. AKS §4 **[T]** y la Question 2 de la página de West **[R]** declaran
abierto el comportamiento de `f(n,c)` para `c > 1`, y entre las 14 obras que citan a AKS según OpenAlex
(§6) no hay ninguna que mejore Thm 1.3. No contradice ninguna cota superior: para `1 < c < 2` la única
conocida es `f(n,c) ≤ f(n,2) ≤ 14n/log n` (Prop 1.5).

**Lectura:** A1′ y su consecuencia no son conocidas ni triviales; probarlas es al menos tan difícil
como un problema que AKS dejó abierto en 2008. Sirve como vara externa para el frente que ataque A1′.

### 1.5 A1′ en spread lineal SÍ es consecuencia directa de AKS (cuenta de este frente, sin gate)

Si `s ≥ γm`, aplicar AKS-ad-1 con `ε = κγ`: hay `Y` con `|Y| ≥ c(κγ)·m` y `Ψ(Y) ≤ κγ ≤ κ·Ψ(V)`.
Entonces **A1′ vale para hosts de spread `≥ γm`, con `μ₀ = c(κγ)` dependiente de `γ`** (y `m` grande,
por el «sufficiently large `n`» de Thm 1.2). El exponente del paso es
`a = ln(1/κ)/ln(1/(κμ₀)) > 0`, minúsculo pero constante para `γ` fijo.

Lo que A1′ agrega es la **uniformidad cuando `s/m → 0`** (hasta `s ≈ √(m ln m)`). Ahí vive toda la
novedad, y ahí hay que apuntar cualquier adversario: los grafones escalonados de B2 tienen
`s/m = Θ(1)` salvo reescalado `P = ½ + δQ`, y en ese reescalado AKS-ad-1 ya no da nada.

El pariente estructural más cercano de COLAPSO en la literatura es **AKS Lema 2.5**: «sin incremento
de densidad en conjuntos de tamaño `≥ εn` ⟹ más de la mitad de los vértices inducen un
`(1+6√ε)`-nearly regular». Tiene la misma forma «ausencia de una ganancia ⟹ media masa casi regular»,
con otra hipótesis (densidad, no resistencia al halving). El testigo T4 de B2 tiene bloques de
densidad 0 y 1, o sea no cumple la hipótesis de AKS: no hay contradicción.

### 1.6 Trabajos posteriores

- **Krivelevich–Sudakov–Wormald**, *Regular induced subgraphs of a random graph*, arXiv:0808.2023,
  Random Structures Algorithms 38 (2011) 235–250 **[R]**. Thm 1.1: en `G(n,½)`, w.h.p. todo inducido
  regular tiene `≤ 2n^{2/3}` vértices, y para `k = o(n^{2/3})` hay `k` vértices que inducen un
  `(k−1)/2`-regular. No trata casi regulares ni spread.
- **Caro–Shapira–Yuster**, *Forcing k-repetitions in degree sequences*, Electron. J. Combin. 21(1)
  (2014) #P1.24, arXiv:1312.1213 **[A]**. Borrando a lo sumo `C(k)` vértices queda un inducido con
  `≥ min{k, n−C}` vértices del mismo grado; `Ω(k log k) ≤ C(k) ≤ (8k)^k`. Es repetición de grados, no
  spread acotado.
- **Caro–Yuster** arXiv:1811.07221, **Liu–Zeng** arXiv:2609.01681, Girão–Popielarz **[repo O1 §1.6]**:
  relajaciones por repetición (`k` vértices de igual grado, o de grado máximo). Ninguna controla
  `Δ − δ` del inducido.
- **Long–Ploscaru**, *Distinct degrees and homogeneous sets II*, arXiv:2409.14134 (21/09/2024) **[R]**:
  `f(G) ≥ (n²/hom(G))^{1/3}·n^{−o(1)}` grados distintos si `hom ≤ n^{1/2}`. Dirección opuesta.
- **Dyson–McKay** arXiv:2604.08215 v3 **[repo O1 §1.2]**: sin cota inferior nueva.
- **Ramos–Hulak–de Queiroz** arXiv:2604.23882 **[repo O1 §1.3]**: condicional modular.
- Obra de 2011, *Upper Bounds on the Order of Nearly Regular Induced Subgraphs in Random Graphs*
  (DOI 10.52846/ami.v38i4.406, aparece en OpenAlex citando a AKS): **[X]**, el DOI devolvió 404 y el
  buscador no la encontró. Por el título es una cota superior en grafos aleatorios; no la evalúo.
- Línea no inducida (Janzer–Sudakov arXiv:2204.12455; Chakraborti–Janzer–Methuku–Montgomery
  arXiv:2411.11785; Jiang–Longbrake arXiv:2507.03261; Xu–Gao–Chang arXiv:2409.10853) **[A]**:
  subgrafos regulares o `K`-almost-regular (Erdős–Simonovits) **no inducidos**. No aplican.
- Bollobás–Scott «discrepancy of degrees»: no encontré un trabajo con ese objeto. Lo que hay de ellos
  es la línea de particiones juiciosas (§2). *Discrepancy in graphs and hypergraphs* (2006) trata
  discrepancia de aristas en subconjuntos **[M]**, no grados de inducidos.

Consulta a la API de arXiv con `abs:"regular induced subgraph(s)" / "induced regular subgraph(s)"`:
10 resultados en total **[R]**. De 2020 en adelante: Evans arXiv:2202.03700 (fuertemente regulares),
Bodlaender et al. arXiv:2201.13119 y Eto et al. arXiv:2111.13476 (complejidad), DM, RHQ y el preprint
propio del repo arXiv:2608.08169. **Nada sobre spread o casi regularidad inducida en 2020–2026.**

### 1.7 Veredictos de la pregunta 1

| Resultado de la factory | Veredicto | Fuente |
|---|---|---|
| A1 (COLAPSO) de E | Refutado en la factory (B2). En la literatura no existe ni el enunciado ni su negación | B2; búsquedas §6 |
| A1′ (CAÍDA DE Ψ) con `s ≥ γm` | **Consecuencia directa de AKS Thm 1.2 + complemento**, con `μ₀` dependiente de `γ` | AKS Thm 1.2 [T]; §1.5 |
| A1′ uniforme en `s/m → 0` | No encontrado. Implicaría mejorar AKS Thm 1.3 a exponente absoluto | §1.4 |
| «Inducido polinomial con spread `O(√(m log m))`» | No encontrado; no trivial; misma implicación | §1.4 |
| L1 (submuestreo) de E | Estándar (Hoeffding + unión); E ya lo declara. La mejora a `O(√m)` sería Spencer 1985 [M] | E §3 |
| C3 de E (`h ≥ (1−τ)m/2 − √m`) | Consecuencia directa de L1; trivial por discrepancia | idem |
| T2 (sandwich), C4 (proporcionalidad de Ψ), T5, C6 | No encontrado. Son dualidad LP + redondeo aleatorio estándar aplicados a un objeto (halving de spread) que la literatura no trata | búsquedas §6 |

## 2. Pregunta 2 — «halving de spread» y la partición de Lovász

**La operación «inducido con más de la mitad de los vértices y la mitad del spread» no aparece** con
ese nombre ni con uno equivalente en lo que se pudo buscar. Lo más cercano:

1. **AKS Prop 2.2 [T]** (§1.2): lazo que **halvea `Δ`** con retención `1 − 1/K` por paso durante
   `log₂ n` pasos, con resultado `n·(1−1/K)^{log₂ n} = n^{1+log₂(1−1/K)}`. Es la misma contabilidad
   `a = 1 − ln(1/ρ)/ln(1/θ)` con `θ = ½`, `ρ = 1 − 1/K`. Diferencias: halvea el grado máximo (no el
   spread), el blanco es `Δ ≤ K·d̄` (no regularidad), y no compone hacia `c → 1` (Remark 1).
   ⟹ **la forma del exponente de una escalera de halvings no es nueva**; AKS la atribuye a su vez a un
   argumento de Erdős–Simonovits 1970. `barrido_prioridad_2026-08-20.md` §2 describe a AKS como «UN
   paso a ventana»: vale para Thm 1.2/1.3, pero el related work del paper debe mencionar Prop 2.2.
2. **Lovász 1966.** Enunciado **[S]**, citado textual por Rabern, *A note on vertex partitions*,
   arXiv:1107.1735v1, p. 1 **[T]**: «Let `G` be a graph and `r₁,…,r_k ∈ ℕ` such that
   `Σ r_i ≥ Δ(G) + 1 − k`. Then `V(G)` can be partitioned into sets `V₁,…,V_k` such that
   `Δ(G[V_i]) ≤ r_i` for each `i ∈ [k]`.» Referencia: L. Lovász, *On decomposition of graphs*, Studia
   Sci. Math. Hungar. 1 (1966) 237–238. **El original no se abrió [X].** Rabern confirma que la prueba
   es «considering a partition minimizing a certain function». Con `k = 2`, `r₁ = r₂ = D`: la
   hipótesis es `Δ ≤ 2D+1`, **exactamente la forma de E2/T3**.
   ⟹ T3 es corolario directo de Lovász 1966 más palomar; la etiqueta de E2 («Probado (Lovász 1966,
   prueba incluida)») es correcta. Lo único propio es la lectura: cubre `δ = 0`, o `δ = 1` con `s` par.
3. **Stiebitz 1996** (dual de grado mínimo) **[S]**: si `δ(G) ≥ s+t+1` hay partición `(A,B)` con
   `δ(G[A]) ≥ s`, `δ(G[B]) ≥ t` (enunciado tomado de arXiv:1706.07292 y del abstract de EuroComb 2015,
   por snippet). *Decomposing graphs under degree constraints*, J. Graph Theory 23 (1996) 321–324
   **[M]** para los datos bibliográficos. Lovász acota por arriba y Stiebitz por abajo, **no en la
   misma partición**: juntos no dan control de spread. No encontré un teorema que dé ambas cotas a la
   vez en una parte.
4. **Bisecciones con restricción de grados (Bollobás–Scott).** Ji–Ma–Yan–Yu, *On problems about
   judicious bipartitions of graphs*, arXiv:1701.07162 **[R]**: la conjetura de Bollobás–Scott dice
   que todo grafo tiene una bisección `H` con `d_H(v) ≥ (d_G(v)−1)/2` para todo `v`. Thm 1.1: vale para
   alguna realización de toda sucesión gráfica. Prop 1.2: familia infinita de contraejemplos
   (`K_{r₁,r₂,r₃}` con `r_i` impares distintos). Conj 1.3 (constante `c` en lugar de 1): abierta.
   Ma–Wu, *Bisections of graphs under degree constraints*, arXiv:2504.15096 **[A]**: bisecciones donde
   cada vértice conserva alrededor de `d(v)/4` en su parte (o en la opuesta), óptimo salvo factor 2.
   **Todas son cotas de un solo lado**: acotan el grado propio por arriba (`≈ d(v)/2`), no por abajo;
   no dan `spr(H[V_i]) ≤ s/2 + O(1)`. Una versión de dos lados con error `O(1)` es falsa en general
   por la cota inferior `Ω(√n)` de discrepancia de sistemas tipo Hadamard **[M]**.
5. **Friendly bisections**: Ferber–Kwan–Narayanan–Sah–Sawhney arXiv:2105.13337 (Comm. AMS 2 (2022)
   380–416) y Minzer–Sah–Sawhney arXiv:2305.03543 **[A]**. Sólo `G(n,½)`, un solo lado.

| Resultado de la factory | Veredicto | Fuente |
|---|---|---|
| T3 de E2 | **Conocido**: corolario de Lovász 1966 (`k = 2`, `r₁ = r₂ = D`) | Rabern arXiv:1107.1735 p. 1 [T], que cita a Lovász [S] |
| Halving de spread con retención `> ½` como operación (`P_L`, `h_D`, `Ψ`) | No encontrado como objeto. Antecedente de forma: AKS Prop 2.2 (halving de `Δ`) | AKS p. 4 [T] |
| Exponente `a = 1 − ln(1/ρ)/ln(1/θ)` de la escalera | **La forma es conocida** (AKS Prop 2.2; Erdős–Simonovits según AKS) | AKS p. 4 [T] |
| Curva `h_D` de `H_r(G)` (T1 de C2), barrera en θ (T2 de C2), REG, T3 de C2, N1 | No encontrado; dependen del gadget `P₄[rG, K_r[G], K_r[G], rG]`, que no apareció. La única sustitución lexicográfica hallada en este tema es `C_r[K_s]` de DM v3 §4, como cota superior | búsquedas §6; O1 §5 |

## 3. Pregunta 3 — reformulaciones equivalentes de #82

- **erdosproblems.com/82 y su foro: [X] en esta sesión (HTTP 403 en ambos).** Vale la lectura de O1 del
  07/10/2026 [repo]. Dos accesos indirectos:
  - `teorth/erdosproblems`, `data/problems.yaml` **[R]**: #82 con `status: open` (last_update
    2025-08-31), formalizado; #1031 `proved` (2025-09-13).
  - Un espejo de terceros (primereboot.pages.dev) **[R]** reproduce el enunciado y la reformulación
    `G(n) ≤ 2^{o(n)}` para la pregunta de Erdős `F(n) − t(n) → ∞` (así la resumió la herramienta; en la
    página oficial conviene verificar a qué pregunta se adjunta). ⚠ Ese espejo **marca el problema
    como «solved» sin explicación**. Contradice al YAML y a todo lo demás; lo trato como error del
    espejo, pero **queda pendiente mirar la página oficial a mano**.
- **Reformulaciones publicadas que encontré:** (i) la inversa tipo Ramsey (`G(n)` / `N_{≥k} = 2^{o(k)}`),
  FMRS 1995 y DM 2026 [repo]; (ii) el teorema **condicional** de Ramos–Hulak–de Queiroz (Thm 4.1,
  lifting diádico ⟹ #82) [repo O1 §1.3]: suficiente, no equivalente; (iii) las preguntas Q1–Q4 de DM.
- **No encontré** ningún enunciado «#82 equivale a …» por halving, por spread acotado, por grafos casi
  regulares, ni reducciones por unión disjunta o sustitución. Coincide con el veredicto de O1 §5
  («su uso como reducción no aparece en ningún lado») y con `barrido_prioridad` §2.
- AKS **[T]** no contiene ninguna reducción: sólo cotas, y «We are unable to prove or disprove this
  conjecture» (p. 2).
- La página de problemas de D. West sobre `c`-nearly regular **[R]** lista: Conjetura 1 (EFS),
  Question 2 (cotas de `f(n,c)`), Question 3 (West: `f(n,1)` con densidad o número de aristas dados).
  Sin reformulaciones.

| Resultado de la factory | Veredicto | Fuente |
|---|---|---|
| Teorema B de A (#82 ⟺ `P_L(ε_L)` con `sup L·ε_L = ∞`) | No encontrado. La equivalencia es por vacuidad en un sentido; el contenido es el Lema 5.1 (`H_r`), tampoco encontrado | búsquedas §6 |
| COR de C2 (`P_L` literal ⟺ #82 para toda pareja), REG | No encontrado | idem |
| `F(Q)F(G) ≤ F(Q[G]) ≤ |Q|F(G)` | No encontrado en esa forma; una búsqueda específica («regular induced subgraph» + «lexicographic product») sin resultados. Es elemental: no reclamar novedad sin una búsqueda en MathSciNet/zbMATH | §6 |

## 4. Pregunta 4 — cografos y clases hereditarias

- **Cografos, extremal:** no encontré ningún resultado sobre el mayor inducido regular o casi regular
  de un cografo, ni sobre halving de spread en cografos. Lo único que da la literatura es indirecto:
  cografos perfectos ⟹ `hom ≥ √n` ⟹ `F ≥ √n` (snippet de un trabajo de Erdős–Hajnal; el mismo hecho en
  RHQ §9.3 [repo]).
- **Cografos, algorítmico [A]:** Cardoso–Kamiński–Lozin, *Maximum k-regular induced subgraphs*,
  J. Comb. Optim. 14 (2007) (NP-difícil en general); Bodlaender–Groenland–Jacob–Jaffke–Lima
  arXiv:2201.13119: *Maximum Regular Induced Subgraph* es XNLP-completo parametrizado por pathwidth /
  linear clique-width / linear mim-width, lo que sugiere algoritmo XP y por lo tanto polinomial en
  cografos. ⟹ el DP de perfiles sobre el cotree de E2 §2 es del género estándar de DP por clique-width;
  **como algoritmo no debe presentarse como nuevo** (no leí el paper: nivel abstract).
- **Erdős–Hajnal con regularidad:** no encontré ninguna versión «EH para inducidos regulares». Todo lo
  polinomial conocido pasa por homogéneos (O1 §2 [repo]; survey de Chudnovsky archivado en `F1_lit/`).
  Las series «Induced subgraph density» (Nguyen–Scott–Seymour, Bucić et al.) no tratan regularidad [A].
- **Perfectos / otras clases:** sólo aparecieron resultados de grado acotado (por ejemplo inducidos de
  grado `≤ k` en planares, arXiv:2412.14784) y de 2-regulares inducidos en cúbicos; ninguno sobre
  spread.

| Resultado de la factory | Veredicto | Fuente |
|---|---|---|
| R1/R2 de E2 (E3f falso), T1 (juego finito), T2/C1 (constante `8951/15881` con `Δ ≤ 9`) | No encontrado; el objeto no aparece en la literatura hallada | búsquedas §6 |
| DP sobre cotree (E2 §2) | Género conocido (DP por clique-width); no reclamar | arXiv:2201.13119 [A] |
| E3e de E (cluster y multipartitos completos) | Elemental; sin fuente específica | — |

## 5. Tabla final: resultado → veredicto → fuente

| Resultado de la factory | Veredicto de novedad | Fuente |
|---|---|---|
| A1 COLAPSO (E §12) | Refutado internamente (B2); sin antecedente en la literatura | B2 |
| A1′ CAÍDA DE Ψ, spread lineal | Consecuencia directa de AKS Thm 1.2 + complemento (`μ₀` depende de `s/m`) | AKS [T], §1.5 |
| A1′ uniforme; «polinomial con spread `O(√(m log m))`» | No encontrado; implicaría `f(n,1+ε) ≥ n^{c}` con `c` absoluto, mejora de AKS Thm 1.3 (abierto desde 2008) | AKS §4 [T], West [R], §1.4 |
| L1 submuestreo, C3 (E) | Estándar / trivial por discrepancia | Hoeffding; Spencer 1985 [M] |
| T2, C4, T5, C6 (E) | No encontrado | §6 |
| T3 (E2) | Conocido: Lovász 1966, `k = 2` | Rabern arXiv:1107.1735 [T] citando a Lovász [S] |
| Forma del exponente de la escalera de halvings | Conocida | AKS Prop 2.2 [T] |
| Halving de spread con retención `> ½`, `P_L`, EST_σ | No encontrado como objeto | §6 |
| Lema `H_r`, Teoremas A/B de A, T1/T2/REG/T3/COR/N1 de C2 | No encontrado | §6 |
| `F(Q)F(G) ≤ F(Q[G]) ≤ |Q|F(G)` | No encontrado; elemental, búsqueda insuficiente para reclamar | §6 |
| R1, R2, T1, T2, C1 de E2 (cografos) | No encontrado | §6 |
| DP sobre cotree | Género conocido | arXiv:2201.13119 [A] |

## 6. Registro de búsquedas (11/11/2026)

Abiertas con éxito: arXiv:0710.2106v2 (PDF completo, [T]); arXiv:1107.1735v1 (PDF completo, [T]);
ar5iv de 0808.2023 y 1701.07162 ([R]); abs de 2504.15096 y 2409.14134 ([R]); página de West
`dwest.web.illinois.edu/regs/cnearreg.html` ([R]); YAML de `teorth/erdosproblems` ([R]); API de arXiv
(dos consultas, [R]); OpenAlex, obras que citan a AKS (14: Conlon–Fox–Sudakov survey 2015; dos de «fair
domination»; dos de torneos/caminos monótonos 2020–21; KSW; «Repetitions in graphs and sequences»
2016; Caro–Yuster 2020; Long–Ploscaru I y II; DM 2026; «Bounds on the clique and the independence
number…» 2024; la obra de 2011 no abierta) ([R]).

No se pudieron abrir **[X]**: `erdosproblems.com/82` y `/forum/thread/82` (403); Semantic Scholar API
(429); página de formal-conjectures de #82 (404); página de Fan Chung (404); DOI 10.52846/ami.v38i4.406
(404); original de Lovász 1966; original de Stiebitz 1996; Spencer 1985; Bollobás–Scott 2004.

Consultas al buscador (términos sólo matemáticos): «nearly regular induced subgraphs» + citas
2022–2025; «induced subgraph degree spread / degree discrepancy / almost regular induced subgraph»;
Lovász 1966 + Stiebitz; conjetura de bisección de Bollobás–Scott + Ji–Ma–Yan–Yu; Caro–Shapira–Yuster;
Erdős #1031 + Prömel–Rödl; cografos + «regular induced subgraph»; Erdős–Hajnal + «regular induced
subgraph» 2024–2026; EFS + «equivalent / reduces to» 2024–2026; «regular induced subgraph» +
«lexicographic product / substitution / blow-up»; friendly bisections, Ban–Linial, Spencer; la obra de
Craiova 2011.

Límites de esta búsqueda: sin MathSciNet ni zbMATH; sin Google Scholar; las listas de citas vienen de
OpenAlex (incompleta para preprints). Ban–Linial, *Internal partitions of regular graphs*, no apareció
en ninguna búsqueda y no se evalúa. No se buscó literatura en ruso ni húngaro.

## 7. Pendientes que deja este frente

1. Verificar a mano `erdosproblems.com/82` (estado y comentarios posteriores al 07/10) por la marca
   «solved» del espejo.
2. Abrir el original de Lovász 1966 antes de citarlo en un paper (hoy la cita es de segunda mano).
3. Gate de §1.4 y §1.5: son cuentas cortas, pero cambian la lectura de A1′ (en spread lineal ya es
   AKS; lo nuevo es la uniformidad) y dan una vara externa (AKS Thm 1.3).
4. Corregir en el related work del paper la descripción de AKS como «un paso»: citar Prop 2.2 (halving
   de `Δ`, misma contabilidad de exponente) y Prop 1.5.
