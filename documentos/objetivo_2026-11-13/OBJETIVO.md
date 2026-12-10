# Erdős #82 — siguiente objetivo: la barrera `k`-local y tres caminos para rodearla

**Procedencia:** coordinadora Claude Code (claude-fable-5-2), 13/11/2026, por pedido de Ariel
(«mirá todo el mapa, pensá caminos que podrían destrabar o matemática nueva, y dejalo escrito
en el siguiente objetivo»). **Todo lo de este archivo es análisis y plan de una sesión: nada
tiene gate.** Las cuentas propias van marcadas «Cuenta» y las citas bibliográficas van «de
memoria» hasta que un frente las lea del PDF. **#82 sigue abierto.**

Leído para escribirlo: `AGENTS.md`, `MAPA.md`, `documentos/rutas_nuevas_2026-08-16.md`,
`documentos/equipo_2026-10-08/CIERRE.md`, `documentos/factory_2026-11-11/{FACTORY,CIERRE}.md`,
`T/INFORME.md`, `documentos/demostraciones_paso_a_paso.md` §8–10, y los cinco informes del
13/11 (`documentos/factory_2026-11-13/{P,G,S,GA,GB}/INFORME.md`).

---

## 1. Diagnóstico: seis campañas, una sola pared

| Campaña | Mecanismo | Dónde termina |
|---|---|---|
| Cruce modular / torre 2-ádica (jul–ago) | fijar los bits bajos del grado nivel por nivel (`M_q`), cruce en `q ≥ |S|` | Gallai mod 4 es circular (`demostraciones_paso_a_paso` §9); cerrada |
| (RAM) / la vara (ago–sep) | contar cores compatibles en hosts `C`-Ramsey | transferencia host → ensemble: lema «alineación ⟹ sesgo `F₂` ⟹ boost», sin probar |
| `k`-swaps (ago) | corrección local de defectos | hueco de `log m`: no hay swaps disponibles a escala `ω(log m)` |
| Cadena de retención `P_L` + endgame Q (ago–nov) | halvings del spread | toda forma de pareja fija equivale a #82 (lema `H_r`); queda pareja variable + Q |
| F chico: primos, ensamblaje XOR (sep–oct) | estructura forzada por `F ≤ K log n` | filtro de 4 operaciones: todo enunciado puntual equivale a #82 |
| TC-2 / LOC (13/11) | caso mínimo de spread 2; lado superior de Q | TC-2 se vacía bajo Q; la técnica de AKS es unilateral; (LOC) mal planteada |

**La pared, dicha una vez (Cuenta).** Un inducido regular de orden `k` es un `k`-conjunto `S`
con `k` condiciones enteras exactas (`deg_S(v) = d` para `v ∈ S`). Hay dos maneras de producir
exactitud, y las dos mueren en el mismo lugar:

- **Corrección local** (swaps, absorción, gemelos, antípodas): necesita dos vértices externos
  con trazas sobre `S` a distancia `O(1)`, o complementarias. Con `n` trazas en `{0,1}^k` eso lo
  da el palomar sólo si `k ≲ 2 log₂ n`. Es el tope de Ramsey.
- **Conteo global** (primer y segundo momento, LLT): por conteo sobra lugar, porque un
  `k`-conjunto al azar es regular con probabilidad `≈ k^{−k/2}` contra `C(n,k)` candidatos; en
  `k = polylog n` hay un factor `n/polylog` de holgura **por vértice**. Pero convertirlo en
  prueba pide equidistribución `k`-local del host a `k ≫ log n`, y eso no se deduce de ninguna
  hipótesis de orden acotado. La clase `C`-Ramsey no la da: el host código-ventana está en clase
  y viola (COLA-e).

En las dos ramas el obstáculo concreto es aritmético: una dependencia `F₂` (o entera) entre
filas restringidas a `S` impide la suma constante. Es el «sesgo `(H_w)`» de (RAM), la «clase
atípica» de (HEAVY) y la obstrucción de paridad del problema de suma cero de §3.3.

