# Erdős Problem #82 — Búsqueda computacional y el ataque del cruce modular

Trabajo sobre el **Problema #82 de Erdős** (Erdős–Fajtlowicz–Staton, ~1980), abierto desde
hace ~70 años.

**El problema.** Sea `F(G) = max{|U| : G[U] es regular}` (mayor subgrafo *inducido* regular)
y `f(n) = min{F(G) : |V(G)| = n}`. La conjetura pide probar que

```
f(n) / log n  →  ∞
```

**Estado del arte.** La cota inferior sigue siendo la trivial de Ramsey, `f(n) ≥ ½·log₂ n`,
sin mejora en 70 años. La cota superior es `f(n) ≤ O(n^{1/2} log^{3/4} n)`
(Alon–Krivelevich–Sudakov 2008). Toda la dificultad está en la **cota inferior**.

Autor: **Ariel Levy**. Experimento computacional y análisis realizados con asistencia de IA
(estilo Alexeev–Mixon 2025).

---

## Resultados de este repositorio

### 1. Valores exactos nuevos: `f(18) = f(19) = f(20) = f(21) = f(22) = 6` ✅ *(certificados)*

McKay tenía los valores exactos hasta `n = 17` (`f(16)=5`, `f(17)=6`). Acá se extienden **cinco**
términos, con demostración:

- **Lema de monotonía:** `f` es no decreciente. *(Al borrar un vértice de un grafo de n+1
  vértices, el subgrafo regular inducido garantizado en el de n vértices sigue siendo
  inducido en el original.)*
- Por monotonía + `f(17)=6` ⟹ `f(n) ≥ 6` para todo `n ≥ 17`.
- Se hallaron grafos explícitos en 18, 19, 20, 21 y 22 vértices con `F = 6`, **verificados
  exactamente** por programación entera (hasta 120 s por grado) ⟹ `≤ 6`.

Son **cinco términos nuevos** de la secuencia. McKay llegaba a `n = 17`.

Nota: certificar por enumeración exhaustiva sería **imposible** (n=18 tiene ~10²³ grafos no
isomorfos); la monotonía es lo que lo vuelve gratis.

### 2. La reformulación del cruce modular

Se define `M_q(G)` = mayor subgrafo inducido cuyos grados internos son **todos congruentes
mod q**. Entonces:

- **Criterio terminal** *(demostrado)*: si `U` es q-modular y `|U| ≤ q`, entonces `G[U]` es
  regular *(grados congruentes mod q dentro de un rango de longitud < q ⟹ iguales)*.
- **Corolario** *(demostrado)*: si `q* = min{q : M_q(G) ≤ q}` (el **cruce** de la curva
  decreciente `M_q` con la diagonal `q`), entonces `F(G) ≥ M_{q*}(G)`.

Es decir: **#82 se reduce a acotar por abajo `M_q` hasta `q` grande**.

### 3. La base ya es un teorema

**Ferber–Krivelevich (2021, Adv. Math., arXiv:2009.05495):** todo grafo sin vértices aislados
tiene un subgrafo inducido de tamaño `≥ n/10000` con **todos los grados impares**. Grados
todos impares ⟹ misma paridad ⟹

```
M₂(G) = Ω(n)   para todo grafo — incondicional, worst-case, SIN asumir estructura
```

Esto es clave: las 13 herramientas estándar evaluadas antes (DRC, containers, regularidad,
espectrales, etc.) fallan **porque asumen estructura que los grafos extremales no tienen**.
Ferber–Krivelevich cruza ese muro.

### 4. ★ Conjetura de Densidad Modular (resultado central)

```
Conjetura MD:   M_q(G) ≥ c · n/q     para todo grafo G y todo q
```

- **Su caso `q=2` es TEOREMA con la constante exacta `c=1`**, y ni siquiera necesita FK: el
  Teorema de Gallai da una partición en dos partes de grados pares, así que la parte mayor es un
  conjunto 2-modular de orden ≥ n/2, o sea `M₂(G) ≥ n/2`. (FK es el enunciado *impar*, más duro;
  MD admite cualquier clase de residuo.) ⟹ MD *generaliza un teorema clásico y elemental*.
- **Implica `f(n) = n^{1/2 ± o(1)}`**: el cruce cae en `q* = √(cn)`, dando
  `f(n) ≥ cn/q* = √(cn) = Ω(√n)`, que **iguala la cota superior de AKS** ⟹ resolvería #82
  salvo factores polilogarítmicos.
- **La tasa `n/q` es la natural** (primer momento): el número esperado de conjuntos
  q-modulares de tamaño `m` es `≈ C(n,m)·q^{-m} ≈ (en/mq)^m ≥ 1 ⟺ m ≲ n/q`.
- **Verificada numéricamente:** peor `c = 1.45` en 24 puntos de grafos extremales
  (n=16..24, q=2..16, ILP verificado) y `c = 1.8` en la familia de cliques disjuntas hasta
  **n = 53.248** (M_q exacto por fórmula).
