> **Archivo.** README del repo hasta el 25/12/2026, reemplazado por [`README.md`](../README.md) (inglés) y
> [`README.es.md`](../README.es.md). El texto es el original; sólo se ajustaron las rutas de los enlaces. Las dos
> figuras se rehicieron ese mismo día: acá se ven las nuevas, y las viejas están en el historial de git.

# Erdős #82 · subgrafos inducidos regulares

Cuaderno de trabajo de Ariel Levy sobre el problema 82 de Erdős, de julio a diciembre de 2026, hecho con asistencia
de agentes de IA. **El problema lo resolvieron otros**: en diciembre de 2026 Howe, Huffman, Kohlmeyer y Kruer
publicaron una prueba formal en Lean de `F(n)/log n → ∞`. Este repo no llegó a esa prueba. Lo que deja es el registro
de cinco meses de intentos, con sus resultados parciales y sus entierros, la recompilación independiente de la prueba
ajena y un trabajo posterior para sacarle una tasa explícita.

> **In short (English).** This is a working notebook on Erdős Problem #82 (regular induced subgraphs,
> `F(n)/log n → ∞`). The problem was settled in December 2026 by a formal Lean proof by Howe, Huffman, Kohlmeyer and
> Kruer. We did not find that proof. The repository records what we tried between August and December 2026, what
> survived (with its level of checking), what was refuted, an independent recompilation of their proof, and a reading
> of its thresholds that suggests an explicit rate. That rate is a reading, not a theorem. It also holds draft proofs of
> the two hypotheses of arXiv:2608.08169 v2. Most checks here are single-agent AI reviews, not peer review. The notes
> are in Spanish.

Versión anterior de este archivo: [`historia/readme_archivo_2026-12-25.md`](../historia/readme_archivo_2026-12-25.md),
con el detalle de las etapas de agosto.

## El problema

`F(G)` es el orden del mayor subgrafo **inducido** regular de `G`, y `F(n)` (o `f(n)`) es el mínimo de `F(G)` sobre los
grafos de `n` vértices. Erdős, Fajtlowicz y Staton preguntaron, hacia 1980, si `F(n)/log n → ∞`.

