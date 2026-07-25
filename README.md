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

### 1. Valores exactos nuevos: `f(18) = … = f(23) = 6` ✅ *(certificados)*

McKay tenía los valores exactos hasta `n = 17` (`f(16)=5`, `f(17)=6`). Acá se extienden **seis**
términos, con demostración:

- **Lema de monotonía:** `f` es no decreciente. *(Al borrar un vértice de un grafo de n+1
  vértices, el subgrafo regular inducido garantizado en el de n vértices sigue siendo
  inducido en el original.)*
- Por monotonía + `f(17)=6` ⟹ `f(n) ≥ 6` para todo `n ≥ 17`.
- Se hallaron grafos explícitos en 18, 19, 20, 21, 22 y 23 vértices con `F = 6`, **verificados
  exactamente** por programación entera (hasta 120 s por grado) ⟹ `≤ 6`.

Son **seis términos nuevos** de la secuencia. McKay llegaba a `n = 17`. El salto `6 → 7` está
en `n ≥ 24`; la búsqueda de un testigo en `n = 24` está en curso.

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

### 3. La base ya es un teorema (y sale de Gallai, no de FK)

Dos resultados clásicos dan la base de la escalera, **incondicionalmente y sin asumir estructura**:

- **Gallai** (ver Lovász, *Combinatorial Problems and Exercises*, Problema 5.17): todo grafo
  admite una partición `V = V₁ ∪ V₂` con `G[V₁]` y `G[V₂]` de grados **todos pares**. Tomando la
  parte mayor:

```
M₂(G) ≥ n/2      para todo grafo — es MD en q=2 con la constante EXACTA c=1
```

- **Ferber–Krivelevich** (2021, Adv. Math., arXiv:2009.05495): todo grafo sin vértices aislados
  tiene un subgrafo inducido de tamaño `≥ n/10000` con todos los grados **impares**. Es el
  enunciado *impar*, más difícil; da una constante peor pero es el que se necesita cuando el
  residuo importa (p.ej. en la Prop B).

Esto es clave: las 13 herramientas estándar evaluadas antes (DRC, containers, regularidad,
espectrales, etc.) fallan **porque asumen estructura que los grafos extremales no tienen**.
Gallai y FK cruzan ese muro.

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
(`Z/2^k` no es cuerpo), así que es un **lift de Hensel**. El acarreo se escribe exacto:
para `s = |N(v) ∩ R|`,

```
s mod 4 = 2·Q_v(1_R) + L_v(1_R)  (mod 4),    Q_v(y) = Σ_{u<u' ∈ N(v)} y_u y_u'  (mod 2)
```

O sea: **el acarreo es una forma cuadrática sobre F₂** (la 2ª simétrica elemental).

### 7. Cómo funciona realmente Ferber–Krivelevich, y las tres fallas mod 4

Leyendo la prueba, sus dos motores son el **Teorema de Gallai** (partición en dos partes de
grados pares — álgebra lineal sobre F₂) y el **truco de paridad aleatoria**
(`Pr[grado impar en D' aleatorio] = ½` exacto). La arquitectura es una dicotomía sobre
`L(G;β) = {v : ∃u∼v con |N(u)∖N(v)| ≥ β|N(u)∪N(v)|}`.

Y la prueba de Gallai usa **tres** hechos de cuerpo, y `Z/4` rompe **los tres**:
1. Los términos cruzados `2·Σ_{i<j}` se anulan (`2=0` en F₂). En `Z/4` sobreviven como `2Q(z)`
   — exactamente el acarreo.
2. `δ ⊥ ker(M) ⟹ δ ∈ Im(M)` es dualidad de **espacios vectoriales**; falla sobre el anillo `Z/4`.
3. `x ∈ {0,1}` es gratis sobre F₂ (`{0,1} = F₂`), pero es restricción real sobre `Z/4`.

Por eso parchear una sola no alcanza.

### 8. Los dos lemas de absorción y el testigo conjunto