- Detalle notable: `c` es **mínimo en q=2** (1.45–1.60) y crece con q (2.3–5.3) ⟹ **la
  instancia más ajustada de MD es justamente la que ya es teorema**.

### 5. El umbral: MD puede ser mucho más débil

| tasa supuesta `M_q ≥` | `f(n) ≥` | ¿resuelve #82? |
|---|---|---|
| `c·n/q` | `n^{1/2}` | sí — iguala AKS (óptimo) |
| `n/q^{10}` | `n^{1/11}` | **sí** (polinómica) |
| `n/2^{√q}` | `(log n)²` | **sí** (≫ log n) |
| `n/2^{q}` | `log n` | no (cota trivial) |

**El umbral es decaimiento sub-exponencial en q.** El decaimiento medido es polinómico con
margen enorme (en la familia estructurada `q` crece ×64 y `M_q` cae solo ×2). Esa robustez
—se puede debilitar el objetivo exponencialmente y aún alcanza— es el mejor argumento a favor
del programa.

### 6. Estructura del ascenso: Hensel 2-ádico y el acarreo cuadrático

Subir de mod `2^k` a mod `2^{k+1}` **no** es álgebra lineal bit a bit: hay **acarreos**
(`Z/2^k` no es cuerpo), así que es un **lift de Hensel**. El acarreo se escribe exacto
*(identidad verificada en 2000 tests)*: para `s = |N(v) ∩ R|`,

```
s mod 4 = 2·Q_v(1_R) + L_v(1_R)  (mod 4),    Q_v(y) = Σ_{u<u' ∈ N(v)} y_u y_u'  (mod 2)
```

O sea: **el acarreo es una forma cuadrática sobre F₂** (la 2ª simétrica elemental).

- **Una vía descartada (con razón):** `Q_v` está *determinado por el grado* (`Q_v = C(s,2)` con
  `s = deg_U(v)`), así que no es una estadística independiente. Leerlo como "grado en un
  hipergrafo derivado" y pedir un Ferber–Krivelevich para hipergrafos es **circular**: pedir
  `Q_v` impar *es* pedir una condición sobre `s mod 4`, que es justo lo que queremos producir.
  Lo que **sí** sobrevive es la vía polinómica: como *polinomio* en las variables indicadoras,
  `Q_v(y)` es una forma cuadrática genuina sobre F₂, y en el subsistema de absorción (pocas
  restricciones, muchas variables: grado total `3k` contra `|W|`) se entra al régimen de
  Chevalley–Warning — exactamente donde el método polinómico *fallaba* en el problema global.
- **Lema 7.1 (absorción por vecinos privados)** *(demostrado)*: si cada vértice "malo" tiene
  ≥3 vecinos en el absorbedor que son *privados*, cualquier objetivo mod 4 es alcanzable
  (se incluyen 0–3 privados por malo; al ser privados las correcciones son independientes).
  Reemplaza la necesidad de anticoncentración cuadrática por una hipótesis elemental y contable.

---

## Estructura del repositorio

```
documentos/
  writeup_crossover_attack_EN.md      ← ★ Nota formal (EN) para circular; afirmaciones
                                         etiquetadas Probado / Reducción / Abierto / Condicional
  idea_crossover_modular.md              Desarrollo completo del ataque (ES)
  nota_structural_intractability_draft_v0.md
                                         Catálogo de 13+ herramientas y por qué fallan
  resultados_funsearch_v1.md             Resultados computacionales y validación
  erdos82_partial_resolution.md          Teoremas 1–3 (triangle-free, K_r-free) y reducción
  roadmap.md, novelty_check.md, ...

codigo/
  erdos82_core.py            Núcleo: F(G) por fuerza bruta, generadores (Paley, Turán, G(n,p))
  solver_ilp.py              F(G) EXACTO por programación entera (+ versión con testigo)
  verify_result.py           Re-verificación rigurosa (60–90 s por grado, sin poda)
  validate_solver.py         Validación del solver: 124/124 vs fuerza bruta
  true_fn.py                 f(n) verdadero por enumeración exhaustiva (n ≤ 7)

  funsearch.py               Búsqueda evolutiva / recocido simulado con fitness EXACTO
  gap_closer.py              Energía (F, #testigos) — da gradiente donde F es plano
  polish.py                  Pulido con tunneling: mata los últimos testigos
  solve_pipeline.py          Pipeline completo (gap_closer → polish)
  frontier_to30.py           Frontera de valores f(n) (resumible)

  modular_ladder.py          Escalera modular M_q (con verificación de la solución del ILP)
  modular_fixed.py           compute_Mq_safe + test del núcleo de L1a (absorción)
  redo_ladder.py             Reproceso de toda la escalera con el solver verificado
  exact_Mq_structured.py     M_q EXACTO por fórmula en cliques disjuntas (salta el ILP)
  minimize_m4.py             Búsqueda adversarial que intenta destruir M₄
  resultados_funsearch/      Todos los datos (JSON + logs)
```