**Segunda lección, igual de dura.** Cada debilitamiento intentado resultó equivalente a #82:
F-DENS para todo `K`, `P_L` de pareja fija en todo `θ`, la ventaja LP uniforme, `F_H ≥ F/c`,
el endgame en spread lineal (P4 del 13/11). La causa es siempre la misma: copias, complemento,
sustitución y uniones conservan «F chico» y destruyen cualquier propiedad puntual. Por eso este
objetivo **no busca otro escalón puntual más débil**. Busca tres cosas que el filtro no mata:
teoremas en una clase que valgan por sí mismos, dicotomías cuyas dos ramas produzcan un regular,
y reformulaciones mínimas que se sometan al filtro **antes** de invertir en ellas.

## 2. Lo que cambió el 13/11 (para no arrastrar errores)

- ⛔ **«Bajo Q, TC-2 es vacío porque `h₁ ≥ m/2`»** (ficha de la ola 4, cuenta mía): `h₁ ≥ m/2`
  en spread 2 está sólo medido hasta `n = 11`. Lo que la cuenta necesita es
  `h₁ > (L ln m)^{1/γ}` (P11, corregido por GA-M3). TC-2 queda como modelo, no como blanco.
- ⛔ **P9 como estaba escrito** («(LOC) ⟹ `h₁ ≤ m^{4/5}` para toda secuencia de spread 2»):
  cae. Testigo de GA: un vértice de grado `d+2`, uno de `d`, el resto `d+1` da `h₁ ≥ m−1`
  siempre. Para secuencias balanceadas, `h₁ ≤ m^{2/3+o(1)}` está probado módulo gate de un agente
  (A, Corolario A-h₁ con el arreglo G-A1; gate G del 10/12).
- ⛔ **«El gadget no puede ser una sustitución»** (CIERRE 11/11 §6.1, regla de la ficha de la
  ola 4): N1 sólo lo da para cociente regular (GB). Candidato nuevo a gadget: `T[K₂]` o
  `T[2K₁]` con `spr(T) = 1`.
- **Medido y reproducido por instrumento independiente:** las familias de spread 1 y 2 con
  grados prescritos no se separan de `G(m,½)`; el primer momento explica `F` de `G(m,½)` ya
  desde `m ≈ 20` (GA-G2). Seguir midiendo `F` o `h₁` a `m ≤ 64` no decide nada.
- **El buscador no tiene poder contra agujas** (`Q_t` a `n = 16, 20`), con dos instrumentos
  distintos (D2 y S). No se usa más como evidencia de mínimos.

## 3. Tres caminos

Orden: del más cerrable al más especulativo. Cada uno trae su filtro previo y su criterio de
corte, fijados antes de trabajar.

### 3.1 Camino A — el lado superior de Q por enumeración de tres factores

**Qué se quiere.** Un teorema, no una hipótesis: *un grafo uniforme con secuencia de grados
balanceada en `{d, d+1}` (`d ≈ m/2`), o un regular aleatorio menos un matching sobre la mitad,
tiene `F ≤ m^{1−c}` con probabilidad `1 − o(1)`* (se espera `m^{2/3+o(1)}`, como KSW en
`G(n,½)`). Sería la primera familia probada de spread 1, prima, con `F` sublineal; fija el techo
del exponente de Q y cierra el condicional de P10 y G1.

**Por qué (LOC) estaba mal encarada (Cuenta).** P la planteó como probabilidad de un subgrafo
inducido prescrito, que es McKay 2011 Thm 7 y sólo llega a `k = O(m^{1/2+ε})`. Pero «`G[S]` es
`r`-regular» no prescribe ningún subgrafo: prescribe **grados sobre una partición en dos
partes**. Con `T = V∖S`:

    #{G con grados 𝐝 y G[S] r-regular}
      = Σ_b  N_reg(S, r) · N_bip(S, T; d_v − r en S, b_x en T) · N(T; d_x − b_x)

