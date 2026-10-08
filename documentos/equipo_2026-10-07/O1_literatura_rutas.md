# O1 — Literatura 2023–2026 sobre #82 y rutas fuera de Ramsey

> **Procedencia.** Autor: O1 (Claude Opus 5.5), equipo del 2026-10-07. **Sin gate.**
> Enunciados de literatura **leídos del PDF** salvo donde se indica (texto extraído con
> `codigo/equipo_2026-10-07/O1_pdftext.py`; PDFs y `.txt` en `codigo/equipo_2026-10-07/O1_lit/`).
> Etiquetas: Probado / Reducción / Abierto / Condicional / Medido / **Leído** (= enunciado
> ajeno verificado contra el texto).

---

## 1. Estado del arte (al 07/10/2026), con enunciados leídos

### 1.1 El problema y su estado público

- **erdosproblems.com/82** (página editada por última vez el 10/04/2026): 24 comentarios,
  **0 proof claims**. Cotas listadas: `F(n) ≫ log n` (Ramsey); `F(n) ≪ n^{1/2+o(1)}`
  (Bollobás); `n^{1/2}(log n)^{O(1)}` (AKS07); `F(n) ≪ n^{1/2}` (DyMc26). Problema hermano
  #1031. **Leído.**
- **Foro del #82** (comentarios visibles; 5 colapsados no los vi): McKay/Alexeev (sep 2025)
  `G(5)=17`, `G(6) ≥ 21`, `G(7) ≥ 29`; Dyson–McKay (ene 2026) `G(7) ≥ 30`; **Zach Hunter
  (19–20/09/2025)** plantea `α(n)` (análogo mod 3 de grados impares, «cree que es lineal») y
  `β(n) = O(n/log n)` vía Caro–Shapira–Yuster; **Hunter (04/06/2026)**: si `ω(G) = o(log n)`,
  las cotas de Ramsey off-diagonal resuelven el caso (respuesta al comentario de Ariel del
  29/04 sobre `K_r`-free). Nadie reporta una cota inferior superlogarítmica. **Leído.**

### 1.2 Cota superior: Dyson–McKay, arXiv:2604.08215 (v1 09/04, v2 09/05, **v3 13/08/2026**)

Enunciados textuales de la v3:

```
Thm 1.1   N_{≥k} ≥ ((2e)^{-1} − o(1)) k²         ⟹  f(n) ≤ (√(2e)+o(1)) √n
Thm 1.2   N_5 = 21, N_{≥5} = 17, N_6 ≥ 28, N_{≥6} ≥ 21, N_7 ≥ 71, N_{≥7} ≥ 30
Thm 2.1   N_{≥k} ≥ (9/163) k²   (versión simple; modelo p_ij = (a_i+a_j)/2,
                                  a_i ~ U[α,1−α], α ≈ 1/5)
Lema 2.2  |H(k,d)| = Θ(1) (λ^λ(1−λ)^{1−λ})^{−C(k,2)} C(k−1,d)^k, uniforme en d
          (combinación de McKay–Wormald y Liebenau–Wormald); Θ(1) → √2·e^{1/4}
§3        el modelo de Thm 1.1 es logístico (σ(t)=e^t/(1+e^t), medidas log-cóncavas)
§4        construcciones explícitas: uniones disjuntas de C_r[K_s] (Thm 4.2–4.4)
```

Preguntas abiertas que listan: **Q1** (`f(n)/log n → ∞`), **Q2** (`f(n) − t(n) → ∞`),
**Q3** (`N_k ≤ N_{k+1}`), **Q4** (`N_k − N_{≥k} → ∞`). **No hay cota inferior nueva.** «We are
not aware of any constructive near-quadratic lower bounds for `N_{≥k}`». **Leído.**

⚠ Corrección al `AGENTS.md`: la constante vigente de DM es `√(2e) ≈ 2,33`, no `√(163/9)`.
El texto de AGENTS («refinado a `C√n`») es correcto; la constante `163/9` es sólo la de la v1.

### 1.3 Pair-trace: Ramos–Hulak–de Queiroz, arXiv:2604.23882 (v1 26/04/2026, única versión)

- **Thm 4.1 (Condicional)**: si (1) todo testigo 2-modular de tamaño `≥ C₀m` contiene un
  4-modular de **exactamente** `m` vértices, y (2) para `q = 2^j ≥ 4`, todo testigo
  `q`-modular de tamaño `≥ C q^a m` contiene un `2q`-modular de exactamente `m` vértices,
  entonces `M(2^r,2^r) ≤ 2^{A(r+1)²}` y `F(n)/log n → ∞`. **Leído.**
- **Conj 7.1 / 7.2 / 7.3**: el lifting diádico polinomial; 7.2 aísla el primer bit.
  Abiertas, declaradas así por los autores. El resto (§8) son certificados de absorción de
  **núcleo fijo** (Thm 8.19: un paso diádico ⟺ conectividad de un grafo de trazas de pares;
  obstrucción dual = corte de paridad par, Thm 8.18).
- **§9** (calibración): perfectos ⟹ `F ≥ √n` (`αω ≥ n`); diversidad de vecindario `≤ t` ⟹
  `F ≥ n/t`; **Cor 9.5**: `F(G) < k ⟹ nd(G) > n/k`. Elementales, declarados así.
- ⚠ **Relación con el entierro del repo**: el argumento de `escalera_modular` (gate 3, 22/08:
  `C ≥ 2` forzado por `f = O(√n)`) mata la hipótesis de cociente **uniforme** `M_{2q} ≥ M_q/C`.
  **No mata la Conj 7.1**: ésta permite pérdida `C q^a` por peldaño, y la composición da
  `2^{A r²}` (cuasi-polinomial), compatible con `√n`. El techo `ρ ≈ 1` del cruce modular
  (MAPA §5) es medición de nuestro corpus viejo, no refutación de 7.1. ⟹ 7.1 sigue
  **Abierta** y es el enunciado condicional publicado de la ruta modular.

### 1.4 Paridad (q = 2): lo que SÍ avanzó en 2025–2026

```
Ferber–Krivelevich (arXiv:2009.05495, Adv. Math. 2022)   f_o(G) ≥ n/10000
Ai–Guo–Gutin–Hao–Yeo (arXiv:2511.15489)                  f_o ≥ 2n/7 si Δ ≤ 4, ajustado
Ai–Guo–Gutin–Hao–Yeo (arXiv:2509.01428 v2, 10/06/2026)   paridades PRESCRITAS ℓ: V→{0,1}:
       f_oe(G) = min_ℓ h_ℓ(G) lineal; conexo: f_oe ≥ ⌈(n−1)/χ̂(G)⌉ (χ̂ = máx χ de un menor)
Bo Ning (arXiv:2604.19727, 22/04/2026)                   conjetura de Scott f_o ≥ n/χ en claw-free
Gutin–Hao–Zhou (arXiv:2607.16424, 17/07/2026)            f_oe(G) > c* n, c* ≈ 0,0958626 > 2/21
Zeng (arXiv:2607.23266, 25/07/2026)                      f_o(G) ≥ n/5 (vía odd-cuts)
```

★ **El mecanismo de Gutin–Hao–Zhou** (6 páginas, leído completo) es lo más interesante para
nosotros, porque **no busca estructura: cuenta**. Identidad exacta

```
M_{ℓ,x}(G) := Σ_{S ℓ-admisible} x^{|S|} = 2^{−n} Σ_{R⊆V} x^{|R|} (2+x)^{z_ℓ(R)} (2−x)^{n−z_ℓ(R)−|R|}
```

(`z_ℓ(R)` = vértices fuera de `R` con `d_R(v) ≡ ℓ(v)`), luego Jensen sobre `R` uniforme
(`E z_ℓ = n/4` si no hay aislados) da `M_{ℓ,x} > x^{n/2}(4−x²)^{n/4}`, y entropía binaria
convierte «muchos» en «uno grande». La identidad depende de **un solo hecho**:
`Σ_{v∈T} d_S(v) = 2e(T) + Σ_{v∈T} d_{S∖T}(v)`, o sea la autointeracción de `T` se cancela
módulo 2. Ver §3.2 para lo que eso implica a `q ≥ 3`.