## Uso rápido

```bash
pip install numpy pulp

cd codigo
python validate_solver.py          # valida el solver contra fuerza bruta
python solve_pipeline.py 17 6 3    # busca un grafo extremal en n=17 (objetivo f(17)=6)
python verify_result.py resultados_funsearch/polished_n16.json   # verificación rigurosa
python redo_ladder.py              # escalera modular M_q verificada
python exact_Mq_structured.py      # M_q exacto a n grande, sin ILP
```

---

## Lecciones metodológicas (por si le sirven a alguien)

1. **Para *minimizar* F(G), un fitness barato es el fitness equivocado.** La primera versión
   usaba una cota inferior heurística de F; el buscador aprendió a *engañar al heurístico*
   (reportaba F≈5 en grafos con F real 12) y terminó peor que el baseline aleatorio. Hay que
   usar el valor **exacto**.
2. **F(G) es entero con mesetas ⟹ hace falta un gradiente.** Minimizar además el *número* de
   subgrafos regulares de tamaño F convierte la meseta en descenso (`gap_closer.py`), y una
   fase de tunneling remata los últimos (`polish.py`). Con eso la búsqueda **alcanza el óptimo
   verdadero** (reprodujo f(16)=5 y f(17)=6, 3/3 trials), donde el recocido ingenuo se
   estancaba +1 arriba.
3. **Verificar siempre la solución que devuelve un ILP con límite de tiempo.** En el ILP de
   `M_q` la variable auxiliar `k_v` es entera; si el solver corta por tiempo y entrega la
   relajación, `k_v` pasa a ser continua y `deg = c + q·k_v` se satisface para *cualquier*
   grado. Por eso todo el código comprueba explícitamente la propiedad del conjunto devuelto
   (`is_q_modular`) antes de aceptarlo: así el valor es siempre una cota inferior válida.
4. **Los grafos simétricos son inútiles acá.** Los 256 circulantes de n=16 dan todos `F = 16`:
   un circulante es vértice-transitivo ⟹ regular ⟹ el grafo entero es un subgrafo regular. Los
   extremales son **irregulares y sin simetría**.
5. **Para escalar, buscar fórmulas antes que más cómputo.** En familias estructuradas `M_q` se
   calcula exacto (`exact_Mq_structured.py`), lo que dio datos a `n = 53.248` — 2000× más
   grande que el alcance del ILP — y validó el diccionario del exponente.

## Limitaciones

- **No se resuelve la conjetura.** Probar MD para `q` general sigue abierto; el primer paso
  (`q=2→4`) es el lema L1/L1a.
- Los valores `f(n)` para `n ≥ 21` son **cotas superiores** por búsqueda, no valores
  certificados (salvo 18–20, certificados por monotonía).
- El cuello de botella computacional es CBC: `F(G)` exacto es tratable hasta `n ≈ 30`. Para
  `n ≥ 50` haría falta Gurobi. **El experimento decisivo pendiente**: medir el factor de
  pérdida `C` a `n` creciente — si tiende a 2, `f(n) ≈ n^{1/2}` y el problema queda
  esencialmente cerrado; si crece, la conjetura está en riesgo.

## Referencias

- **[AKS]** Alon, Krivelevich, Sudakov. *Large nearly regular induced subgraphs.* SIAM J.
  Discrete Math. 22 (2008). [arXiv:0710.2106](https://arxiv.org/abs/0710.2106)
- **[FK]** Ferber, Krivelevich. *Every graph contains a linearly sized induced subgraph with
  all degrees odd.* Adv. Math. (2021). [arXiv:2009.05495](https://arxiv.org/abs/2009.05495)
- **[FHK]** Ferber, Hardiman, Krivelevich. *On subgraphs with degrees of prescribed residues in
  the random graph.* RSA (2023). [arXiv:2107.06977](https://arxiv.org/abs/2107.06977)
- **[KSW]** Krivelevich, Sudakov, Wormald. *Regular induced subgraphs of a random graph.*
  [arXiv:0808.2023](https://arxiv.org/abs/0808.2023)
- **[KS]** Kwan, Sauermann. *Quadratic Littlewood–Offord / anticoncentración.*
  [arXiv:2312.13826](https://arxiv.org/abs/2312.13826)
- **[KSSS]** Kwan, Sah, Sauermann, Sawhney. *Anticoncentration in Ramsey graphs and a proof of
  the Erdős–McKay conjecture.* Forum of Math. Pi 11 (2023).
- **[RHdQ]** Ramos, Barros Hulak, de Queiroz. *Pair-Trace Absorption Certificates for Regular
  Induced Subgraphs.* (2026) [arXiv:2604.23882](https://arxiv.org/abs/2604.23882)
- Valores exactos `f(n)`, `n ≤ 17`: Fajtlowicz–McColgan–Reid–Staton (1995) y McKay;
  ver [erdosproblems.com/82](https://www.erdosproblems.com/82)