- **Lema 7.1** *(demostrado)*: si cada vértice "malo" tiene ≥3 vecinos **privados** en el
  absorbedor, cualquier objetivo mod 4 es alcanzable (incluir 0–3 privados; al ser privados las
  correcciones son independientes).
- **Lema 7.2** *(demostrado, vía sumas de Gauss sobre F₂)*: si las formas lineales son
  independientes y toda combinación `Q_T` tiene rango ≥ 4k+2, el sistema tiene solución. Más
  débil que 7.1: pide solo ~4k vecinos en el absorbedor, sin privacidad.
- **Testigo conjunto** *(derivado vía Ramsey clásico)*: `R(4,t)=O(t³)` ⟹ un host con
  `α ≤ d^{o(1)}` no puede ser K₄-libre ⟹ `#K₄ ≥ d^{4−o(1)}` ⟹ por la identidad de promediado
  (`Σ_{triángulos} |vecinos comunes| = 4·K₄`, exacta) **algún triángulo tiene ≥ d^{1−o(1)}
  vecinos comunes**.

### 9. La torre 2-ádica: la cuenta, y el umbral

Dos pérdidas por nivel: selección de residuo (factor 2, **independiente de k**) y escape
(`c·d/log¹²n` en host Ramsey, **polilogarítmica**). Con factor `L` por nivel,
`M_q ≥ n/L^{log₂q}` y el cruce da

```
log q* = log n / (1 + log₂ L)
```

| pérdida por nivel | log q* | veredicto |
|---|---|---|
| `log^a n` (polylog) | Θ(log n / log log n) | ✅ **gana**: `q* = n^{Θ(1/log log n)} = ω(log n)` |
| `2^{(log n)^b}`, b<1 | Θ((log n)^{1−b}) | ✅ gana |
| `n^ε` (ε fijo) | Θ(1/ε) = O(1) | ❌ **destruye el argumento** |

O sea: **si la cadena se completara, daría `f(n) ≥ n^{Θ(1/log log n)}`** — muy por encima de
`log n`. *(Caveat: asintótico con umbral enorme; `q*/log n` recién pasa 1 cerca de `n ≈ 10³²⁰`.)*

### 10. Estado del ataque: qué está probado y qué falta

| pieza | estado |
|---|---|
| `f(18)=…=f(23)=6` | ✅ demostrado |
| criterio terminal y cruce `F ≥ M_{q*}` | ✅ demostrado |
| `M₂ ≥ n/2` (= MD en q=2 con c=1) | ✅ demostrado (Gallai) |
| Props A, B, C (complemento, blow-ups) | ✅ demostrado |
| Lemas de absorción 7.1 y 7.2 | ✅ demostrado |
| identidad de promediado + derivación Ramsey | ✅ demostrado |
| la cuenta de la torre y su umbral | ✅ demostrado |
| rama expansión mod 4 | ✅ **cerrada** — degradación polylog, consistente con la torre |
| **rama `\|L\|` chico mod 4** | ❌ **ABIERTO** — pero ahora el obstáculo es la autorreferencia (§11), no la circularidad |

**El hueco.** La rama `|L|` chico de FK produce clusters casi-clique y les aplica su Lema 2.1
(`f_o ≥ Δ/2`), cuya prueba aplica **Gallai a un vecindario** — en mod 4 eso es el enunciado
que se quiere probar. **Circular.**

**Siete rutas intentadas, cada una descartada por razón medida:**