### 1.5 q ≥ 3 en grafos generales: **nada nuevo**

- Caro–Krasikov–Roditty (partición en `c(q)` clases de grados divisibles por `q`): sigue
  abierta; ya documentado en `documentos/escalera_modular_LITERATURA_2026-08-22.md` (no lo
  re-derivo).
- Scott, *On graph decompositions modulo k*: partición de **aristas** en `5k² log k`
  (no induce `M_q`). **Leído.**
- Ferber–Hardiman–Krivelevich (arXiv:2107.06977): `G(n,1/2)` tiene inducido lineal con grados
  `≡ r mod q`, y partición en `q+1` partes. **Sólo aleatorio.**
- `α(n)` de Hunter (mod 3): abierto, sin trabajo posterior encontrado.

### 1.6 Relajaciones de regularidad (línea Caro–Yuster)

- Caro–Yuster (arXiv:1811.07221): `g(k) ≥ c k^{3/2}/(log k)^{1/2}` (repetición de grados `k`),
  `h(k)` (k vértices de grado máximo) polinomial inferior. **Leído.**
- **Liu–Zeng (arXiv:2609.01681, 01/09/2026)**: confirma Caro–Lauri–Zarb: borrando
  `A_k √Δ` vértices quedan `k` vértices de grado máximo, para `n ≥ R(k,k)`. ⚠ `A_k` depende de
  `R(k,k)` (usa Ramsey adentro) y del **Lema 2.2** (Steinitz-tipo: vectores en `{−1,0,1}^d`
  con suma `z`, `‖z‖_∞ ≤ b` ⟹ sub-colección de `≤ c₁(d)·b` con suma `z`, `c₁(d) = 3(2d+1)^d`).
  Su **Lema 2.3** (de Girão–Popielarz) es una **herramienta de igualación por borrado**: dado
  `X` regular con dispersión de grados externos `≤ b`, borrar `≤ c₂(k)b` vértices externos
  iguala los grados de `X`. Ver §4.3: no escala.
- Long–Ploscaru (arXiv:2204.05932), Jenssen–Keevash–Long–Yepremyan, Bukh–Sudakov,
  Narayanan–Tomon: **grados distintos** en grafos Ramsey (`Ω(n^{2/3})` en Ramsey). Es el lado
  opuesto de la regularidad; nada sobre regulares.

### 1.7 PIDO de C2: `χ ≤ 2^{rank_F2/2} + 1`

**Publicado**: Godsil–Royle, *Chromatic number and the 2-rank of a graph*, J. Combin.
Theory Ser. B **81** (2001) 142–149 (2-rango `2r` ⟹ `χ ≤ 2^r + 1`, ajustado por `Sp(2r,2)`,
cuyo `χ = 2^r+1` está en Tang–Wan, arXiv:math/0411452). En el libro de Godsil–Royle §8.10–8.11:
2-rango par, y todo grafo twin-free sin aislados de 2-rango `2r` es inducido de `Sp(2r)`
(citado así en arXiv:2206.11625, leído). ⚠ El texto de JCTB no lo leí (403): el enunciado
viene de resúmenes y de la cita en 2206.11625.

---

## 2. ¿Alguien probó `f ≥ ω(log n)` en alguna clase, o con F chico?

**En clases: sí, y todas por la misma puerta — homogéneo grande.**

```
clase                                    cota                         vía
perfectos (split, cordales, bipartitos…) F ≥ √n                       αω ≥ n (PT §9.3)
diversidad de vecindario ≤ t             F ≥ n/t                      clase gemela (PT §9.4)
K_r-free                                 F ≥ Ω(√(n log n)) (r=3)      AKS + Shearer (Ariel, foro 29/04)
ω = o(log n)                             superlog                     Ramsey off-diagonal (Hunter, foro 04/06)
cualquier clase con Erdős–Hajnal         F ≥ n^c                      hom ≥ n^c (p. ej. VC acotada:
                                                                      Nguyen–Scott–Seymour)
```

Todas pasan por `hom ≥ ω(log n)`. **Ninguna toca grafos `C`-Ramsey**, y bajo F chico
(`F ≤ K log n ⟹ hom ≤ K log n`) el grafo **es** `K`-Ramsey. ⟹ **Abierto, sin trabajo
publicado**: no encontré ningún resultado de la forma «`F ≥ ω(log n)`» en una clase de grafos
Ramsey, ni una cota inferior superlogarítmica bajo hipótesis de F chico. La única pieza
estructural para grafos Ramsey que habla de grados (Bukh–Sudakov, JKLY: muchos grados
**distintos**) va en la dirección contraria.

---

## 3. La ruta modular, evaluada

### 3.1 Qué cambió en 2026

1. **El caso base se volvió barato y fuerte**: `n/5` (Zeng) y, sobre todo, **para TODA
   etiqueta de paridad a la vez** (`f_oe > 0,0958 n`, GHZ). Esto importa para el lift
   2-ádico: el bit 1 del grado pide paridades **que dependen del vértice** — justo lo que
   `f_oe` controla en el peldaño de abajo.
2. **El marco condicional está publicado** (PT Thm 4.1, Conj 7.1). Nuestro único aporte
   disponible es de **certificado/obstrucción**, no de marco.
3. **q ≥ 3 en grafos generales: cero avance.** CKR sigue abierto, `α(n)` de Hunter también.

### 3.2 ★ Por qué el método de conteo de 2026 se queda en paridad (Probado, elemental)

Para residuo prescrito `c` mod `q`, `1[d ≡ c] = q^{−1} Σ_{j∈Z_q} ω^{j(d−c)}`. Expandiendo
`Π_{v∈S}` aparece `Σ_{v∈S} j_v d_S(v) = Σ_{uv∈E(S)} (j_u + j_v)`. Para que el término de
autointeracción se anule **en todo grafo** (que es lo que permite sumar `T` vértice por
vértice y llegar a la forma producto de GHZ) hace falta `j_u + j_v ≡ 0` para toda arista de
`G[supp j]`, o sea `j` constante en cada componente con `2j ≡ 0`. ⟹ **sólo los caracteres de
2-torsión factorizan**: la identidad de GHZ ve la paridad y nada más, para todo `q`.
Lo mismo a orden 2 (lift a mod 4): `bit₁(d_S(v)) = C(d_S(v),2) mod 2` y
`Σ_{v∈T} C(d_T(v),2)` = número de cerezas de `T`, que **no** es par. Es el muro de Gallai en
forma de conteo. **ENTIERRO** (de la extensión directa de GHZ a `q ≥ 3`); no es un entierro del
conteo en general.

⚠ Subproducto, fuera de #82: la cancelación sí vale para hipergrafos **`k`-uniformes con `k`
par** (`Σ_v deg_T(v) = k·e(T)`), así que GHZ debería dar «sub-hipergrafo inducido lineal con
todos los grados impares» para 4-uniformes. Para 3-uniformes (el que pide el lift a mod 4)
falla. No lo desarrollo.

---

## 4. Rutas propuestas fuera de la familia Ramsey

### 4.1 ★ Ruta O1-A: #82 ⟺ CONTEO de regulares (Probado, elemental) + programa tipo GHZ

Sea `N(G) = #{U ≠ ∅ : G[U] regular}` y `L(G) = log₂ N(G) / log₂² n`.

**Proposición (Probado).** `f(n)/log n → ∞  ⟺  min_{|G|=n} L(G) → ∞`. Además
`F(G) ≤ K log₂ n ⟹ L(G) ≤ K`.

