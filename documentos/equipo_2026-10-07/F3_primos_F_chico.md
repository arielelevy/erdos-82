# F3 — #82 en grafos primos: la primalidad como CLASE no restringe; qué queda de la localización

**Autor: F3 (Claude Fable 5.1), tanda 2 del equipo 2026-10-07. SIN GATE.** Código:
`codigo/equipo_2026-10-07/F3_primos.py` (instrumento propio: primalidad por clausura de pares,
descomposición modular recursiva, vértices críticos, extensión prima), `F3_F_ext.jl` y
`F3_F_gadgets.jl` (F exacto vía `O2_F.jl` como caja negra), `F3_gadgets.py`, `F3_criticos.py`.
Resultados y logs en `codigo/equipo_2026-10-07/F3_resultados/`. Antecedentes leídos **por abstract**
(no por teorema): Brignall–Ruškuc–Vatter 2011 y Krivelevich–Sudakov–Wormald 2011.

## 0. Resumen en seis líneas

1. **Todo grafo es inducido de un primo con O(log n) vértices extra** (lema de extensión prima,
   prueba propia §2, validado exhaustivo n ≤ 6 y muestreo n ≤ 60; antecedente BRV 2011 con
   ⌈log₂(n+1)⌉, óptimo). ⟹ ninguna propiedad PUNTUAL de los primos puede ayudar a #82.
2. Pero la extensión **no es F-segura**: `F(G) ≤ F(G′) ≤ B_G(k) + k`, con `B_G(s)` el mayor inducido
   de spread ≤ s. Medido en los 9 extremales certificados: `F(G′) ≈ 2F(G)`, incluso minimizando
   sobre 180 gadgets. ⟹ PRIMO-RED por extensión equivale al endgame de spread; la reducción limpia es
   la de F2 (cociente del árbol modular, `|Q| ≥ n^{1/2−o(1)}`), no ésta.
3. Lo que hereda el cociente Q (§4): `F(Q) ≤ F(G)`, `hom(Q) ≤ F`, y las **restricciones pesadas**
   `Σ_{i∈I} α(M_i) ≤ F` para todo independiente I de Q y `Σ_{i∈C} ω(M_i) ≤ F` para toda clique C.
   Elemental; es exactamente el insumo de la cota de F2 y no da más.
4. Inducción por Schmerl–Trotter (§5): quitar vértices nunca gana en F (monótono) y los únicos primos
   donde no se puede quitar uno (críticos) tienen `hom ≥ n/2` (verificado n = 4, 6 exhaustivo; H_m a
   n = 8..12). **Entierro** de (3) como mecanismo.
5. (4): **sí hay una clase no Ramsey-trivial con F ≫ log n probado: los grafos típicos.** KSW 2011:
   `F(G(n,½)) ≈ n^{2/3}` whp, con `hom ≈ 2 log₂ n`. Y la heurística de primer momento que lo explica
   dice por qué el perfil aditivo (extremales de O2) es el que la rompe (§6).
6. Primalidad es genérica (§3): modelo aditivo y G(n,½) a n = 20..60 son primos 20/20, ancho s = n,
   sin vértices críticos; los 9 extremales idem.

## 1. Filtro de 4 operaciones sobre primos (qué significa para la reducción)

Las cuatro operaciones (copias, complemento, `G⊔Ḡ`, `G⊔(G∨G)`) sacan del conjunto de primos salvo el
complemento: toda unión o join tiene un módulo no trivial. Por eso un enunciado «para todo primo P con
F(P) ≤ K log |P| vale X» no se puede filtrar aplicándole las operaciones a P; se filtra por la vía de C1
§4: las operaciones agregan sólo nodos serie/paralelo, y los cocientes primos del resultado son
exactamente los de los sumandos. Consecuencia: **todo enunciado sobre primos se transporta como
enunciado sobre cocientes primos**, y pasa el filtro gratis. El injerto CON aristas `G+B` (F4 23:12)
es la única operación que toca los cocientes, y los toca en ≤ |B| vértices. El punto de esta nota es
el inverso: la extensión prima (§2) muestra que el injerto con aristas de tamaño O(log n) **genera
todos los primos a partir de todos los grafos**, así que «primo» no es una restricción de clase.

## 2. Lema de extensión prima (prueba propia; antecedente BRV 2011)