| Cota | Enunciado | De quién |
|---|---|---|
| inferior, cualitativa | `F(n)/log n → ∞` | Howe, Huffman, Kohlmeyer y Kruer, 2026: prueba formal en Lean, sin artículo |
| inferior, con constante | `F(n) ≥ (½ + ε)·log₂ n` | Ramsey diagonal: Campos, Griffiths, Morris y Sahasrabudhe |
| superior | `F(n) ≤ (√(2e) + o(1))·√n` | Dyson y McKay, [arXiv:2604.08215](https://arxiv.org/abs/2604.08215) |

Siguen abiertas una **tasa explícita** para `F(n)/log n` y la cota de potencia **`F(n) ≥ n^c`**.

## Cómo leer las etiquetas

Cada afirmación del repo lleva una de estas: **Probado**, **Reducción**, **Condicional**, **Medido**, **Parcial**,
**Refutado**, **Abierto**. Además dice quién la revisó.

- **Gate de un agente**: otra sesión de IA, de otro modelo o a ciegas, rehízo la cuenta o recompiló. Es lo máximo que
  tiene casi todo lo de acá.
- **Lectura**: alguien leyó el código o el texto y sacó una conclusión, sin que una máquina la verifique.
- Nada tiene revisión por pares, y nada tiene todavía el gate de varios agentes que el repo se exige antes de publicar.

## Estado al 25/12/2026

| Línea | Estado | Dónde |
|---|---|---|
| Prueba de #82 | Ajena. Un port público compila en Lean 4.36.0 con `propext`, `Classical.choice` y `Quot.sound`; enunciado cotejado con `formal-conjectures`. Recompilada acá desde un clon fresco | [procedencia](../review/2026-12-23/A_procedencia.md), [recompilación](../review/2026-12-23/B_recompilacion.md), [gate](../review/2026-12-23/GATE_coordinadora.md) |
| Tasa explícita | **Lectura, no teorema.** Con dos recortes nuestros que compilan, los umbrales bajarían de siete exponenciales iteradas a cuatro | [enjambre](../review/enjambre/TANDAS_3_A_8.md), [qué vale](../review/enjambre/APLICADO.md) |
| `F(n) ≥ n^c` | Abierta. Dieciséis rutas probadas contra un refutador: ninguna avanzó | [línea 4](../review/enjambre/TANDAS_3_A_8.md) |
| Hipótesis 4.1 y 4.3 de arXiv:2608.08169 v2 | Probadas en borrador, con gates de un agente. La 4.3, con un factor constante donde la v2 pedía `1+o(1)` | [4.1](../review/2026-12-23/H_hipotesis_4_1.md), [4.3](../review/2026-12-23/I_hipotesis_4_3.md), [LLT](../review/2026-12-23/K_llt_una_copia.md) |
| `F(G) ≥ c√n` en el modelo aleatorio por tipos | Probado en borrador, `c` sin calcular. François Charroin anunció antes ese orden, con constante explícita | [nota N](../review/2026-12-23/N_solapamiento_lineal.md), [cotejo](../review/enjambre/118_borrador_ajeno_web.md) |
| Borrador v3 del paper | Texto de reemplazo para la v2. Sin compilar y sin revisión a mano | [v3](../paper/v3/LEEME.md) |
| Paper A (reducción bifase) | Sin enviar. Su hipótesis (i) es falsa: un grafo de 8 vértices ya refuta el Problema (P). Revisión ciega de un agente; se está reescribiendo alrededor del resultado negativo; el PDF del repo es la versión vieja | [revisión](../review/2026-12-25/REVISION_paperA_hipotesis_i.md), [propuesta](../review/2026-12-25/PROPUESTA_cambio_paperA.md), [72](../review/enjambre/72_ruta_bifase_con_howe_de_endgame.md), [86](../review/enjambre/86_refutador_bifase_con_howe_de_endgame.md) |

Lectura de entrada para quien vaya a trabajar: [`AGENTS.md`](../AGENTS.md) y después [`MAPA.md`](../MAPA.md).

## Los caminos recorridos

![Los caminos recorridos entre agosto y diciembre de 2026](../docs/img/caminos.svg)

### 1. Modelo aleatorio y techo `√n` (agosto, retomado en diciembre)

- **v1 del paper por tipos.** Afirmaba `F(n) ≤ (√(2e)+o(1))√n` como teorema propio. Dyson y McKay mostraron que no
  estaba probado y lo probaron ellos.
- **v2**, [arXiv:2608.08169](https://arxiv.org/abs/2608.08169). Trata la dirección contraria: en una familia de modelos
  aleatorios por tipos, `F(G) ≥ n^{1/2−ε}` a.a.s., condicional a dos hipótesis (4.1, un límite local; 4.3, una cota de
  correlación). Trae 108 valores exactos de `F` certificados.
- **Diciembre.** Las dos hipótesis quedan probadas en borrador (informes H, I y K) y el exponente sube a `c√n`
  (nota N). El orden `√n` y las ventanas disjuntas ya estaban en el borrador de Charroin: la v3 le reconoce la
  prioridad. Lo propio es el camino de prueba por una sola copia.
- **Techo.** No se encontró ninguna construcción con `F = o(√n)`; sólo una barrera «módulo N»
  ([13](../review/enjambre/13_techo_bajo_raiz_de_n.md), gate 18).

### 2. Ramsey como piso: (RAM) (agosto y septiembre)

La idea era mejorar la constante de `F(n) ≥ g·log₂ n` por encima de la de Ramsey. Llegó a dos teoremas condicionales,
`T1 = 0,5356` y `T2 = 0,5224`, que dependen de un lema sin probar («la vara»). Se cerró el 16/08 por una razón de
fondo: el mayor homogéneo no pasa de `2·log₂ n`, así que ninguna ruta de Ramsey puede dar `F(n)/log n → ∞`. Se reabrió
en septiembre para probar la vara en un host fijo; quedó probada sobre el ensemble aleatorio y reducida, del lado del
host, a un lema agregado ((4a-ν), (HEAVY)) que sigue abierto. Congelada el 05/09.
Manuscrito: [`paper/ram/`](../paper/ram/). Explicación en prosa: [`divulgacion/`](../divulgacion/).

### 3. Ramsey como hipótesis: R1 (agosto)

Si el mayor homogéneo es `ω(log n)`, ya está. Entonces se puede suponer que el grafo es `C`-Ramsey. Esa hipótesis es
gratis y no pone techo. Sobre grafos `C`-Ramsey se probaron lemas de casi-gemelos y de riqueza de vecindarios, y la
dificultad quedó concentrada en un paso, (P-2), que resultó ser un teorema de límite local sobre un grafo **fijo**, donde
el análisis de Fourier no transporta. Quedaron abiertas las ramas de `k`-swaps y de rango bajo sobre `F₂`.

### 4. Reducciones deterministas (agosto a diciembre)

- **Paper A: reducción bifase por spread.** Un paso que retiene una fracción del grafo bajando la dispersión de grados,
  más un final en dispersión acotada, daría `F(n) ≥ n^c`. [`paper/retencion/`](../paper/retencion/). No se envió.
  El 25/12 quedó establecido que ese paso uniforme no existe: un grafo de 8 vértices ya lo impide para toda retención
  mayor que `½` ([revisión](../review/2026-12-25/REVISION_paperA_hipotesis_i.md)). La banda de tipos del mismo texto no
  depende de él.
- **Cruce modular.** Reformular con grados iguales módulo `q`. Cerrado con razón medida: su techo es
  `F_mod/f ≈ 1`, donde haría falta `≫ log n`.
- **F chico (septiembre y octubre).** Suponer `F(G) ≤ K log n` y sacar estructura. Sobreviven: el **filtro del injerto**
  (todo enunciado puntual sensible a agregar un gadget se rompe o equivale a #82: sólo sirven los agregados), poca
  estructura aditiva de las filas sobre `F₂`, y la **descomposición modular** (`F` chico fuerza un cociente primo de
  tamaño `exp(Ω(log n / log log n))`). [`documentos/equipo_2026-10-07/SINTESIS_2026-10-07.md`](../documentos/equipo_2026-10-07/SINTESIS_2026-10-07.md).
- **Noviembre.** El halving `P_L` de pareja fija **equivale** a #82. El **Teorema A** da un techo: los grafos
  uniformes de spread ≤ 2 tienen `F < m^{2/3+δ}`. **Q₀** («regular menos un vértice»): #82 la implica y la recíproca
  quedó abierta. La dicotomía de bloques con suma cero (ZS) es falsa ya en `s = 2`.
  [`documentos/objetivo_2026-11-13/`](../documentos/objetivo_2026-11-13/).
- **14 al 23 de diciembre.** Probados con gate de un agente: **B₂** débil simétrico, **E₁** (lejanía modular) y
  **(P)** (primos robustos), que dan hasta `(log n)²` en su régimen. Refutados A₀, B₀ y C₀. Ramas T, P, R y V
  cortadas con sus lemas probados. [`documentos/caminos_nuevos_2026-12-14.md`](../documentos/caminos_nuevos_2026-12-14.md).
- **Enjambre.** `F(R − v) ≥ √m` para `R` transitivo de orden potencia de primo y para Cayley resolubles
  ([07](../review/enjambre/07_potencia_regular_menos_vertice.md), gate 36). Dieciséis rutas hacia `n^c`: ocho caen con
  autor y refutador de acuerdo, y en las otras no se probó ningún lema.

### 5. La prueba de Howe y su tasa (23 al 25 de diciembre)

François Charroin avisó el 19/12 que había una prueba formal. Lo que se hizo con ella:

1. **Procedencia y recompilación.** El original de conjectures.io no se pudo bajar; se usó un port público, se cotejó
   el enunciado con `formal-conjectures` y se recompiló desde un clon fresco. Tres axiomas habituales, sin `sorry`.
2. **Corolarios.** Q₀ sale como corolario ([`Q0.lean`](../review/2026-12-23/Q0.lean)). Los enunciados del repo
   equivalentes a #82 pasan a ser ciertos; los del tipo «si `F ≤ K log n` con `K` fijo…» quedan vacuos.
3. **Tasa.** La prueba es cualitativa. Leyendo sus umbrales, la tasa que daría tal como está es
   `F(n) ≥ c·log n·(log₇ n)^{1/5}/(log₈ n)^{6/5}`, con `log_k` el logaritmo iterado `k` veces.
4. **Enjambre en una VM** (169 sesiones de dos modelos, 24 y 25/12). Detalle en la sección que sigue.

## La prueba de Howe por dentro, y lo que hicimos sobre ella

![La prueba de Howe por bloques y lo que hizo este repo](../docs/img/prueba_howe.svg)

Los 37 archivos tienen un mapa de lectura cada uno (informes 130 a 166 de [`review/enjambre/`](../review/enjambre/)). En
dos líneas, la arquitectura: se construye por rondas un inducido regular de tamaño `k = ⌈A·log n⌉`, con un banco de
vértices de reserva y una corrección entera exacta de los grados; la dicotomía de fondo es entre vecindarios «ricos»
y filas que se parten en clases; y cuando la suma de muchas filas se concentra, un teorema inverso (Marton, o PFR, en
versión entrópica y para torsión `m`) devuelve estructura de subgrupo.

**Lo que compila, con gate de un agente:**

| Recorte | Qué cambia | Efecto en la lectura |
|---|---|---|
| 02 | el testigo de `choose_sparse` pasa a ser logarítmico | saca una exponencial |
| 03 | los cuatro bloques se extraen a la vez, en lugar de encadenar `get_smalls` tres veces | saca dos |
| 01 + 02 + 03 (`Tres.lean`) | los tres juntos llegan al teorema final | `exp₇ → exp₄` |
| 40 | recorte de `prior_density` | bajaría a `exp₃`; hay una objeción sin resolver (65) |

**Lo que es lectura.** Los 249 filtros «para todo `n` grande» del Lean se leyeron dos veces, por rangos y con modelos
distintos, y ningún lector encontró una fila por encima de `exp₄` con 02 y 03. De ahí la tasa candidata
`F(n) ≥ c·log n·(log₄ n)^{1/5}/(log₅ n)^{6/5}`. **No es teorema**: el Lean no expone el umbral `N(C)`, y convertir la
lectura en prueba pide rehacer los umbrales con testigos explícitos. Hay 19 lemas de umbral explícito que compilan
(49 a 57 y 106 a 115), sin gate cruzado.

**Lo que no sale.** Tres cuellos quedan en `exp₄`: `tilt_window`, `pattern_uniform` y `prior_density`. El exponente
`1/5` viene de la constante `64·m³` del teorema inverso: moverlo pide un Marton con mejor dependencia en la torsión.
Dos mejoras de esa constante compilan (`32·m³` y `30·m³+1`), sin gate, y no cambian ninguna altura.

Tabla completa de qué vale y dónde quedó: [`review/enjambre/APLICADO.md`](../review/enjambre/APLICADO.md).
Dónde está cada dato: [`review/enjambre/DATOS.md`](../review/enjambre/DATOS.md).

## Qué tan cerca pasamos

Lectura de la coordinadora sobre los mapas, sin gate. No estuvimos cerca de la prueba. Tocamos varios de sus
ingredientes, sueltos, y nunca los armamos.

| Ingrediente de la prueba | Dónde aparece en este repo | Qué nos faltó |
|---|---|---|
| Suponer el mayor homogéneo `≤ C log n` | R1, agosto | nada: es el mismo punto de partida |
| Riqueza de vecindarios, con `n^{1/5}` excepciones | Kwan–Sah–Sauermann–Sawhney y Bukh–Sudakov, leídos en agosto | usarla para construir, no para contar |
| Dicotomía entre estructura y azar | filtro del injerto; «o vara o boost» de (RAM) | una dicotomía que termine en un regular |
| Filas como vectores sobre `F₂` y `ℤ/q`; sumas de filas con un átomo pesado | rama B, (RANK-R), «energía aditiva del espacio de filas» (26/08) | **el teorema inverso**. Llegamos al objeto y no teníamos Marton/PFR |
| Grados módulo `q` | cruce modular (cerrado en agosto), bloques con suma cero (enterrado en noviembre) | usarlo como test dentro de una construcción, no como reformulación |
| Cambio de medida exponencial | L2.2-ventana, lema Beta-tilteado | |
| Banco de reserva y gadgets | los vimos como **obstrucción** (el filtro del injerto) | verlos como herramienta |
| Corrección exacta de grados | halving y pareja variable, octubre y noviembre | un potencial que cierre |

Dos diferencias de fondo. Nosotros **contábamos** conjuntos regulares (segundo momento, límites locales) o
**reducíamos** a un subgrafo más chico; ellos **construyen** el subgrafo vértice por vértice. Y apuntábamos a `n^c`,
que sigue abierto, cuando el enunciado de Erdős pedía sólo superar `log n`.

## Lo que queda en pie de lo nuestro

Con gate de un agente, salvo indicación:

- Recortes 01, 02, 03 y 40 de la prueba de Howe, en Lean ([`review/enjambre/_gate_lean/`](../review/enjambre/_gate_lean/), `_gate38/`, `_gate40/`).
- Hipótesis 4.1 y 4.3 de la v2 y la cota `c√n` (H, I, K, N), con segundo gate en [`review/nube/`](../review/nube/).
- Q₀ como corolario de #82.
- B₂ débil simétrico, E₁ y (P). La parte cualitativa de E₁ y (P) sale de Bukh–Sudakov y de Narayanan–Sahasrabudhe–Tomon: sin novedad atribuida.
- `F(R − v) ≥ √m` en transitivos de orden potencia de primo y en Cayley resolubles.
- Teorema A: techo `m^{2/3+δ}` para grafos uniformes de spread ≤ 2.
- `P_L` de pareja fija equivale a #82; filtro del injerto; cota de ancho modular (esta última sin gate).
- El censo exacto: regulares de orden ≤ 14 y circulantes de orden primo ≤ 31. Primer circulante primo con
  `F(R − v) < (p−1)/2`: `p = 19`, conexiones `±{2,4,5}`, `8 < 9` (la parte de circulantes, rehecha por otro agente).
- 108 valores exactos de `F` con verificador independiente ([`paper/publicados/gist_108/`](../paper/publicados/gist_108/)).

## Lo que se cayó

Vale tanto como lo anterior: son meses que otro no tiene que repetir.

- La v1 del paper por tipos (Dyson–McKay, agosto).
- Toda ruta de Ramsey hacia #82: tope `2·log₂ n`.
- El cruce modular como reformulación.
- F-DENS para todo `K`: equivale a #82.
- Cobertura por bisecciones iguales; conteo aditivo global como decisor del halving.
- (COLA-e) en la clase; el cierre uniforme con `J₀` real; `(M4-j3)` bajo Ramsey sola.
- EST sin spread, COLAPSO A1, la cota 3/5 en cografos, «toda obstrucción es sustitución».
- La dicotomía (DIC) de bloques con suma cero, en `s = 2`.
- A₀, B₀, C₀ y el lema CL (diciembre).
- La barrera `O(log² n)` «de la arquitectura» de Howe: vale sólo para una pieza (`HasSample`).
- Sacar el cuello de `pattern_uniform` cambiando sus parámetros.
- Ocho rutas hacia `n^c`: simetría y órbitas, bifase con Howe de final, congruencia más casi-regular, banco por
  elección aleatoria dependiente, método polinomial, uniformidad local o estructura, conteo de grafos con `F` chico y
  grafos `F`-críticos. Varias caen porque su primer lema equivale a la meta.

Los entierros de agosto a octubre, con sus certificados: [`historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`](../historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md).

## Qué se puede publicar

Recomendación de la coordinadora. Nada salió todavía.

1. **Una v3 de arXiv:2608.08169**, con las dos hipótesis probadas y `c√n`. Antes hace falta revisión a mano,
   compilarla y resolver con François Charroin cómo se presenta, porque su borrador es anterior y más fuerte en el
   enunciado. Lo razonable es una nota conjunta o una v3 que lo cite como fuente del orden `√n`.
2. **Una tasa explícita para #82.** Depende de una prueba ajena que no tiene artículo. Sólo tiene sentido coordinada
   con sus autores: como aporte a su proyecto Lean (los recortes) o como apéndice.
3. **Resultados chicos**: `F(R − v) ≥ √m`, el Teorema A, las refutaciones con testigo. Material de nota corta, después
   de un cotejo de novedad que no se hizo.
4. **El método**: cómo se le saca un número a una prueba formal cualitativa, y el registro de lo que no funciona.

## Método

- **Etiquetas** en todo, y nada sale con una etiqueta mayor que la interna.
- **Gates adversariales con instrumento propio**: el revisor reescribe el predicado desde la fuente y no importa el
  código del autor. Los tres gates de agosto encontraron 13, 16 y 17 bloqueantes que la revisión a mano no vio.
- **Rutas con refutador**: cada idea nueva sale con otra sesión encargada de tirarla.
- **Leer una prueba formal por rangos, dos veces y con modelos distintos**, conciliar, y compilar cada cambio.
- **Trampas pagadas**, anotadas en [`AGENTS.md`](../AGENTS.md): el `m` chico, medir un objeto distinto del que pide el
  enunciado, la paradoja de Simpson con el tamaño, detectores que son cota inferior, comparar instrumentos sin aparear
  por semilla.

## Estructura del repositorio

```
README.md        este archivo
AGENTS.md        contexto operativo; se lee en cada sesión
MAPA.md          mapa de decisión, por etapas

review/          informes y gates fechados
  2026-12-23/      prueba de #82, hipótesis 4.1 y 4.3, nota N, borrador v3, ramas R y V
  enjambre/        169 informes del 24 y 25/12, el Lean de los recortes y los registros
  nube/            segundos gates y antecedentes
  2026-12-14/      caminos nuevos; revisión del borrador de Charroin
  factory/         fichas de olas
documentos/      notas técnicas por fecha (agosto a diciembre)
paper/
  v3/              puntero al borrador v3 y su estado
  publicados/      paquetes enviados a arXiv y los 108 certificados
  retencion/       paper A
  unificado/, ram/, r1b/   borradores de agosto
codigo/          solver exacto, experimentos, verificadores
divulgacion/     explicaciones en prosa
docs/img/        las dos figuras de este archivo
historia/        versiones anteriores de README, MAPA y AGENTS, y los entierros
```

## Límites

- La prueba de #82 es de otros, y lo que se recompiló es un port, no el original.
- Casi todos los gates son de un solo agente de IA. Ninguno reemplaza la revisión de un especialista.
- Las alturas de los umbrales son lectura. `c` no está calculada.
- El borrador v3 no está compilado ni revisado a mano.
- La VM de cómputo quedó apagada; los binarios de Lean se pueden rehacer con el Lean de `review/enjambre/`.

## Referencias

- **Howe, Huffman, Kohlmeyer, Kruer.** Prueba formal de `F(n)/log n → ∞`, 2026. Envío en conjectures.io; port público
  usado acá: ver [`A_procedencia.md`](../review/2026-12-23/A_procedencia.md).
- **Dyson, McKay.** *Ramsey numbers for regular induced subgraphs.* [arXiv:2604.08215](https://arxiv.org/abs/2604.08215).
- **Levy.** *The lower-bound problem for regular induced subgraphs of type-based random graphs*, v2. [arXiv:2608.08169](https://arxiv.org/abs/2608.08169).
- **Charroin.** Borrador sobre las hipótesis 4.1 y 4.3, 2026.
  <https://github.com/FrancoisCharroin/levy-regular-induced-subgraphs>
- **Alon, Krivelevich, Sudakov.** *Large nearly regular induced subgraphs.* [arXiv:0710.2106](https://arxiv.org/abs/0710.2106).
- **Krivelevich, Sudakov, Wormald.** *Regular induced subgraphs of a random graph.* [arXiv:0808.2023](https://arxiv.org/abs/0808.2023).
- **Kwan, Sah, Sauermann, Sawhney.** *Anticoncentration in Ramsey graphs and a proof of the Erdős–McKay conjecture.* Forum Math. Pi 11 (2023).
- **Campos, Griffiths, Morris, Sahasrabudhe.** *An exponential improvement for diagonal Ramsey.*
- **Barvinok, Hartigan.** *The number of graphs and a random graph with a given degree sequence.* RSA 42 (2013).
- **Isaev, McKay.** *Complex martingales and asymptotic enumeration.* RSA 52 (2018).
- **McKay, Wormald.** *Asymptotic enumeration by degree sequence of graphs of high degree.* European J. Combin. 11 (1990).
- **Gowers, Green, Manners, Tao.** Conjetura de Marton (PFR): es el teorema inverso que la prueba formal porta.
- Página del problema: <https://www.erdosproblems.com/82>

El resto de la bibliografía de las etapas de agosto está en la versión archivada de este archivo.

---

Autor: **Ariel Levy**. Análisis, cómputo y redacción hechos con asistencia sustancial de IA (Claude, de Anthropic, y
otros modelos), declarada en cada informe.