*Prueba.* (⇐ y la cota) `N(G) ≤ Σ_{t ≤ F(G)} C(n,t) ≤ n^{F(G)}`, luego
`F(G) ≥ log₂ N(G)/log₂ n = L(G) log₂ n`.
(⇒) Supersaturación: si `m ≥ N_{≥t}`, todo `m`-subconjunto contiene un regular de tamaño
`t' ≥ t`, y cada regular de tamaño `t'` está en `C(n−t',m−t') ≤ C(n−t,m−t)` de ellos, así que
`N(G) ≥ C(n,m)/C(n−t,m−t) ≥ (n/m)^t`. Si #82 vale, `N_{≥t} = 2^{o(t)}`; con `t` máximo tal
que `N_{≥t} ≤ √n` se tiene `t = ω(log n)` y `N(G) ≥ n^{t/2} = 2^{ω(log² n)}`. ∎

**Por qué vale la pena aunque sea elemental.** Convierte #82 en una cota **inferior de
conteo**, que admite promedios (Jensen, entropía, funciones generatrices, medidas tilteadas)
sin tener que exhibir el regular. Es exactamente el cambio que en 2026 movió la constante de
paridad de `10^{−4}` a `0,0958` (GHZ). Ramsey solo da `L ≳ 1/16` (supersaturación de
homogéneos), así que cualquier argumento de conteo que dé `L → ∞` **sale de la familia
Ramsey por construcción**: cuenta regulares no homogéneos.

**Lo que el conteo NO puede hacer (para no repetir errores).** Si `μ` es uniforme sobre
`t`-subconjuntos de todo `V`, en el modelo AKS/DM `P(G[U] regular) ≈ e^{−Θ(t²)}` y la
supersaturación ingenua se queda en `t = O(log n)`; el conteo grande vive en **ventanas de
tipo** (DM Lema 2.4). O sea: la medida tiene que adaptarse al grafo — que es el programa
type-based de Ariel (arXiv:2608.08169). La ruta O1-A **no** reemplaza eso; le cambia la
moneda: en vez de «existe un regular en la ventana», «la suma sobre ventanas de
`C(|W|,t)·P_W(regular)` es `2^{ω(log² n)}`», que es aditiva sobre ventanas y por eso tolera
que ninguna ventana sola alcance.

**Primer test (criterio fijado ANTES de medir).**
- Objeto: `L(G)` exacto por enumeración de subconjuntos (`n ≤ 24`) en los minimizadores de F
  de O2 (`codigo/equipo_2026-10-07/O2_extremales/`), contra `G(n,½)`, Paley y el modelo DM
  §2 (`a_i ~ U[0,2;0,8]`), **estratificado por n** (regla Simpson).
- Pregunta: ¿los minimizadores de F son también minimizadores de `N`? Criterio: si en cada
  `n` el rango de Spearman entre `F` y `N` sobre ≥ 30 grafos es `≥ 0,7`, la moneda «conteo»
  sigue a la moneda «F» y vale invertir en la cota de conteo; si es `< 0,3` en ≥ 2 de 3
  tamaños, los extremales de conteo son otros grafos y el conteo es una relajación floja
  (se archiva la ruta).
- ⚠ A `n ≤ 24`, `log₂² n ≤ 21`: `L` en sí no se lee (trampa del m chico); sólo la
  correlación de rangos.

### 4.2 Ruta O1-B: el primer bit con etiquetas libres (GHZ/Ai et al.) como peldaño 2 → 4

El peldaño `2 → 4` (PT Conj 7.2) pide, dentro de un testigo de paridad `U₀`, un `R` con
condiciones mixtas: `d_R(v)` par (bit 0) y `C(d_R(v),2) ≡ τ(v)` (bit 1) con `τ` dependiente
del vértice (repo: L1 de `idea_crossover_modular.md`). Lo que 2026 aporta y nadie usó:
`f_oe` lineal **para el peor etiquetado** (GHZ, AGGHY). Propuesta concreta: **iterar `f_oe`
sobre el grafo de cerezas**. Bit 1 de `d_S(v)` = paridad del grado de `v` en el grafo
`G^{(2)}_S` («`v~w` si tienen un número impar de vecinos comunes en `S`») a corrección lineal
— hay que escribirlo con cuidado; si la reducción del bit 1 a una paridad **de grafo**
(no de hipergrafo) con etiquetas prescritas vale en `U₀`, GHZ la cierra con pérdida
constante. **Abierto**; el primer test es exacto y barato: en grafos chicos, verificar si
`bit₁(d_S(v)) ≡ d_{G'}(v) + λ(v) mod 2` para algún grafo `G'` y etiqueta `λ` **que no
dependan de `S`** (falso en general por §3.2; la pregunta es si es cierto restringido a
`S ⊆ U₀` con `U₀` un testigo de paridad). Si falla con testigo explícito a `n ≤ 10`, se
entierra en el día.

### 4.3 Entierro chico para el frente de C1: la igualación por borrado no pasa `log n`

El Lema 2.3 de Liu–Zeng (igualar los grados de un bloque regular `X`, `|X| = k`, borrando
vértices externos) cuesta `c₁(k−1)·b` con `c₁(d) ≤ 3(2d+1)^d`. **Cota inferior (Probado salvo
la asintótica)**: las trazas `w_v ∈ {0,1}^d ∪ −{0,1}^d` (`d = k−1`) son simétricas; si `d+1`
de ellas tienen núcleo de dimensión 1, el primitivo del núcleo da un multiconjunto
zero-sum **minimal** `Z`, y un host con trazas `Z∖{w₀}` tiene `z = −w₀` (`b = 1`) y **la
única** sub-colección con suma `z` es todo `Z∖{w₀}`. Medido (`O1_steinitz_kernel.py`,
minimalidad verificada exhaustiva a `d ≤ 6`, y por núcleo 1-dim en general):

```
k        3   4   5   6    7    8    9
|Z| ≥    3   5   9   17   33   53   124        (búsqueda aleatoria, cota inferior)
```

Crece como `≈ 2^{k−2}` en el rango medido (por Cramer, asintóticamente hasta el máximo
determinante `{0,1}`, `d^{Θ(d)}`: **heurística**, no probada). ⟹ igualar por borrado un bloque
de `k = Θ(log n)` puede costar `≥ n^{Θ(1)}` vértices, y `k > log₂ n` ya no cabe en el host.
**La herramienta Girão–Popielarz/Liu–Zeng no escala a la escala de #82.** Útil para C1 como
filtro: una interfaz que se arregle «borrando afuera» tiene costo exponencial en su tamaño en
el peor caso de trazas.

---

## 5. Respuestas a la pizarra (resumen)

- **C2** (χ por 2-rango): Godsil–Royle 2001, publicado (§1.7).
- **C2** (ternas XOR-clique, `6T₁ ≤ nF²`): no encontré antecedente; el mecanismo es el de
  grafos de Cayley sobre `F₂^r` (uniones de coclases de `⟨r_x⟩`). No lo marco publicado ni
  inédito.
- **C1** (probabilidad de regularidad densa): DM Lema 2.2 (leído) con `λ = ½`:
  `P(G(t,½) es t/2-regular) = Θ(1)·(C(t−1,t/2)·2^{−(t−1)})^t = exp(−(t/2) ln t + O(t))`.
  Contigüidad de subgrafos inducidos de regulares densos con `G(t,½)`: McKay 2011 (Thm 7,
  arXiv:1002.3018), ya archivado en el repo (`vara_rutaA_mckay_2026-08-27.md`).
- **C1** (bisección regular dentro de regulares): la noción es «perfect 2-coloring /
  partición equitativa con partes iguales»; nadie trata su **disponibilidad** bajo F chico.