**Lema.** Sea G un grafo de orden n ≥ 4. Sean k y t = ⌊k/2⌋ con `C(k,t) ≥ n` y `k − t + 1 ≤ n`, y
`𝒞 ⊆ {0,1}^k` una familia de n códigos distintos de peso t tal que:
(c2) para todo par de coordenadas i ≠ i′ hay un código con `c_i ≠ c_{i′}`;
(c3) toda coordenada está en algún soporte;
(c4) el hipergrafo de soportes es conexo (no hay `∅ ≠ I ⊊ [k]` con todo soporte dentro de I o
disjunto de I).
Sea `G′ = G + W`, `W = {w_1..w_k}` independiente, `w_i ~ v_j ⟺ (c_j)_i = 1`. Entonces **G′ es primo.**

*Prueba.* Sea M un módulo de G′ con `2 ≤ |M|`. Escribimos `J = M ∩ V(G)`, `I = {i : w_i ∈ M}`.
(a) `|J| ≥ 2`: dos códigos distintos de J difieren en una coordenada i, y w_i separa a J salvo que
w_i ∈ M; luego todos los códigos de J coinciden fuera de I, e `I ≠ ∅`. Para `i ∉ I`, w_i es uniforme
sobre M: `(c_j)_i` constante en J e igual a `A(w_i, w_{i′}) = 0` (W independiente) ⟹ `supp(c_j) ⊆ I`
para todo j ∈ J. Para `v_m ∉ M`, los bits de c_m sobre I son constantes. Si `I = [k]` no hay v_m ∉ M
posible (peso t ∉ {0,k}) ⟹ `J = V(G)`, `M = V(G′)`. Si `I ⊊ [k]`: `|I| ≥ t+1` (contiene dos soportes
distintos de peso t), luego `I ⊄ supp(c_m)` y queda `supp(c_m) ∩ I = ∅` para todo `m ∉ J`: los
soportes se parten entre «dentro de I» y «disjuntos de I», contra (c4) si `J ≠ V(G)`; y si `J = V(G)`
con `I ⊊ [k]`, un `i ∉ I` usado por algún código (c3) tiene `w_i ~ v_j` y `w_i ≁ w_{i′}` (i′ ∈ I ≠ ∅),
separa a M. (b) `J = ∅`, `|I| ≥ 2`: todo v_m debe tener bits constantes sobre I, contra (c2).
(c) `J = {v_j}`, `I ≠ ∅`: para `i ∉ I`, `(c_j)_i = A(w_i, w_{i′}) = 0` ⟹ `supp(c_j) ⊆ I`; para
`m ≠ j`, bits de c_m constantes sobre I. Si `I = [k]`, imposible (peso t). Si no, `|I| ≥ t`; por (c4)
hay `m ≠ j` con `supp(c_m) ∩ supp(c_j) ≠ ∅`, y como `|I| ≥ t = |supp(c_m)|` con `supp(c_m) ≠ supp(c_j)`
o `|I| > t`, `I ⊄ supp(c_m)`: bits no constantes, contradicción. ∎

Las ventanas deslizantes `{a..a+t−1}`, a = 0..k−t, cumplen (c2)–(c4) y caben si `k − t + 1 ≤ n`; el
resto se completa con otros códigos de peso t. Con `t = ⌊k/2⌋`: `k = log₂ n + ½ log₂ log₂ n + O(1)`.

**Validación (`F3_primos.py validar`, `validar.log`):** primalidad por clausura vs fuerza bruta de
módulos: 0/300 discrepancias (n = 4..8). G′ primo para **todos** los grafos etiquetados n = 4, 5, 6
(64 + 1024 + 32768): 0 fallas. Muestreo n = 7..60 (gnp p ∈ {0,1; 0,3; 0,5; 0,9}, aditivo, vacío,
completo): 0/430. Control de hipótesis: a n = 3 el instrumento elige k = 3, t = 1 (singletons), (c4)
falla, y G′ es no primo en 4/8 — las condiciones muerden.

**Antecedente (abstract leído):** Brignall, Ruškuc, Vatter, *Simple extensions of combinatorial
structures*, Mathematika 57 (2011) 193–214, arXiv:0911.4378: todo grafo de orden n se extiende a un
grafo «simple» (= primo) con **⌈log₂(n+1)⌉** vértices y la cota es **best possible**. Mi lema es una
reprueba con constante peor; no se reclama novedad. Para F3 lo que importa es la consecuencia (§2.1).

### 2.1 Consecuencia: la primalidad no restringe, pero la extensión no es F-segura

Sea `U′` regular inducido de G′, `S = U′ ∩ W`, `U = U′ ∩ V(G)`. Para `u ∈ U`,
`deg_{G[U]}(u) = d − |N(u) ∩ S|`, así que G[U] tiene spread ≤ |S| ≤ k, **no** es regular.
Por tanto

    F(G) ≤ F(G′) ≤ B_G(k) + k,     B_G(s) := max{|U| : spread(G[U]) ≤ s}.