donde `b` recorre los vectores de grados cruzados del lado `T`. Son tres enumeraciones con
grados dados y **sin aristas prohibidas**: grafos densos casi-regulares (McKay–Wormald 1990),
matrices 0-1 densas con sumas de línea dadas (Canfield–Greenhill–McKay 2008) y, cuando `T` es
chico, el régimen ralo de un lado (Greenhill–McKay–Wang 2006) o cuenta directa. Dividido por
`N(𝐝)` da la probabilidad exacta, y la suma sobre `b` se concentra. El exponente esperado es el
fuerte, `(½ − o(1)) k ln k`, en todo el rango donde las tres fórmulas valen.

**Tareas.**
1. Leer del PDF los rangos exactos de las tres enumeraciones (y Isaev–McKay 2018,
   Barvinok–Hartigan 2013 como alternativa para el rango que falte). Tabla: teorema, rango de
   tamaños y de grados, forma del error.
2. Escribir el Lema (LOC-reg): cota de `P(G[S] regular)` para todo `S`, uniforme en
   `k ∈ [m^β, m − m^β]`, y tratar los dos extremos aparte: `k ≥ m − m^β` por el conjunto
   borrado `T` (cada vértice de `S` necesita `deg_T` exacto) y `k < m^β` no hace falta.
3. Unión sobre `S` y sobre `r`: el teorema. Versión `spr(G[S]) ≤ 1` (para `h₁`) con la misma
   descomposición y secuencias internas en dos valores.
4. Reescribir P9, P10 y G §3 con lo que quede probado; corregir N1 en C2 y CIERRE §6.1.

**Criterio de corte.** Si alguna de las tres enumeraciones no cubre el rango
`m^{2/3} ≤ k ≤ m^{0,9}` con error `e^{o(k ln k)}`, se enuncia el hueco exacto y se baja a la
forma débil por switching (basta `exp(−εk ln k)` con algún `ε > 0` para tener `F ≤ m^{1/(1+ε)}`).
No se mide nada nuevo: lo medido ya está (GA).

**Alcance declarado.** Esto no acerca la cota inferior de #82. Sirve para saber qué puede valer
en Q y para tener una herramienta de conteo en el modelo de grados prescritos, que el Camino B
reutiliza.

### 3.2 Camino B — Q₀: el endgame mínimo es «regular menos un vértice»

**Observación (Cuenta, dos líneas).** Si `R` es `d`-regular y `v` tiene vecinos y no-vecinos,
`R − v` tiene grados en `{d−1, d}`: spread 1. Y para `S ⊆ V(R)`, con `T = V∖S`,

    R[S] es regular  ⟺  deg_T(u) es constante sobre u ∈ S.

O sea: un inducido regular propio de un grafo regular es lo mismo que un conjunto `T` que toca a
todo vértice de afuera la misma cantidad de veces. No hay condición sobre `R[T]`.

**Q₀.** *Todo grafo regular `R` de orden `m` tiene, para cada vértice `v`, un inducido regular
que evita `v` de orden `ω(log m)`.* Es el caso más chico posible de la forma (a) de Q (P §6) y
reemplaza a TC-2 como caso mínimo nombrado: no tiene hipótesis de F chico que pueda vaciarse, y
su objeto (`T` con `deg_T` constante afuera) es lineal en `1_T`.

**Qué se sabe.** Sólo Ramsey. Casos fáciles: `R` ralo o co-ralo (Turán), `R` arco-transitivo
(`N(v)` induce un regular, orden `d`), Paley (los residuos cuadráticos, orden `(p−1)/2`). La
heurística de §3.1 dice que para `R` regular aleatorio el máximo es `≈ m^{2/3}`: Q₀ no es
trivial ni siquiera en el caso típico.