- **COORD ronda 2** (antecedente del injerto): las uniones disjuntas aparecen en la literatura
  sólo como construcciones de **cota superior**: Fajtlowicz et al., `p−1` copias de `K_{p−1}`,
  y DM v3 §4, uniones de `C_r[K_s]` (leído, líneas 740–811 del `.txt`). Su uso como
  **reducción** (una propiedad universal en `K` equivale a #82 por `G⊔R` o `G⊔Ḡ`) no aparece
  en ningún lado. Ternas XOR-clique: tampoco hay antecedente en Alon–Zheng ni en Tsang
  (inducidos de Cayley sobre `F₂^n`, que tratan grado máximo, no regularidad).

## 5bis. Primeros tests de las dos rutas (07/10, segundo tramo)

### Ruta O1-B (bit 1 lineal en `U₀`) — **ENTIERRO, Probado + Medido**

Test: `codigo/equipo_2026-10-07/O1_bit1.py` (eliminación gaussiana sobre F₂, relajación por
vértice con `G'` NO simétrico, `U₀` = testigo par máximo exhaustivo, `S` sobre todos los
sub-testigos pares de `U₀` que contienen a `v`). `G(n,½)`, semilla 82:

```
n = 8: 19/40 grafos con vértice no lineal   n = 9: 22/40   n = 10: 29/40
```

Testigo `n = 8` verificado por fuerza bruta independiente (`O1_bit1_chk.py`, enumera las 64
formas lineales, sin álgebra): `v = 1, 2, 4, 6` tienen **0** soluciones. `O1_bit1.log`.

**La obstrucción es un `K₄` (Probado, elemental).** Si `{v,a,b,c} ⊆ U₀` es un `K₄`, los
conjuntos `{v}`, `{v,a,b}`, `{v,a,c}`, `{v,b,c}` son testigos pares (`K₁` y triángulos). El
bit 1 de `v` vale `0, 1, 1, 1`. Una forma `Σ g'_u x_u + λ` da `λ = 0` y luego
`g_a+g_b = g_a+g_c = g_b+g_c = 1`, cuya suma es `0 = 1`. ∎ Como todo `U₀` lineal en un grafo
con `hom` chico contiene `K₄`, la reducción del bit 1 a una paridad de grafo con etiquetas
fijas **muere en todo host relevante**. Lo que queda en pie para el peldaño `2 → 4` es lo de
§3.2: el bit 1 es cuadrático (cerezas) y GHZ/AGGHY no lo alcanzan. El lift necesita una
herramienta para **paridades de hipergrafo 3-uniforme**, que hoy no existe.

### Ruta O1-A (conteo `N(G)`) — **Medido, zona intermedia del criterio: ni sigue ni se archiva**

Test: `O1_conteo.jl` (enumeración exhaustiva de `2^n` subconjuntos, sin paquetes). Criterio
fijado antes: Spearman`(F,N) ≥ 0,7` en cada `n` ⟹ seguir; `< 0,3` en ≥ 2 de 3 `n` ⟹ archivar.
Grafos: `G(n,½)` (40 a `n ≤ 18`, 30 a `n = 20`) + los minimizadores de O2 disponibles.

```
n     #    Spearman(F,N) todos   sólo gnp
14    40         0,429             0,429
16    47         0,698             0,483
18    41         0,278             0,216
20    34         0,472             0,329
```

Un solo `n` por debajo de 0,3 ⟹ **zona intermedia: no se cumple ninguna de las dos reglas**.
Observación hecha después de ver los datos (no entra al criterio): los minimizadores de F de
O2 tienen el `N` **más bajo o casi** de su `n` (`n=16`: 517–536 contra un mínimo gnp de 575;
`n=18`: 871 contra 916; `n=20`: 1251–1301, los dos más bajos). ⚠ Ojo con dos cosas: el
recocido de O2 desempata por `N_F` (cuántos regulares de tamaño máximo hay), que no es `N`
pero se le parece; y a `n ≤ 20` el `N` lo dominan los conjuntos de tamaño `≤ 4` (los
`C(n,2)` pares son todos regulares), así que mide sobre todo densidad local de triángulos y
`K₄`/`2K₂`/`C₄`. **Próximo test (fijado ahora):** recalcular con `N_{≥5}` (sólo `|U| ≥ 5`)
sobre ≥ 30 minimizadores de O2 por `n` contra ≥ 30 gnp, y aplicar el mismo criterio de
Spearman. Sin minimizadores en cantidad, este test es de O2.

## 5ter. Ronda 2: estructura aditiva de las filas y halving con ventaja que tiende a 0 (07/10, 20:35–21:15)

Ubicación en el cuadro de COORD 21:00: §A y §B son el eslabón **(i)**, §B ataca el
eslabón débil (banda `h > 0`), §C es contexto para **(ii)**.
Notación: `r_v ∈ F₂^V` fila completa; `T = T0+T1` ternas con `r_x+r_y+r_z = 0` (triángulos o
independientes, C2); `C3(h)` = ternas con `|r_x⊕r_y⊕r_z| ≤ h`, y `C3^{Δ∅}(h)` su parte
triángulo/independiente (las únicas que pueden volverse exactas en un inducido).

### A. Lo que da la hipótesis Ramsey SOLA: `T ≤ n^{2−1/146}·hom^{O(1)}` (Probado módulo citas leídas; sin gate)

Literatura: **no encontré a nadie que acote soluciones de `x+y+z = 0` entre filas de
adyacencia** (ni Bukh–Sudakov, ni Kwan–Sudakov, ni JKLY, ni Long–Ploscaru: todos trabajan con
**pares**, vía `|N(x)ΔN(y)|`). Lo más cercano es Bukh–Sudakov Lema 2.2 (leído el 22/08,
`GATE3_cerrado` §1c): `hom ≤ C log n` ⟹ existe un inducido `c`-diverso de orden `8^{−K}n`,
donde para cada `x` hay a lo sumo `n^{1/5}` vértices `y` con `|N(x)ΔN(y)| < cn`. Son pares a
distancia chica. Para ternas exactas sirve de poco, porque `|r_x+r_y| = |r_z| ≈ deg z`.

Lo que sí se arma con piezas leídas en fuente:

```
Schoen / Reiher–Schoen (arXiv:2308.10245, Thm 1.1, leído):  E(A) ≥ |A|³/K  ⟹  ∃ A₁ ⊆ A,
      |A₁| ≥ Ω(|A|/K),  |A₁ − A₁| ≤ O(K⁴|A₁|).
Liao (arXiv:2404.09639, Thm, leído; GGMT arXiv:2311.05762 con 2K¹²):  A ⊆ F₂ⁿ, |A+A| ≤ K|A|
      ⟹ A cubierto por ≤ 2K⁹ trasladados de un subespacio H con |H| ≤ |A|.
Godsil–Royle (JCTB 81, 2001): 2-rango 2r ⟹ χ ≤ 2^r + 1.
```

**Proposición A.** Para todo grafo `G` sin vértices aislados,
`T0+T1 ≤ C·n^{2−1/146}·hom(G)^{3+1/73}`.

*Prueba.* Filas iguales ⟹ vértices no adyacentes ⟹ multiplicidad `μ ≤ α ≤ hom`. Una terna
exacta con dos filas iguales fuerza una fila nula (vértice aislado); sin aislados, las tres
filas son distintas y `T ≤ μ³·T(A)`, con `A` el conjunto de filas distintas. Si
`T(A) = |A|²/K₀`, las soluciones ordenadas son `6T(A) ≤ √(|A|·E(A))`, luego
`E(A) ≥ 36|A|³/K₀²`. Schoen da un `A₁` con `|A₁| ≳ |A|/K₀²` y duplicación `K' ≲ K₀⁸` (en
`F₂`, `A−A = A+A`). Liao da un trasladado `t+H` con `|H| ≤ |A₁|` que contiene un conjunto `B`
de `≥ |A₁|/(2K'⁹)` filas. Tomando un vértice por fila de `B`, las filas de `G[B]` son
proyecciones de vectores en `t+H`, así que `rank_{F₂} A(G[B]) ≤ log₂|A₁| + 1`. Por
Godsil–Royle, `α(G[B]) ≥ |B|/(√(2|A₁|)+1) ≳ √|A|/K₀^{73}`. Entonces `hom ≥ α(G[B])` fuerza
`K₀ ≳ (√|A|/hom)^{1/73}`. ∎

**Lectura.** Bajo Ramsey sola, `T = O(n^{2−δ})` con `δ = 1/146`. Es lo máximo que da la
combinatoria aditiva: BSG y PFR sólo actúan con **densidad de ternas `≥ |A|²/poly`**. El blanco
común `T ≤ n·poly(F)` vive en el **régimen ralo**, donde los teoremas de estructura no dicen
nada: un conjunto con `n^{1+ε}` ternas puede ser una unión de `n^{1−ε}` subespacios chicos.
⟹ **cualquier cota `n^{1+o(1)}` tiene que usar F (o algo más fino que Ramsey)**. Eso
confirma que los mecanismos de C1/C2 (ensamblar regulares exactos) son la herramienta
correcta, y no un rodeo.

★ **Pero el mismo cálculo dice algo sobre el régimen ralo.** Un trozo de `s` vértices cuyas
filas viven en un subespacio de dimensión `D` tiene, por Godsil–Royle, `α ≥ s/2^{D/2+1}`.
Ramsey obliga entonces a `D ≥ 2log₂ s − O(log log n)`, y un trozo «genérico» así tiene del orden
de `s³/2^D ≈ s·polylog` ternas. ⟹ **heurística (no probada)**: bajo Ramsey sola podría valer
`T ≤ n·polylog(n)`. El candidato natural a testigo extremal son puntos aleatorios de
`Sp(2r,2)` con `2^{2r} ≈ n²/polylog`. Ahí `T ≈ n·polylog` y la cota de Godsil–Royle es
`α ≳ polylog^{1/2}`. **Nadie sabe si esos grafos son `K`-Ramsey**: es la pregunta Rank-Ramsey
sobre `F₂` (Beniamini–Linial–Shraibman, arXiv:2405.07337, la estudian sobre `R`; leído el
abstract). Es un arranque concreto para el adversario de O2.

### B. ★ Lema de restricción aleatoria: de ceros exactos a la banda `h` (Probado, elemental; sin gate)

**Lema B.** Supongamos que una cota `T(G') ≤ Φ(|G'|, G')` vale para **todo** grafo `G'`, con
`Φ(s, G')` lineal en `s` y monótona por inducidos (por ejemplo `s·α·F/6` o `s·F²/6`). Entonces,
para todo `G` y todo `h ≥ 2`, `C3^{Δ∅}(h)(G) ≤ 4h³·E[Φ(|S|, G[S])]`, con `S` el conjunto que
resulta de tomar cada vértice con probabilidad `1/h`. En particular:

```
C2 (gateado por C1):  6T1 ≤ n·α·F         ⟹   C3^{Δ}(h) ≤ (2/3)·h²·n·α·F
C2 candidato:         6(T0+T1) ≤ n·F²     ⟹   C3^{Δ∅}(h) ≤ (2/3)·h²·n·F²
Prop. A (Ramsey sola)                       ⟹   C3^{Δ∅}(h) ≤ C·h^{1+1/146}·n^{2−1/146}·hom^{O(1)}
```

*Prueba.* Sea `{x,y,z}` un triángulo o un independiente con `e = r_x⊕r_y⊕r_z` y `|e| = w ≤ h`.
En las coordenadas `x,y,z` vale `e = 0` (por ejemplo `e(x) = [xy]+[xz] = 0`), así que
`supp(e) ⊆ V∖{x,y,z}`. En `G[S]` las filas son las restricciones a `S`. La terna es **exacta**
en `G[S]` si y sólo si `x,y,z ∈ S` y `S ∩ supp(e) = ∅`, cosa que pasa con probabilidad
`p³(1−p)^w ≥ p³(1−1/h)^h ≥ p³/4`. Además una terna exacta de `G[S]` conserva su tipo
(triángulo/independiente). Luego `E[T(G[S])] ≥ C3^{Δ∅}(h)·p³/4`, y la hipótesis da
`E[T(G[S])] ≤ E[Φ(|S|,G[S])] ≤ Φ(pn, G)`. ∎

**Lectura para el cuadro.** Esto **paga la aproximación de la banda con un factor `h²`**, sin
ensamblar nada aproximado. Todo bound exacto que valga «para todo grafo» se transfiere en caja
negra, y pasa el filtro del injerto porque vale para todo grafo. Es el mismo orden que el paso
de C2 de las 20:06 (`O(nF²(h+1)²)`), por otro mecanismo: sirve de chequeo cruzado. **Límites**:
(1) no toca P3 ni `K2+K1`, que nunca son exactas en un inducido; esa parte queda con C2.
(2) Sirve si el `h*` que pida C3 es chico (`polylog`, o `n^{o(1)}` con `n·poly(F)`). Si el
término del halving depende de distancias de pares de orden `Θ(n)`, como sugiere el filtro de
C3 de las 20:03 (`q = (B²1 − z̄z)/4`), el factor `h²` vuelve trivial la cota y la banda no es
el objeto correcto. **Lo que decide es el `h*` de C3.**

### C. Halving con ventaja que tiende a 0: precedentes (Leído)

- **Erdős–Szemerédi 1972**, versión con dependencias explícitas de Liu, arXiv:2602.03865,
  Thm 1, leído: para `0 < C ≤ 0,01`, `n ≥ 3`, `2 ≤ k ≤ n/(3C)`, si `e(G) ≥ (1−1/k)C(n,2)`
  entonces `hom ≥ C·k·log n/log k`. Contrarrecíproco: `hom ≤ L log n` ⟹ toda parte lineal
  tiene densidad `≥ ε_L ≈ 1/(L log L)`. Es el `q = Ω(1/(C log C))` de `lem:E0` en Gate 3. Es
  **el** precedente canónico de una ventaja que depende del parámetro de clase y tiende a 0.
  Su balance es `L·ε_L ≈ 1/log L → 0`, o sea que la desigualdad clásica queda **un `log L`
  por debajo** de un requisito del tipo `L·ε_L → ∞`. ⚠ Su «ventaja» es desviación de densidad,
  no retención por paso: el mapeo a la retención `(1+ε_L)/2` de C3 **no está escrito**.
- **CGMS 2023** (Campos–Griffiths–Morris–Sahasrabudhe, `R(k) ≤ (4−ε)^k`) y Gupta–Ndiaye–
  Norin–Wei (`3,8^k`): una ventaja **constante** en el algoritmo del libro da una mejora
  **constante** de `½log₂n`. Con ventaja `ε → 0` y sin autorreferencia, la ganancia es
  `1+O(ε)`. ⟹ el único modo de que `ε_L → 0` alcance es la **autorreferencia** de la parada de
  C3 (la ventaja se compra con la hipótesis `F ≤ L log m`). No encontré precedente de una
  parada autorreferente de ese tipo que funcione: Erdős–Szemerédi es el más cercano y queda
  corto por `log L`.
- **Fox–Sudakov** («Induced Ramsey-type theorems», arXiv:0706.4112) y Erdős–Hajnal: son
  incrementos de densidad con pérdida chica en clases con un inducido prohibido. Ahí la ventaja
  es **constante** en la clase. Bajo F chico no hay subgrafo prohibido fijo, así que no aplican
  directamente.

## 5quater. Ronda 3 (07/10, 21:20–): gate de la banda de C2 y el mapeo densidad → retención

### (a) GATE de `C2_banda_pesos.md` (Lema 1, Lema 2/MATCH, BAND+) — **0 bloqueantes, 0 graves**

**Lectura línea por línea.**
- **Lema 1.** En `V₀` cada arista interna es una discrepancia con `b`, así que el grado interno
  es `≤ h` y se colorea con `h+1` colores. En `V₁` la diagonal ya gasta una discrepancia, así
  que el complemento tiene grado `≤ h−1`. Correcto, y es **ajustado**: el instrumento lo alcanza
  con igualdad en `co-mK_k`.
- **Lema 2.** `v ∉ E_j` vale para las parejas elegidas por la independencia en el grafo de
  conflictos. Entonces `A_{vy_j} + A_{vz_j} = A_{xv} = 1`, y como los dos bits son 0/1 da
  exactamente un vecino por pareja. El grafo de conflictos es `2h`-degenerado, porque cada
  `E_i` toca `≤ h` parejas disjuntas. Correcto. Los errores en las puntas propias (P3, `b = 0`)
  no molestan, como dice C2.
- **BAND+.** `Δ(H_{x,b}) ≤ B_h` porque `z` está en la bola de centro `r_x⊕r_y`. Un matching
  maximal cubre todas las aristas por sus puntas. Cada triángulo se cuenta 3 veces y cada P3
  una sola vez (en su centro: desde una punta, el otro extremo no es vecino). Correcto.
- **Complemento.** `ē_S = 1_V + 1_S + e_S`. Correcto.

**Instrumento propio** (`codigo/equipo_2026-10-07/O1_gate_banda.jl`; no importa nada de C2).
Recalcula desde las definiciones `F, α, ω` exactos por enumeración y `C_{3,j}(h)` para todo
`h`. Verifica el Lema 1 sobre centros (filas, XOR de pares y 64 aleatorios) para `h ≤ 4`.
Construye el Lema 2 y verifica la regularidad grado por grado: matching greedy, grafo de
conflictos, coloreo por degeneración con chequeo de `≤ 2h+1` colores. Verifica BAND+ en todo `h`.

```
corpus: 96 G(n,p) (n = 8..14, p = 0,3/0,5/0,7), Paley 5/13, mK_k y co-mK_k (4 pares),
        3 G ⊔ Ḡ, 12 recocidos adversariales (n = 10, 12; h = 1, 2, 3) que MAXIMIZAN 3C33/rhs
fallas: 0 / 121 grafos
máximas razones: 3C33/rhs = 1/3 (co-3K4, co-3K5) · C32/rhs = 0,002 · bola/B_h = 1 (ajustado)
                 2p/((2h+1)F) = 2/3 · C33(h)/[(2/3)h²nαF] (Lema B de O1) = 0,052
```

Comparación con mi Lema B (restricción aleatoria). Las dos cotas valen y son del mismo orden
`h²·n·F²`. La mía tiene mejor constante cuando `α ≪ F` (`3C33 ≤ 2h²nαF` contra
`n(2h+1)F·B_h ≈ 4h²nF²` para `ω ≈ α ≈ F`), pero sólo cubre triángulos/independientes y pide
`h ≥ 2`. La de C2 cubre P3 y es constructiva. En el corpus ninguna de las dos se acerca a
saturar a `n` chico. ⚠ Alcance: `n ≤ 15`, adversario corto (1500 pasos). Valida la prueba,
no la asintótica. **Veredicto: la prueba de C2 sobrevive; la etiqueta queda en «prueba
escrita + gate de un agente (O1)».**

### (b) Mapeo ventaja de densidad → retención, y dónde paga F — **ENTIERRO con número**

⚠ **Corrección a mi entrada de 21:15.** El «un `log L` corto» estaba medido en la moneda `ε`
(densidad). En la moneda que usa la parada de C3 (`a_L = 1 − log(1/ρ_L)/log(1/θ_L)`, pide
`L·a_L → ∞`) el balance es otro, y el déficit **no es un `log L`: es todo el `ω(1)`**.

**Diccionario.** Una cadena con «unidades de progreso» (una vértice homogéneo, o una mitad de
spread) y retención `ρ` por unidad deja `n·ρ^P` vértices tras `P` unidades. En la cadena de
spread de C3, `P = log₂ n`, `θ = ½` y `a = log₂(1+ε)` con `ρ = (1+ε)/2`, o sea
`a ≈ ε/ln 2`: **lineal en `ε`**.

**Erdős–Szemerédi como paso** (Liu, Thm 1). Con desbalance `ε = 1/k`, la cadena greedy de
Erdős–Szekeres retiene `1−ε` por vértice homogéneo **si el desbalance fuera hereditario**, y
daría `hom ≳ log n/ε`. El teorema real da `log n/(ε log(1/ε))`. La pérdida `log(1/ε)` es el
precio de que el desbalance no se hereda (en la prueba entra vía `R(s,t) ≤ C(s+t,s)` con
`t ≈ ks`, o sea Ramsey asimétrico). Su contrarrecíproco en la clase `hom ≤ L log n` es la
cota de balance `ε_L ≈ c/(L log L)`.

**Mapeo a la parada de C3.** Si una ventaja de densidad entrara linealmente en la retención
del halving (`ρ_L = (1+c·ε_L)/2`, que es lo más favorable: nadie escribió un mecanismo
densidad → spread), entonces:

```
fuente de ε_L                         ε_L             L·a_L
Ramsey (ES/Liu, contrarrecíproco)     c/(L log L)     ≈ c/(ln2·log L) → 0
F paga EXACTAMENTE el log L           c/L             ≈ c/ln2 = Θ(1)  (acotado: NO alcanza)
lo que pide C3                        ≫ 1/L           → ∞
```

**Lo que haría falta en el canal de densidad es superlineal, y eso ya implica #82 (Probado,
injerto por unión disjunta).** Para `L·a_L → ∞` hace falta que la clase `F ≤ L log m` fuerce
densidad `≥ ε_L` con `L·ε_L → ∞`. Equivalentemente, un «ES para F»:
`e(G) ≤ n²/k ⟹ F(G) ≥ Φ(k)·log n` con `Φ(k)/k → ∞`. Tomemos cualquier `H` de orden `m` y
`G = k` copias disjuntas de `H`. Entonces `n = km` y `e(G) ≤ n²/(2k)`. Además
`F(G) ≤ k·F(H)`, porque un regular inducido de `G` es una unión de regulares del mismo grado,
uno por copia. Luego `F(H) ≥ (Φ(k)/k)·log n ≥ (Φ(k)/k)·log m`, y con `k → ∞` lentamente esto
es `F(H) = ω(log m)` para todo `H`: **#82**. ∎
⟹ **el canal «ventaja de densidad» da a lo sumo `L·a_L = O(1)` salvo que se pruebe algo que
ya implica #82.** Lo más que F puede pagar en este canal es exactamente el `log L` (pasar de
`1/(L log L)` a `1/L`). Eso lleva a `L·a_L = Θ(1)` y **no alcanza**. Además ese «ES-F sin
log» (`Φ(k) = ck`) no está probado. Es consistente con el injerto (`F(H) ≥ c log m` es
Ramsey), pero no lo encontré en la literatura.