| ruta | falla porque |
|---|---|
| descartar pares defectuosos | el ruido en un cluster de FK es **proporcional** (`Θ(βnd)`), no `O(1)` ⟹ cuesta ≫ n |
| extraer un clique del cluster | casi-clique con fracción fija faltante no tiene clique proporcional: `ω/s = 0.60, 0.50, 0.35, 0.21` para `s=20,40,80,160` |
| complemento (grado máx ≈ 0.15s) + independiente | da solo `O(1)` vértices |
| esperar que la rama sea vacía | **se activa**: `\|L\|/n = 0` en `K₃₀` (vs 1 en `K₁₂`, Paley, aleatorios) |
| descomponer en condiciones mod 2 sobre pares | la 1ª (`t_v` par) es lineal ✓, pero la 2ª pide el **segundo bit del conteo de defectos** — el acarreo reaparece |
| ciclos en el grafo de defectos | muere en la barrera **inducido / no-inducido**: un ciclo corrige grados pero el conjunto resultante no queda inducido |
| medir si la rama es cierta (vía `M_4` en casi-cliques) | **no decide**: el ILP no pasa de `s ≈ 56` y el heurístico de peeling es más débil que la cota trivial del clique |

La quinta **localiza** el hueco: toda la dificultad de la rama se concentra en el segundo bit
del conteo de defectos. Si se pudieran elegir pares con `t_v ≡ 0` exacto (no solo par), la
condición 2 sería lineal y la rama cerraría.

**La rama de expansión, en cambio, sí cerró.** La contabilidad completa
(`expansion_bookkeeping.py`) da degradación **polylog** por nivel diádico, que es exactamente el
régimen que la torre tolera (§9). Requiere reescalar el umbral de salida de FK de `4n/T` a
`n/log¹²n`, que es legítimo porque `n/log¹²n ≤ δn/44` para `n` grande. Queda una sola rama
abierta, no dos.

**Qué dice la medición sobre la rama abierta.** Si la rama fuera cierta, `M_4/s` debería
mantenerse acotado por abajo en casi-cliques fieles a FK. Medido:

| `s` | 20 | 32 | 44 | 56 |
|---|---|---|---|---|
| `ω/s` (clique) | 0.450 | 0.406 | 0.386 | 0.375 |
| `M_4/s` **exacto** (ILP) | **0.700** | **0.438** | 0.386 | ≥0.375 |

A `s = 20` y `32` el `M_4` exacto **supera** a la cota del clique — o sea `M_4` es genuinamente
más que un clique. Pero el rango es corto y **no decide** el límite. Con cotas inferiores
heurísticas se llega a `s = 400` (`M_4/s` de 0.43 a 0.20, decae lento), pero ahí el valor está
dominado por el clique y tampoco distingue "tiende a constante" de "tiende a 0". **Decidirlo
necesita un solver mejor, no más CPU** (ver Limitaciones).

### 11. ★ Herramienta nueva: absorción por suma cero (Davenport) sobre `Z_4`

Las siete rutas muertas son todas de dos familias: **álgebra lineal sobre un cuerpo**, o
**absorción local**. Y las tres fallas mod 4 diagnosticadas en §7 son fallas *de cuerpo*
(`2 ≠ 0`, la dualidad, `x∈{0,1}` no libre). Faltaba una herramienta que no fuera ninguna de las
dos cosas.

Leyendo Scott, *On graph decompositions modulo k*, su Lema 2 usa el teorema de
**van Emde Boas–Kruyswijk / Meshulam** sobre la **constante de Davenport** de un grupo abeliano
finito: toda sucesión suficientemente larga tiene una subsucesión de **suma cero**. Scott lo usa
asignando a cada arista `xy` el vector `1(x)+1(y) ∈ Z_k^S`; una subsucesión de suma cero *es* un
subgrafo con grados divisibles por `k`.

*(Nota: el teorema de Scott en sí no sirve directo — es partición de **aristas** en subgrafos,
no subconjuntos **inducidos** de vértices, así que no da `M_k ≥ n/k` por palomar. Lo que sirve es
la maquinaria.)*

**Por qué esta herramienta es distinta:**

1. **No necesita cuerpo.** Funciona sobre `Z_4` directamente ⟹ ataca de frente la falla (2).
2. **Maneja `Ω(n)` vértices malos**, no `O(1)`. Ese era el asesino: tras aplicar Gallai mod 2
   quedan `≈ s/4` vértices con el segundo bit mal — lineal en `s` — y el Lema 7.1 (vecinos
   privados) solo aguanta pocos.