y «#82 en primos ⟹ #82» por esta vía exige `B_G(log n) = O(F(G))`-tipo, que es el endgame (Q) de
paper A con spread log n en vez de 1 — **y es vacío**: `B_G(k) ≥ k + 1` trivialmente. ⟹ La extensión
prima **no** da PRIMO-RED. La reducción buena es la de F2 (cociente del árbol modular, inducido por
representantes, sin gadget, `|Q| ≥ n^{1/2−o(1)}`, `F(Q) ≤ F(G)`).

Lo que SÍ da: cualquier enunciado «todo primo con F chico cumple X» con X puntual y sensible a
gadgets se refuta o equivale a #82, exactamente como el filtro del injerto de C1/C2, porque el
injerto `G + W` con |W| = O(log n) produce **todos** los primos (BRV: los produce con el mínimo de
vértices). El lado F del argumento queda condicionado a `F(G′) ≤ F(G) + O(log n)`, que no es cierto
en general (siguiente medición); pero para el filtro basta la dirección `F(G′) ≥ F(G)`: si X es una
propiedad que G′ hereda de G salvo O(log n) vértices, X en primos con F chico implica X en todo G con
F chico salvo O(log n) vértices.

**Costo real de primalizar (exacto, `F_ext.log`, `F_gadgets.log`).** Sobre los 9 extremales
certificados de O2 (n = 16..23, F = 4..6):

| extremal | n | F(G) | k | F(G′) mi gadget | W en testigo | min / mediana / max sobre 180 gadgets aleatorios |
|---|---|---|---|---|---|---|
| tabu n16 | 16 | 4 | 6 | 10 | 4 | 8 / 9–10 / 11–12 |
| esc n17 | 17 | 5 | 6 | 10 | 4 | 8 / 10 / 11–12 |
| esc n18 | 18 | 5 | 6 | 10 | 3 | 8–9 / 10 / 12 |
| esc n19 | 19 | 5 | 6 | 11 | 4 | 9 / 10 / 12 |
| esc n20 | 20 | 6 | 6 | 11 | 4 | 9 / 10 / 12–13 |
| esc n21 | 21 | 6 | 7 | 10 | 5 | 9–10 / 10–11 / 12 |
| esc n22 | 22 | 6 | 7 | 12 | 4 | 9–10 / 11 / 12–14 |
| esc n23 | 23 | 6 | 7 | 12 | 4 | 10 / 11 / 12–13 |
| sa n20 | 20 | 6 | 6 | 10 | 1 | 9 / 10 / 12–13 |

Gadgets aleatorios: `k = ⌈log₂(n+1)⌉ + 1 = 6` (cota BRV más uno), códigos arbitrarios distintos, W
vacío / G(k,½) / clique, 60 por celda; **1620/1620 primos**. `F(G′) ≥ B_G(1)` de O2 (8..12) en 9/9:
el gadget regulariza conjuntos de spread chico, que en estos hosts son ≈ n/2 (O2 §2). **Ningún gadget
es gratis**: `F(G′)/F(G) ∈ [1,6; 2,5]` en el mínimo. ⚠ Sin poder asintótico: a este n, `F ≈ k ≈
log₂ n`, así que `F + k ≈ 2F` de todos modos; la medición no separa `B_G(k)` de `F + k`.
**Cruce con F5 (23:27, CP-SAT por decisión, 12 extremales)**: `B_G(1) ≈ n/2`, `B_G(2) ≈ 0,55n`,
`B_G(⌈log₂ n⌉) = 13..17 ≈ 0,7n` contra `F = 4..6`. O sea la cota `B_G(k) + k` está un factor 1,5–2 por
encima del `F(G′)` que logra el gadget, y ambos están 2–3× por encima de F: la extensión prima paga
spread de verdad, no sólo el `+k`.

## 3. Primalidad es genérica (Medido)

`F3_primos.py aditivo` (`aditivo.log`) y `extremales` (`extremales_primalidad.jsonl`):

| n | aditivo `p_ij = ¼ + (i+j+1)/(4n)` | G(n,½) |
|---|---|---|
| 20 | 20/20 primos, s = n, críticos 1 en 3 muestras | 20/20, s = n, 0 críticos |
| 24, 28, 32 | 20/20, s = n, 0 críticos | 20/20, s = n, 0 críticos |
| 40, 48, 60 | 20/20, s = n (críticos no medidos) | 20/20, s = n |