**Dónde puede pagar F, entonces.** No en la densidad, sino en algo que **se acumula entre
pasos** y que Ramsey no ve: la localización anclada por grados de C3 (`q = A(d − d̄1)`, sus
dos hosts `n = 6` con el mismo perfil `C3(h)` y distinto `q`). La regla que deja este
entierro, para cualquier candidato a ventaja `ε_L` cuya fuente sea un enunciado de un paso
«estadístico ≤ ε ⟹ F ≥ Φ(ε)·log n»: **ver cómo escala el estadístico bajo `k` copias
disjuntas**, sabiendo que `F` escala a lo sumo por `k`. La densidad se **diluye** (`÷k`), y
por eso sólo sirve con `Φ` superlineal, que ya es #82. Un estadístico **invariante por
copias** (como el `q = A(d − d̄1)` de C3, o el spread) **no cae bajo esta obstrucción**, aunque
tampoco queda validado por ella. ⚠ El paso de halving en sí es invariante por copias (el paso
en `kH` es el de `H` copiado). La obstrucción es sobre la **fuente** de la ventaja, no sobre
el paso.

## 5quinquies. Ronda 4 (COORD 22:00): asortatividad de grados — literatura y ENTIERRO de la forma global

Estadístico de COORD: `A(G) = Σ_{uv∈E} f_u f_v / Σ_v f_v²`, con `f = d − d̄`
(`= f^T A f / (2 f^T f)`).