**Lema 7.3 candidato, medido** (`zerosum_absorption.py`): dados `B` malos, absorbedor `W` y
objetivos **arbitrarios** `t_v ∈ Z_4`, ¿existe `R ⊆ W` con `|N(v)∩R| ≡ t_v (mod 4)` para todo
`v ∈ B`?

| `\|B\|` | ratio 1.5 | 2.0 | **3.0** | 4.0 |
|---|---|---|---|---|
| 5 | 42% | 50% | 92% | 100% |
| 8 | 8% | 67% | **100%** | 100% |
| 12 | 17% | 50% | **100%** | 100% |
| 16 | 0% | 67% | **100%** | 100% |

**El umbral es una razón CONSTANTE ≈ 3 y no crece con `b`** — exactamente `D(Z_4^b) ≈ 3b+1`.
Con `b ≈ s/4` eso pide `|W| ≈ 3s/4`: linealmente compatible con el presupuesto. Es la primera
vez en el ataque que los órdenes cierran.

**Lo que NO está resuelto.** Falta la **autorreferencia**: `R` corrige los grados de `B`, pero
los vértices de `R` también deben terminar con el grado correcto, y eso no es un problema de
suma cero puro. La rama sigue **abierta**; lo que cambió es que hay una herramienta con el orden
de magnitud correcto, y un obstáculo concreto y aislado en vez de una circularidad.

### 12. Auditoria: el marco del cruce no pierde nada

Nunca habiamos chequeado si el corolario `F(G) >= M_{q*}` es **ajustado** o si pierde. Auditado
(`audit_combinatorial.py`), con `F` exacto por ILP y la escalera recalculada con HiGHS:

| grafo | n | `M2` | `M4` | `M8` | `M16` | `q*` | `F` | `F - M_{q*}` |
|---|---|---|---|---|---|---|---|---|
| circulante | 16 | 16 | 16 | 16 | 16 | 16 | 16 | **0** |
| extremal | 16 | 12 | 8 | 6 | 6 | 8 | 6 | **0** |
| extremal | 18 | 15 | 10 | 7 | 7 | 8 | 7 | **0** |
| extremal | 20 | 14 | 10 | 8 | 8 | 8 | 8 | **0** |
| extremal | 22 | 18 | 11 | 8 | 8 | 8 | 8 | **0** |
| extremal | 24 | 18 | 10 | 9 | 9 | 16 | 9 | **0** |

**`F = M_{q*}` exactamente, 6 de 6.** No es una cota inferior floja: da el valor exacto. O sea
que **el marco del cruce no pierde informacion en los extremales**: si se prueba el teorema del
ascenso, se cobra el resultado completo, sin una perdida escondida entre `M_{q*}` y `F` que se
coma la ganancia. Es la validacion mas fuerte que tiene el enfoque.

**Correccion de atribucion (hallada en la misma auditoria).** Se venia diciendo que *el caso q=2
de MD es exactamente Ferber-Krivelevich*. **Es incorrecto.** MD en `q=2` pide grados `= mismo
valor mod 2`, y **todo-par ya lo satisface**: eso es **Gallai**, `M2 >= n/2`, elemental, algebra
lineal sobre `F2`. FK prueba todo-**impar**, que es mas difícil y da `n/10000`. Para MD, Gallai es
5000x mejor *y* mas elemental. Corta en dos direcciones:

- **(+)** la base de MD es mas solida y elemental de lo que decia el writeup;
- **(-)** se debilita el argumento "MD generaliza un teorema difícil ya probado": en `q=2` el
  teorema que generaliza es elemental. El salto real sigue estando en `q >= 3`.

El valor de FK para este ataque es **metodologico** (la arquitectura de dicotomia que estamos
levantando), no el enunciado.

### 13. El camino a la resolucion