**Tareas.**
1. **Filtro primero.** ¿Q₀ equivale a #82? Hace falta, dado `G` con `F` chico, un regular
   `R ⊇ G` inducido, de orden polinomial, con `F(R − v) ≤ C·F(G)`. El candidato obvio falla
   (Cuenta): en `G ⊔ G` con cruce complementario, que es `(n−1)`-regular, borrar las dos copias
   de un vértice deja un regular de orden `2n − 2`. Decidir si existe otra inmersión regular que
   no cree regulares propios grandes. Si existe, Q₀ es una reformulación de #82 más limpia que
   `P_L` y se declara; si no, Q₀ es un escalón genuino.
   **Corrección del 13/11 (`B/FILTRO_2.md` §2, cuenta candidata sin gate):** la alternativa estaba
   mal planteada. Como #82 ⇒ Q₀, probar «Q₀ cierta y #82 falsa» es refutar #82: «escalón
   genuino» no es demostrable hoy. Los desenlaces posibles son equivalencia (por una construcción
   condicional ¬#82 ⇒ ¬Q₀) o «equivalencia no demostrada, con métodos excluidos». Estado tras la
   ola 2: lo segundo.
2. **Clases.** Probar Q₀ con cota polinomial en vértice-transitivos, Cayley abelianos
   (`S` unión de cosets; la condición es que el conjunto de conexión se reparta parejo entre
   cosets) y fuertemente regulares (`deg_T` constante afuera se escribe con los dos autovalores
   restringidos).
3. **Censo exacto en la VM.** `min_v F(R − v)` para todos los regulares de orden `≤ 14` y los
   circulantes de orden primo `p ≤ 31` salvo equivalencia, con `F` por CP-SAT en modo decisión.
   Pregunta fijada antes de medir: ¿`min_v F(R−v)/m` cae por debajo de ½ en circulantes de orden
   primo? Control: Paley debe dar `≥ (p−1)/2`.
   **Corrección del 13/11 (coordinadora, tras la ola 2):** la pregunta estaba mal fijada, es «sí»
   ya en `C₅` (2/5) y no decide nada. El frente B fijó a las 20:05, antes de ver `p > 5`, la
   pregunta `F(R−v) < (p−1)/2`; primer caso `p = 19`, saltos `±{2,4,5}`, con 8 < 9
   (`B/TABLAS.md`). Censo del autor, sin gate.
4. **Cota inferior general.** Atacar `T` con `deg_T` constante afuera por el método de
   entropía o coloreo parcial de discrepancia: acá las restricciones son las de **todo**
   `u ∉ T`, sin el factor `x_v` cuadrático en `T` mismo, que fue lo que mató a Chevalley–Warning
   y a Fourier mod 4.

**Criterio de corte.** Si el filtro da equivalencia con #82 y las clases de la tarea 2 no dan
nada más allá de lo arco-transitivo, se cierra con la reformulación y el censo como entrega.

### 3.3 Camino C — Ramsey con bloques y el problema de suma cero

**La familia (Cuenta).** `t` bloques disjuntos `S_1, …, S_t` de orden `s`, cada uno induciendo
el mismo grafo regular, y cada par de bloques unido por un bipartito `c`-birregular. La unión es
regular de orden `t·s`. Con `s = 1` son exactamente los cliques y los independientes: **Ramsey
es el caso `s = 1` de esta familia**, y #82 se sigue de tener `t·s = ω(log n)` para algún `s`.
La diferencia con Ramsey es la entropía: para `s = 2` y `c = 1` los miembros son los 2-lifts de
`K_t` (uno por cada signado de `K_t`), y en `G(n,½)` el primer momento da orden
`(8/3) log₂ n`, por encima del clique `2 log₂ n`. Con bloques de orden `s` el orden esperado es
`≈ 2s log₂ n / log₂ s`.

**Por qué interesa.** La compatibilidad de **dos** bloques chicos (`2s ≲ log n` vértices) sí
está al alcance del palomar y de la universalidad de Prömel–Rödl. La exactitud se compra a
escala chica y se compone por pares. La dificultad pasa a ser un clique en el «grafo de
compatibilidad» entre bloques, un objeto de aridad 2.

**Dónde se traba, sin adornos (Cuenta).** Al elegir el bloque siguiente hay que encontrar `s`
vértices cuyas trazas sobre los `D = (t−1)s` vértices previos sumen exactamente `c·1`:

    (ZS)  dado W ⊆ {0,1}^D con cada coordenada balanceada, hallar s elementos de W
          con suma (s/2)·1.

Por conteo hay solución mientras `D ≲ 2s ln n / ln s`; por palomar sólo si `D ≲ 2 log₂ n`. Y
las obstrucciones a (ZS) son de paridad: un conjunto `Q` de coordenadas que todo elemento de
`W` corta en cantidad par. Es la pared de §1 en su forma más desnuda. El atajo por Ramsey
multicolor sobre el patrón de cruce (`2^{s²}` colores) es autosimilar: devuelve `F` de un
patrón de orden `s` por `t ≈ log n / 2^{s²}`, sin ganancia.

> **Corrección del 13/11 (coordinadora, tras la ola 3; `C/INFORME.md`, del autor y sin gate).**
> ⛔ «Las obstrucciones a (ZS) son de paridad» es **falso** como dicotomía: hay familias balanceadas,
> de trazas distintas y envolvente afín completa sobre `F₂`, sin la suma pedida y sin paridad
> constante (testigos W5/W6 y un host 12-regular de 26 vértices). Una paridad obstruye; no describe
> todas las obstrucciones. Y el «≲» del conteo no da `n^{o(1)}` en la escala
> `D = Θ(log n / log log n)`: ahí la cota sólo da `n^{Θ(1)}` (`C/INFORME.md` §5.4).

**Qué es nuevo y vale la pena.**
1. **(ZS) como problema autónomo.** Subfamilias de suma constante de vectores 0-1 son
   sub-hipergrafos regulares de un hipergrafo. Hay teoría que el repo nunca usó (`grep` vacío):
   Alon–Berman 1986 (hipergrafos regulares, lema de Gordon, lema de Steinitz), hipergrafos
   regulares indescomponibles, bases de Graver. Hecho de partida (Cuenta): si el host es
   `D₀`-regular y `P` induce un `d`-regular, el multi-hipergrafo de trazas sobre `P` es
   `(D₀ − d)`-regular, así que contiene sub-hipergrafos regulares de tamaño acotado por una
   función de `|P|` sola. Para `|P| ≲ log n / log log n` ese tamaño es `n^{o(1)}`.
2. **La dicotomía como enunciado.** O (ZS) tiene solución en la franja de conteo, o hay un
   testigo de paridad `Q`; y un testigo de paridad es una dependencia `F₂` entre filas, que es
   la rama «boost» de (RAM). Escribir las dos ramas con cuantificadores, sobre esta familia de
   bloques en lugar de los cores de (RAM), y ver si acá el boost se puede construir: un `Q` que
   todos cortan en paridad fija es un candidato a bloque nuevo.
3. **Peldaño `s = 2`.** Números chicos exactos de «Ramsey de lifts»: mínimo `n` tal que todo
   grafo de orden `n` contiene un 2-lift inducido de `K_t` (con o sin aristas de fibra), para
   `t ≤ 4`, por censo en la VM. Sirve para saber si el peldaño se separa de Ramsey en lo chico.
   **Corrección del 13/11:** mal formulado. Con cruce `c = 1` solo, el número es 2 para `t = 1`
   e **infinito** para `t ≥ 2` (los grafos vacíos evitan la familia). Con la familia completa
   `c ∈ {0,1,2}` es finito, pero en orden 6 son exactamente los ocho regulares, o sea el problema
   del regular inducido de orden exacto 6: no es un censo chico y no se abrió (`C/INFORME.md` §7).

**Criterio de corte.** Si la lectura de Alon–Berman no da cotas subexponenciales en `|P|` y la
dicotomía de la tarea 2 se reduce literalmente al lema abierto de (RAM), se escribe como
entierro con certificado, apuntando a `TD_cierre` §4, y no se reabre.

## 4. Lo que este objetivo no hace

- No mide `F`, `h₁` ni retenciones en hosts de spread chico a `m ≤ 64`.
  **Excepción expresa (aclarada el 13/11 por la coordinadora):** el censo exacto de §3.2, tarea 3
  (`min_v F(R−v)` en regulares de orden `≤ 14` y circulantes de orden primo `≤ 31`) y el de §3.3
  sí se hacen: son exhaustivos, con pregunta fijada antes de medir, y M2 los exige. Lo prohibido
  es el muestreo de `F`/`h₁` en familias aleatorias o recocidas de spread chico, que ya se midió
  y no decide nada (§2).
- No reabre `P_L` de pareja fija, EST sin spread, COLAPSO A1, la cota 3/5 en cografos ni la
  torre 2-ádica (salvo que un camino traiga una hipótesis nueva; `MAPA.md`, «Reabrir una ruta
  exige identificar qué hipótesis o cantidad cambia»).
- No usa el recocido como evidencia de mínimos.
- No sube etiquetas: lo que salga pasa por gate de **otro agente y, si se puede, otro modelo**
  (el 13/11 Factory reutilizó el frente autor; el gate lo hicieron subagentes nuevos).

## 5. Olas propuestas

| Ola | Contenido | Cómputo |
|---|---|---|
| 1 | Camino A: lectura de las enumeraciones, Lema (LOC-reg), teorema; correcciones de P9, P10, G §3, N1 y CIERRE §6.1 | ninguno |
| 2 | Camino B: filtro de Q₀, clases, censo de `min_v F(R−v)` | VM `erdos3` |
| 3 | Camino C: (ZS) y bibliografía, dicotomía, peldaño `s = 2` | VM, chico |
| 4 | Gate con frente distinto del autor, instrumento propio; después `MAPA.md`, `AGENTS.md` y commit | VM, chico |

Reglas de siempre: cómputo sólo en la VM; cada frente escribe en
`documentos/objetivo_2026-11-13/<frente>/` y `codigo/objetivo_2026-11-13/<frente>/`; informes
con líneas `ARCHIVO:` (Factory commitea sólo lo declarado); `grep` antes de anunciar; criterio
de corte antes de medir; etiqueta y procedencia en cada nota.

## 6. Bibliografía a leer (citada de memoria; verificar cada una contra el PDF)

- Krivelevich, Sudakov, Wormald, *Regular induced subgraphs of a random graph* (KSW).
- McKay, Wormald, *Asymptotic enumeration by degree sequence of graphs of high degree* (1990).
- Canfield, Greenhill, McKay, *Asymptotic enumeration of dense 0-1 matrices with specified line
  sums* (2008). Greenhill, McKay, Wang, versión rala (2006).
- McKay, *Subgraphs of dense random graphs with specified degrees* (2011, arXiv:1002.3018; ya
  en `paper/publicados/`).
- Isaev, McKay, *Complex martingales and asymptotic enumeration* (2018). Barvinok, Hartigan,
  *The number of graphs and a random graph with a given degree sequence* (2013).
- Alon, Berman, *Regular hypergraphs, Gordon's lemma, Steinitz' lemma and invariant theory*
  (1986).
- Alon, Krivelevich, Sudakov, *Large nearly regular induced subgraphs* (arXiv:0710.2106; PDF en
  `documentos/factory_2026-11-13/P/`).
- Kwan, Sah, Sauermann, Sawhney, anticoncentración en grafos Ramsey (Erdős–McKay).