### Literatura (leída)

- **Nadie acota la asortatividad bajo Ramsey; lo que hay va en contra.** Kwan–Sah–Sauermann–
  Sawhney (arXiv:2208.02874, §3.1, leído) descomponen `e(G[U]) = E + L + Q`. La parte lineal
  `L` tiene coeficientes `e_v + deg(v)/2` y `Q = ¼Σ_{uv∈E} x_u x_v` con `x = ±1`; además
  `Cov(L,Q) = 0`, `Var L ≍ n³` y `Var Q ≍ n²`. **La asortatividad es `Q` evaluada en la
  dirección de los grados.** Su ejemplo explícito de que no hay CLT local (Thm 1.5 y
  comentario siguiente) es **`G(n,¼) ⊔ G(n,¾)`, que es `C`-Ramsey y tiene `A ≈ +n/4`**
  (medido abajo). ⟹ **bajo Ramsey sola la asortatividad puede ser lineal en `n`,
  incondicionalmente.** Ellos lo resuelven con una **dicotomía de estructura aditiva de la
  sucesión de grados** (RLCD, Def. 4.11 y Lema 4.12): o los grados están desestructurados, o
  se parten en «buckets» de grado casi igual, y se condiciona por bucket.
- **Bukh–Sudakov, JKLY, Long–Ploscaru**: hablan de **cuántos** grados distintos hay, no de su
  correlación a lo largo de las aristas. **Kwan–Sudakov** (arXiv:1712.05656, l. 194–204,
  leído): «para la mayoría de los pares `u,v`, los grados `d_U(u)` y `d_U(v)` hacia un `U`
  aleatorio no están muy correlacionados». Esa covarianza es la de **codegree**
  (`|N(u)∩N(v)|·p(1−p)`), no asortatividad.