Todo el problema se reduce a **un solo enunciado**. Con `C` = perdida por nivel diadico:

```
f(n) >= n^{1/(1+log2 C)}
```

- `C = polylog(n)` implica `f(n) >= n^{Theta(1/log log n)}` implica **#82 resuelto** (aplasta `log n`)
- `C = n^eps` implica `f(n) >= O(1)` implica nada

> **TEOREMA DEL ASCENSO (el objetivo):** para todo `q`, `M_{2q}(G) >= M_q(G) / polylog(n)`.

| # | hito | estado |
|---|---|---|
| 1 | Gallai mod 4 es cierto | midiendo (`gallai_mod4_truth.py`) |
| 2 | rama de expansion mod 4 | CERRADA (degradacion polylog) |
| 3 | autorreferencia a razon constante | midiendo (`selfreference_scale.py`) |
| 4 | rama L chico implica **ascenso 2 a 4** | falta |
| 5 | **uniformidad en `q`** (todo `q` a `2q`) | falta |
| 6 | ensamblar, `C = polylog`, #82 | mecanico si 4 y 5 |

**Por que el hito 5 es la razon para apostar a la suma cero.** Toda la artilleria previa era
algebra lineal sobre `F2`, y eso esta estructuralmente clavado en `q=2`: no se uniformiza. La
teoria de suma cero funciona sobre `Z_m` para **cualquier** `m` (Davenport de `Z_m^b`). Es la
unica herramienta del arsenal que puede dar el hito 5, no solo el 4.

**Medicion de la autorreferencia** (`selfreference_attack.py`). Umbral de la razon `|W|/|P|` con
las condiciones autorreferenciales impuestas:

| P | ratio 4 | 6 | 9 | 12 |
|---|---|---|---|---|
| 4 | 30% | 80% | **100%** | 100% |
| 6 | 10% | 80% | **100%** | 100% |
| 8 | 0% | 40% | 90% | *(midiendo)* |

El umbral esta en razon ~9 (un 3x sobre el 3 de Davenport puro). En `|P|=4` y `6` es el mismo;
en `|P|=8` bajo a 90%, que puede ser ruido o el arranque de un decaimiento. **Sin veredicto hasta
que cierre el test de escala**: si el umbral crece con `|P|`, la ruta muere como las otras siete.

Dos cosas medidas y descartadas en el camino: el **prefiltrado** de `W` a `|N(w) cap P| = 0 (mod 4)`
**empeora** (achica `W` por factor 4 y mata la libertad de suma cero), y **maximizar `|R|` es al
reves**: las condiciones autorreferenciales son una por vertice *de* `R`, asi que hay que
**minimizar** `|R|`.

## Estructura del repositorio