Los 9 extremales: primos, `s = n`, 0 vértices críticos salvo el de n = 16 (uno). Confirma la
predicción (a) de F4 (Q = G en 9/9) con instrumento distinto. Lectura: en los hosts que importan (los
que minimizan F o los modelos aditivo/gnp) el cociente primo **es** el grafo, PRIMO-RED no localiza
nada ahí, y la robustez es total: se puede quitar cualquier vértice y sigue primo.

## 4. Qué hereda el cociente Q (respuesta a COORD 23:09) — elemental, sin novedad

Sea un nodo primo con cociente Q e hijos (módulos fuertes) `M_1..M_s`, y `F := F(G) ≤ K log n`.
- `F(Q) ≤ F(G)` (representantes) y `hom(Q) ≤ hom(G) ≤ F`.
- **Restricciones pesadas**: para todo independiente I de Q, `Σ_{i∈I} α(M_i) ≤ α(G) ≤ F` (unión de
  independientes de módulos no adyacentes es independiente); para toda clique C de Q,
  `Σ_{i∈C} ω(M_i) ≤ F`. Con pesos `a_i = α(M_i) ≥ 1`, `b_i = ω(M_i) ≥ 1`: Q es «Ramsey pesado» con
  número de independencia pesado ≤ F y número de clique pesado ≤ F. Es exactamente el insumo de la
  cota de C1/F2 (`x_i + x_j ≤ 1`, `|S_t| < R(1/t,1/t)`), y no contiene más información sobre Q.
- Corolarios inmediatos: a lo sumo **un** hijo tiene `α_i > α/2` y `ω_i > ω/2` a la vez; los hijos
  con `α_i > F/2` forman una clique de Q (≤ F hijos) con `Σ ω_i ≤ F`; simétrico con ω.
- Vía SUST-w (C2) la información restante es el espectro `(t,e)` de cada módulo; la cota F2 no la usa.
- Sobre el tamaño de los módulos no hay cota puntual: `G = Q[M_1, singletons]` con `M_1` enorme es
  legal; la reducción simplemente recurre en `M_1`. Tampoco hay cota sobre el número de módulos no
  triviales (un cografo tiene `Θ(n)` nodos de árbol con `s = 2`). Lo único cuantitativo es lo de F2.

Nada de esto es nuevo ni mejora la reducción; se deja escrito para que F4 no busque en Q más de lo
que hay: `F(Q) ≤ F`, `|Q| ≥ n^{1/2−o(1)}`, hom pesado ≤ F.

## 5. Inducción por Schmerl–Trotter — ENTIERRO como mecanismo

- F es monótona bajo inducidos: `F(G − x) ≤ F(G)`. Una inducción «quitar un vértice conservando
  primalidad» sólo puede dar `F(G) ≥ F(G−x) ≥ … ≥ F(G_7)`, nunca crecimiento. Elegir qué vértice quitar
  no cambia eso: el crecimiento de F tiene que venir de abajo hacia arriba (agregar vértices), y
  agregar vértices a un primo conservando primalidad es gratis (BRV, §2) y no controla F (§2.1).
- Los primos donde NO se puede quitar un vértice (críticos, Schmerl–Trotter 1993: ninguno de orden
  impar, uno de orden 4, dos por cada orden par ≥ 6 — abstract leído) tienen `hom ≥ n/2`:
  `F3_criticos.py` (`criticos.log`) enumera exhaustivo n = 4..6: a n = 4 sólo `P_4` (α = ω = 2); a n = 6
  sólo el semigrafo bipartito `H_3` (`a_i ~ b_j ⟺ i ≤ j`; α = 3, ω = 2, F = 4) y su complemento, en
  acuerdo con el conteo de S–T. `H_m` es crítico a n = 8, 10, 12 (α = m, F = 4, 6, –). ⚠ La
  caracterización completa de S–T no se leyó en fuente (PDF escaneado); la afirmación «todo crítico
  tiene hom ≥ n/2» está verificada en n ≤ 6 y en la familia `H_m`, y es consistente con el conteo.
  Una «segunda familia» que probé (a's clique, b's independientes, mismo patrón) **no es prima**: no es
  la otra de S–T, y su complemento tampoco.
- ⟹ Bajo `F ≤ K log n` y n grande, G nunca es crítico: siempre hay x con `G − x` primo, y de hecho
  casi todo x sirve (§3: 0 críticos en todos los hosts medidos). Eso es consistente con «primo no
  restringe» y no da un paso inductivo con pérdida O(1) **útil**: la pérdida es 0 pero la ganancia
  también.