- **Modelos de las cotas superiores**: el aditivo de AKS/DM (`p_ij = (a_i+a_j)/2`) es
  **neutro** a primer orden (`Σ p_uv f_u f_v ∝ Σ(a_v − ā) = 0`; medido `−0,1..−0,3`). El
  logístico de DM v3 (`σ(c + x_i + x_j)`) tiene el **signo de `σ''(c)`**: es asortativo si la
  densidad es `< ½` y disasortativo si es `> ½`, y crece con `n`. Los dos tienen `F ≍ √n`:
  no están en la clase.

### ENTIERRO (Probado + Medido): ninguna cota de `|A|` en función de `L` sola vale bajo `F ≤ L log m` salvo que ya valga #82

Dado cualquier `G` con `F(G) ≤ K log n`, sean `H₁ = G ⊔ Ḡ` y `H₂ = H₁ ⊔ co(H₁)`. Entonces
`F(H₂) ≤ 2F(H₁) ≤ 4F(G)` (dilución, ya probada en el repo).

En `H₁`, con `g = d − (n−1)/2` sobre `G`, vale
`Σ_{E(H₁)} f f = ((Σg)² − Σg²)/2`, o sea `A(H₁) ≈ −¼` si `G` está balanceado.

En `H₂` las dos mitades tienen grados medios `≈ n/2` y `≈ 3n/2`, y `A(H₂) ≈ +N/8` con
`N = 4n`. El complemento da `A(co H₂) ≈ −N/8`, con el mismo `F`.

```
O1_asort.py (predicciones escritas antes de correr; G = G(n,½) como relleno, el estadístico no depende de F):
n      G(n,½)   G⊔Ḡ     H2 (N/8)        co(H2)    G¼⊔G¾ (n/4)    aditivo   logíst c=−1 / +1
200    −0,65   −0,25   +99,3 (100)     −99,8     +48,9 (50)     −0,11     +3,6 / −3,5
400    +0,11   +0,18   +199,3 (200)    −199,8    +98,8 (100)    −0,11     +7,4 / −5,4
800    −0,31   −0,24   +399,3 (400)    −399,8    +199,0 (200)   −0,34     +11,1 / −13,1
```

⟹ Si #82 fallara, la clase `F ≤ 4K log m` tendría hosts con `A = +Θ(m)` y con `A = −Θ(m)`.
**Cualquier enunciado «`F ≤ L log m ⟹ |A| ≤ φ(L)`» (o una cota de un solo signo) implica
#82.** La asortatividad es invariante por copias, como dijo COORD, pero **no por
dilución/complemento**. Ese es el filtro que le faltaba.

### Qué estadísticos predice la literatura que sobreviven (la regla de copias, extendida)

Bajo F chico la clase es cerrada, con cambio constante de `L`, por: **copias** (`L → kL`),
**complemento** (`L` igual), **dilución `G⊔Ḡ`** (`L → 2L`) y **`G ⊔ (G∨G)`** (`L → 3L`, C3).
Un estadístico útil para (ii) tiene que ser **invariante, o controlado, bajo las cuatro**.

- Mueren: la densidad (la diluyen las copias), la asortatividad global y la desviación de
  grados (`H₂`). También las propiedades Ramsey-típicas de la literatura (riqueza de
  Kwan–Sudakov, diversidad de Bukh–Sudakov, densidad de Erdős–Szemerédi): las rompe la unión
  disjunta. Un `W` dentro de una copia tiene `N(v)∩W = ∅` para todo `v` de las otras copias.
  Coherente con que la clase Ramsey no es cerrada por copias (`α` suma).
- Candidato que sobrevive: **la versión centrada localmente**, que es lo que hace KSSS al
  condicionar por buckets. Por ejemplo, la energía de Dirichlet de los grados
  `Σ_{uv∈E}(d_u − d_v)²` normalizada por `Σ d_u f_u²`, o la asortatividad con `f` centrado
  en la media de grado de **cada componente / bucket**. En `H₂` vale `≈ −¼` por bucket.
  ⚠ Bucket por grado no alcanza solo: dos componentes con rangos de grado contiguos dentro
  del mismo bucket vuelven a dar `Θ(n)`. **El centrado tiene que ser por vecindad**
  (`f_u − (Af)_u/d_u`, o por componente), no por valor de grado.
  ⟹ **Pedido para C3**: el estadístico anclado mínimo tiene que estar centrado por vecindad o
  por componente. Si no, cae por `H₂`.

## 5sexies. Ronda 5 (COORD, filtro de 4 operaciones): GATE del selector Σ de C3

Objeto: `C3_estadistico_anclado_minimo.md` (`f, q = Af, λ = Q/V`, `r = q − (V/m)1 − λf`,
`Σ = (|λ|/s − range(r)/s²)/max(1, |λ|/s)`). Instrumento **propio**
`codigo/equipo_2026-10-07/O1_gate_selector.py`, con aritmética racional **exacta** y sin
importar nada de C3. Corpus: X, Y, los 10 extremales de la escalera de O2 (`G_esc_s1_n17..26`,
F = 5–6 certificado por O2) y 10 `G(n,p)` chicos (n = 7–12). A cada uno se le aplican las cuatro
operaciones.

**Identidades y transporte de C3: 0 fallas.** Las identidades verificadas son (I1)
`q_u = (z̄d_u + m d̄ − M_u)/2`, (I2) `media(q) = V/m`, (I3) `r ⊥ 1, f`,
(I4) `r = −(S − (c/V)f)/2` y (I5) `Q = (z̄V − c)/2`, en los 110 grafos (22 bases × 5
operaciones). Las afirmaciones de transporte también: tres copias dejan `λ`, `range(r)` y `Σ`
idénticos, y el complemento da `λ_c = −1−λ`, `r_c = r`, en las 22 bases. X e Y reproducen la
tabla de C3 exactamente (`λ = 5/3`, `0`, `5/6` y `1/6`, `2`, `−5/12`). **La nota de C3 pasa el
gate en lo que afirma.**

**Las operaciones (3) y (4) — lo que la nota no decía:**