```
documentos/
  writeup_crossover_attack_EN.md      ← ★ Nota formal (EN) para circular; afirmaciones
                                         etiquetadas Probado / Reducción / Abierto / Condicional
  demostraciones_paso_a_paso.md      ★ cada demostración desarrollada línea por línea (ES)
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
  test_all_claims.py         ★ suite de verificación: TODAS las afirmaciones (16/16 pasan)
  gallai_mechanism.py        Gallai derivado y verificado (Mx = diag(M) sobre F₂)
  twin_reduction.py          Prop C: Gallai mod 4 en blow-ups
  expansion_mod4.py          rama expansión mod 4 (3 privados + X independiente)
  expansion_bookkeeping.py   contabilidad de la rama de expansión (degradación polylog)
  nearclique_mod4.py         M_4 en casi-cliques (documenta los 5 sesgos eliminados)
  step1_M4_scale.py          cotas inferiores de M_4 hasta s=400 sin ILP
  longrun_M4_exact.py        M_4 exacto por ILP, corrida larga con guardado incremental
  bench_solvers.py           CBC vs HiGHS en el MIP de M_4
  certify_f24.py             búsqueda de testigo F=6 en n=24
  joint_witness.py           testigo conjunto: escape sobre triples independientes
  averaging_proof.py         identidad de promediado (Σ = 4·K₄)
  ramsey_closes.py           el conteo de K₄ vía R(4,t)=O(t³)
  tower_calculation.py       la cuenta de la torre 2-ádica y su umbral
  route5_pair_reduction.py   ruta 5: mod 4 = dos condiciones mod 2 sobre pares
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

python test_all_claims.py          # ★ verifica TODAS las afirmaciones (16/16)
python gallai_mechanism.py         # deriva y verifica el Teorema de Gallai
python twin_reduction.py           # Prop C: Gallai mod 4 en blow-ups
python expansion_mod4.py           # rama expansión mod 4
python averaging_proof.py          # identidad de promediado (Σ = 4·K₄)
python ramsey_closes.py            # el conteo de K₄ vía R(4,t)=O(t³)
python tower_calculation.py        # la cuenta de la torre y su umbral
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
5. **Un test puede estar sesgado de cinco maneras distintas antes de medir lo que se cree.** En
   el test de casi-cliques hubo que eliminar: complemento regular (volvía el host casi-regular),
   vértices de grado 0 (formaban un clique escondido), tope fijo que no escalaba con `s`,
   veredicto emitido antes de tiempo, y un heurístico de peeling **más débil que la cota trivial
   del clique** (reportaba `0.048s` donde el clique da `0.20s`). Regla que salió de ahí: toda
   cota inferior se reporta como el **máximo** con la cota trivial, así un fallo del buscador
   nunca se confunde con una señal.

6. **Para escalar, buscar fórmulas antes que más cómputo.** En familias estructuradas `M_q` se
   calcula exacto (`exact_Mq_structured.py`), lo que dio datos a `n = 53.248` — 2000× más
   grande que el alcance del ILP — y validó el diccionario del exponente.

## Limitaciones

- **No se resuelve la conjetura.** Falta romper la circularidad de la rama `|L|` chico (§10).
  La rama de expansión sí quedó cerrada (degradación polylog).
- **Nada de esto pasó por revisión de un matemático.** En el desarrollo se descartaron 9 rutas y
  se refutaron 2 conjeturas propias, siempre por medición; las piezas que quedaron en pie tienen
  demostración escrita (`documentos/demostraciones_paso_a_paso.md`) y verificación computacional
  (`codigo/test_all_claims.py`, 16/16), pero la probabilidad de un hueco no detectado no es baja.
  El eslabón menos verificado es la contabilidad de la rama de expansión.
- El programa daría `f(n) ≥ n^{Θ(1/log log n)}`, no el `√n` del MD fuerte, y con **umbral
  asintótico enorme** (`q*/log n` recién pasa 1 cerca de `n ≈ 10³²⁰`).
- **Cuello de botella computacional: es el solver, no la CPU.** CBC hace `F(G)` exacto hasta
  `n ≈ 30` y no cierra el MIP de `M_4` más allá de `s ≈ 56`. Es un MIP con big-M: el árbol de
  búsqueda crece exponencialmente, así que **más núcleos no lo arreglan** (paralelizar un
  branch-and-bound da un factor constante, no cambia el régimen). Lo que sí mueve la aguja es
  cambiar de solver — HiGHS (libre, `pip install highspy`) o Gurobi. `bench_solvers.py` mide el
  head-to-head en el MIP concreto.

## Referencias

- **[Gallai]** El teorema de Gallai (partición en dos partes de grados pares); demostración en
  L. Lovász, *Combinatorial Problems and Exercises*, 2ª ed., AMS Chelsea, Problema 5.17.
- **[Caro]** Y. Caro. *On induced subgraphs with odd degrees.* Discrete Math. 132 (1994), 23–28.
- **[Scott]** A. D. Scott. *Large induced subgraphs with all degrees odd.* Combin. Probab. Comput.
  1 (1992), 335–349; y *On induced subgraphs with all degrees odd.* Graphs Combin. 17 (2001).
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