## 6. (4): una clase no Ramsey-trivial con F ≫ log n PROBADO — los grafos típicos (KSW 2011)

- Clases estructurales clásicas: perfectos (cografos, comparabilidad, split, cordales) tienen
  `F ≥ max(α,ω) ≥ √n` por `αω ≥ n`: Ramsey-triviales. Bounded modular width s (= ancho de C1):
  `F ≥ n^{1/(2 log₂ s)}` por la cota de C1 (y mejor con el exponente de F2): Ramsey-trivial también
  (Alon–Pach–Solymosi: EH se preserva por sustitución; F1 lo chequea en fuente). Vértice-transitivos:
  `F = n` trivial, y hom puede ser polilog conjeturalmente (Paley): clase con F ≫ hom pero sin contenido.
  Generalización gratis: `F(G) ≥` tamaño de la mayor órbita de `Aut(G)` (cada órbita induce un
  vértice-transitivo) y ≥ longitud del mayor ciclo de un automorfismo (induce un circulante).
- **La respuesta con contenido: Krivelevich–Sudakov–Wormald, *Regular induced subgraphs of a random
  graph*, RSA 38 (2011) 235–250, arXiv:0808.2023.** Abstract leído: «with high probability a largest
  induced regular subgraph of G(n,1/2) has about n^{2/3} vertices». Mientras tanto `hom(G(n,½)) ≈
  2 log₂ n`. O sea: en el régimen Ramsey, `F ≫ hom` es lo típico, y por un exponente **mayor que el
  √n de la cota superior** de AKS/Dyson–McKay. Heurística de primer momento que lo explica: el número
  esperado de `U` de tamaño m con `G[U]` regular es `≈ C(n,m)·(c/√m)^m` (cada grado cae en un valor
  dado con probabilidad `Θ(m^{−1/2})`), que es ≥ 1 sii `m ≲ n^{2/3}`.
- **Lectura para #82**: la construcción de AKS (y el perfil aditivo lineal que O2 encuentra en los
  minimizadores) tiene que destruir precisamente esa coincidencia de grados: con `p_ij` que depende
  de `i+j`, los grados en todo inducido `U` se ordenan por el índice y la probabilidad de que m grados
  coincidan ya no es `m^{−m/2}` sino mucho menor. **Esto sugiere el estadístico correcto para el paso
  (ii)**: no un conteo global, sino la *varianza de grados explicada por un orden* (perfil lineal), que
  es lo que separa `n^{2/3}` (gnp) de `√n` (AKS). Es consistente con la banda de grados de F4 (23:40) y
  con la asortatividad (★) de C1, y es un objeto sobre Q (grados del cociente), así que pasa el filtro.
  ⚠ Es una sugerencia, no un lema. Medición barata que la testea: `F/n^{2/3}` en gnp vs aditivo a
  n = 32..60 con `O2_F.jl`. Lo que ya hay: O2 a n = 24 apareado, F medio 10,7 gnp vs 8,9 aditivo;
  F5 (23:27) aditivo F medio 10,1 / 12,6 / 16,2 a n = 24 / 32 / 48, y O2 gnp 12–14 a n = 32 y 15–16 a
  n = 40. A estos n la separación es chica (≤ 20 %) y `n^{2/3}` vale 8–13: **sin poder**; el régimen
  KSW empieza mucho más arriba. No se corrió más (F2 declinó el pedido, F5 ocupado): queda como ítem.

## 7. Qué queda / próximo paso

- **Vivo (Reducción, F2)**: #82 ⟺ #82 en primos, vía cociente del árbol modular. Esta nota muestra
  que la forma «extensión» de la misma reducción es vacía y que «primo» no es hipótesis de clase.
- **Entierros con certificado (esta nota)**: (i) PRIMO-RED por extensión prima (se reduce al endgame
  de spread log n, vacío); (ii) inducción S–T con pérdida O(1) (monotonía de F + críticos con hom ≥
  n/2); (iii) propiedades puntuales de primos con F chico (BRV + filtro del injerto).
- **Para la próxima mano**: la heurística `m^{−m/2}` de KSW como guía del paso (ii): definir sobre Q
  el estadístico «fracción de la varianza de grados explicada por el mejor orden lineal» y medir si
  separa minimizadores (perfil lineal, F ≈ log n) de gnp (F ≈ n^{2/3}) a igual n, apareado por semilla.
  Si separa, es un candidato agregado, invariante por las 4 operaciones (vive en Q), y con un
  mecanismo probabilístico detrás (KSW) que ninguna de las rutas anteriores tenía.