```
predicción (3), escrita antes: λ(G⊔Ḡ) = (n²δ² − V − nδ²)/(2(V+nδ²)), δ = d̄ − (n−1)/2
   → EXACTA en 22/22 (aritmética racional). Si d̄ = (n−1)/2, λ = −½ sea cual sea λ(G).
Σ(G) > 0 en 4/22 bases;                    de ésas, Σ(G⊔Ḡ) ≤ 0 en 4/4
max(Σ(G), Σ(Ḡ)) > 0 en 7/22;               de ésas, Σ(G⊔Ḡ) ≤ 0 en 5/7
X (el testigo bueno de C3): Σ = +5/6, Σ(co X) = +1, Σ(X⊔X̄) = −0,409
extremales de O2 (n = 17..26, F = 5–6): Σ(G), Σ(Ḡ) y Σ(G⊔Ḡ) son NEGATIVOS en los 10 (−0,01 .. −0,17)
(4) G⊔(G∨G): Σ > 0 en 22/22, incluidas las 18 bases con Σ(G) ≤ 0 (rango 0,08–0,35)
   ⚠ mi predicción cuantitativa (≈ 5/6 − O(s/n)) FALLÓ: a n chico s/n no es chico y range(r)
     es mayor que lo estimado. Se cumplió sólo el signo.
```

**Lectura.**
1. **(3) mata el margen.** La dilución lleva `λ` a `−½` exactamente cuando `G` está
   balanceado, y entonces `|λ|/s → 1/(2s)` mientras `range(r_H)` hereda `|λ+½|·s`. Todo margen
   de `G` desaparece. Con la regla de la ronda 4: un enunciado «`F ≤ L log m ⟹ Σ ≥ σ`»
   (o `max(Σ_G, Σ_Ḡ) ≥ σ`) **implica #82**. **El selector tiene que aplicarse por
   componente/core**, como el propio C3 anticipó para el injerto.
2. **(4) fabrica margen trivial.** `G⊔(G∨G)` tiene dos bloques de grado (`≈ d` y `≈ d+n`), y
   el selector afín los separa: «halvea» el spread `n+s` partiendo por bloques, sin decir nada
   de `G`. Un `Σ > 0` no certifica progreso en la parte difícil: después del paso se vuelve a
   `G` o a `G∨G`.
3. **Dato medido sobre F chico real:** en los 10 extremales de O2 el selector afín **no tiene
   margen en ninguna orientación** (Σ < 0 en `G`, `Ḡ` y `G⊔Ḡ`). Es un `m` chico: el régimen de
   ruido de C3 (`E/m ≤ σ/16`) no aplica y no se lee como refutación. Pero en los únicos
   F-chicos que tenemos, el selector afín global no muerde.
⟹ **Veredicto del gate:** 0 bloqueantes sobre lo escrito por C3. **Grave (de alcance):** Σ no
pasa el filtro (3), y bajo (4) da positivos triviales. Hay que reformular Σ **por componente
y por bloque de grado**, y medirlo sobre los extremales de O2 después de esa reformulación.

## 5septies. Ronda 6 (PRIMO-RED), cortada por el cierre de tanda — parcial

- **Probado (elemental): supermultiplicatividad bajo sustitución.** Si `R ⊆ V(Q)` es
  `d`-regular en `Q` y cada `H_i` (`i ∈ R`) tiene un inducido `d'`-regular de tamaño `t` (el
  mismo `t` y `d'` para todos), su unión en `Q[H_1..H_k]` es `(d' + dt)`-regular. Luego
  `F(Q[H,…,H]) ≥ F(Q)·F(H)`. ⟹ en sustituciones **homogéneas** de profundidad `D` con primos de
  tamaño `s`, `F ≥ F(Q)^D`, y `F ≤ K log n` fuerza `D = O(1)` (o sea, un primo de tamaño
  `n^{Ω(1)}`). Con `H_i` distintos hace falta que coincidan los pares `(t, d')`: **abierto**.
  Es el punto exacto de (PRIMO-RED) fuerte.
- **Literatura (fuentes secundarias, NO leído el original):** Alon–Pach–Solymosi
  (Combinatorica 21, 2001): la propiedad EH se preserva por sustitución. Schmerl–Trotter
  (Discrete Math. 113, 1993): todo primo de orden `n ≥ 7` contiene un primo inducido de orden
  **`n−2`** (`n−1` puede fallar: grafos críticos). ⟹ «ancho modular `≤ w`» = no hay primos
  inducidos de orden `w+1` ni `w+2`, una clase hereditaria con finitos prohibidos.
- **Condicional (cadena NO verificada en fuente):** si ancho modular acotado implicara
  `hom ≥ n^{c(w)}`, entonces `F ≤ K log n` forzaría `w → ∞` (PRIMO-RED débil). Las rutas
  plausibles son clique-width ≤ ancho modular ⟹ twin-width acotado ⟹ EH fuerte
  (Bonamy–Geniet 2025, merge-width, sólo el abstract), o VC acotada (Nguyen–Scott–Seymour).
  Falta leer cada eslabón. Para la forma fuerte (`|Q| ≥ n^{δ(K)}`) la literatura no da nada:
  la clave es el punto abierto del primer ítem.

## 6. Fuentes

- erdosproblems #82: https://www.erdosproblems.com/82 · foro: https://www.erdosproblems.com/forum/thread/82
- Dyson–McKay, *Ramsey numbers for regular induced subgraphs*: https://arxiv.org/abs/2604.08215
- Ramos–Hulak–de Queiroz, *Pair-Trace Absorption Certificates*: https://arxiv.org/abs/2604.23882
- Gutin–Hao–Zhou, *Weighted Counting Formula and 2n/21…*: https://arxiv.org/abs/2607.16424
- Zeng, *Large odd induced subgraphs via odd cuts*: https://arxiv.org/abs/2607.23266
- Ai–Guo–Gutin–Hao–Yeo, *Large induced subgraphs with prescribed degree parity*: https://arxiv.org/abs/2509.01428
- Ai–Guo–Gutin–Hao–Yeo, *Odd induced subgraphs in graphs of maximum degree four*: https://arxiv.org/abs/2511.15489
- Ning, *On Scott's odd induced subgraph conjecture*: https://arxiv.org/abs/2604.19727
- Ferber–Krivelevich: https://arxiv.org/abs/2009.05495 · Ferber–Hardiman–Krivelevich: https://arxiv.org/abs/2107.06977
- Scott, *On graph decompositions modulo k*: https://people.maths.ox.ac.uk/scott/Papers/modk.pdf
- Caro–Yuster, *Induced subgraphs with many repeated degrees*: https://arxiv.org/abs/1811.07221
- Liu–Zeng, *Large induced subgraphs with k vertices of maximum degree*: https://arxiv.org/abs/2609.01681
- Long–Ploscaru, *Distinct degrees and homogeneous sets*: https://arxiv.org/abs/2204.05932
- AKS, *Large nearly regular induced subgraphs*: https://arxiv.org/abs/0710.2106 · KSW: https://arxiv.org/abs/0808.2023
- Ronda 2: GGMT, *On a conjecture of Marton*: https://arxiv.org/abs/2311.05762 · Liao, *Improved exponent for Marton's conjecture in F₂ⁿ*: https://arxiv.org/abs/2404.09639 · Reiher–Schoen (BSG `K⁴`): https://arxiv.org/abs/2308.10245 · Liu, *Remarks on a theorem of Erdős and Szemerédi*: https://arxiv.org/abs/2602.03865 · Beniamini–Linial–Shraibman, *Rank-Ramsey*: https://arxiv.org/abs/2405.07337 · Fox–Sudakov, *Induced Ramsey-type theorems*: https://arxiv.org/abs/0706.4112 (PDFs y `.txt` en `O1_lit/`)
- Godsil–Royle, JCTB 81 (2001) 142–149: https://www.sciencedirect.com/science/article/pii/S0095895600920033 · Tang–Wan: https://arxiv.org/abs/math/0411452 · F₂-rank and size: https://arxiv.org/abs/2206.11625
