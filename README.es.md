[English](README.md) · **Español**

# Problema 82 de Erdős: subgrafos inducidos regulares

Cuaderno de trabajo de Ariel Levy, de julio a diciembre de 2026, hecho con agentes de IA.

- **El problema.** Todo grafo de `n` vértices contiene un subgrafo inducido regular. ¿Qué tan grande lo podemos pedir
  siempre? Erdős, Fajtlowicz y Staton preguntaron, hacia 1980, si su tamaño tiene que crecer más rápido que `log n`.
- **Lo resolvieron otros.** En diciembre de 2026 Will Howe, Grant Huffman, Jensen Kohlmeyer y Liam Kruer dieron una
  prueba formal en Lean de que sí. Nosotros no encontramos esa prueba.
- **Qué aporta este repo.** Una recompilación independiente de su prueba, [cuatro recortes](#los-cuatro-recortes) sobre
  ella con los que el teorema sigue saliendo en Lean, pruebas en borrador para un modelo aleatorio, y el registro de lo
  que intentamos y de lo que se cayó. Que un recorte compile no prueba que el umbral haya mejorado. Según nuestra lectura
  algunos lo bajan; nadie lo probó.
- **Qué sigue abierto.** Una tasa explícita para `F(n)/log n` y una cota de potencia `F(n) ≥ n^c`.

Casi todas las revisiones de acá las hizo **un solo agente de IA**. Nada tiene revisión por pares. La mayoría de las
notas está en español.

## El problema en una figura

<img src="docs/img/problema.svg" width="640" alt="Izquierda: un grafo de 8 vértices con el grado de cada uno. Derecha: el mismo grafo con su mayor subgrafo inducido regular marcado, un ciclo de 5 vértices.">

`F(G)` es el orden del mayor subgrafo **inducido** regular de `G`: se eligen vértices, se conservan todas las aristas
entre ellos, y todos los grados tienen que coincidir. `F(n)` es el mínimo de `F(G)` sobre los grafos de `n` vértices.

| Cota | Enunciado | De quién |
|---|---|---|
| inferior, cualitativa | `F(n)/log n → ∞` | Howe, Huffman, Kohlmeyer y Kruer, 2026. Prueba formal en Lean, todavía sin artículo |
| inferior, con constante | `F(n) ≥ (½ + ε)·log₂ n` | Ramsey diagonal: Campos, Griffiths, Morris y Sahasrabudhe |
| superior | `F(n) ≤ (√(2e) + o(1))·√n` | Dyson y McKay, [arXiv:2604.08215](https://arxiv.org/abs/2604.08215) |

## Qué hay acá

| Resultado | Estado | Leer |
|---|---|---|
| **La prueba de #82** | Ajena. Un port público compila en Lean 4.36.0 sólo con `propext`, `Classical.choice` y `Quot.sound`. La recompilamos desde un clon fresco y cotejamos el enunciado con `formal-conjectures`. No pudimos conseguir el envío original | [procedencia](review/2026-12-23/A_procedencia.md), [recompilación](review/2026-12-23/B_recompilacion.md) |
| **Cuatro recortes sobre esa prueba** | El teorema sigue saliendo en Lean; el 01 sólo llegó en un archivo junto con 02 y 03. A cada uno lo revisó un agente de IA | [tabla](#los-cuatro-recortes), [qué vale](review/enjambre/APLICADO.md) |
| **Una tasa explícita** | **Lectura, no teorema.** Ver [más abajo](#la-prueba-por-dentro) | [lectura de umbrales](review/enjambre/TANDAS_3_A_8.md) |
| **Las dos hipótesis de arXiv:2608.08169 v2** | Pruebas en borrador, revisadas por un agente cada vez. La 4.3 se prueba con un factor constante donde la v2 pedía `1+o(1)` | [4.1](review/2026-12-23/H_hipotesis_4_1.md), [4.3](review/2026-12-23/I_hipotesis_4_3.md), [límite local](review/2026-12-23/K_llt_una_copia.md) |
| **`F(G) ≥ c√n` en el modelo aleatorio por tipos** | Prueba en borrador, `c` sin calcular. **La prioridad del orden `√n` es de François Charroin**: su borrador, anterior, lo afirma con constante explícita | [nota](review/2026-12-23/N_solapamiento_lineal.md), [su borrador](https://github.com/FrancoisCharroin/levy-regular-induced-subgraphs) |
| **No hay paso uniforme que contraiga la dispersión de grados** | Borrador. Responde que no a una pregunta nuestra; un grafo explícito de 8 vértices ya resuelve el caso de las mitades. Lo revisó un agente de IA | [revisión](review/2026-12-25/REVISION_paperA_hipotesis_i.md) |
| **`F(G)` de 108 grafos del modelo por tipos** | Exacto, certificado con CP-SAT. No son valores de `F(n)` | [datos y código](paper/publicados/gist_108/README.md) |

**¿Alcanza el factor constante de la 4.3 para `c√n`?** Sí, hasta donde llega el borrador. Se usa en el segundo momento
dentro de una ventana de tipos, para solapamientos `2 ≤ κ ≤ c₀y` de dos conjuntos de `y` vértices. Da una probabilidad
acotada por abajo, y las ventanas disjuntas la llevan cerca de 1 ([nota, §4](review/2026-12-23/N_solapamiento_lineal.md),
prueba del Teorema 1.4 en [`paper/v3/main.tex`](paper/v3/main.tex)). Pasó dos revisiones de un agente cada una
([primera](review/2026-12-23/GATE_N.md), [segunda](review/nube/GATE2_N.md)); la segunda supone la hipótesis 4.1 y el
límite local de una copia.

**Qué comprueban los 108 valores.** [`verificar_108.py`](paper/publicados/gist_108/verificar_108.py) reconstruye cada grafo
guardado, pide un conjunto regular de orden `F` cuyo tamaño y grados se chequean fuera del solver, y exige `INFEASIBLE` en
`F+1` para todo grado. La cota superior confía en CP-SAT.

Los papers, y cuáles son públicos, están en [`paper/README.md`](paper/README.md).

## Qué tan cerca quedamos de probar el problema 82, y por qué no llegamos

<img src="docs/img/cercania.svg" width="640" alt="Tres metas: F(n)/log n → ∞, probada por otros; una tasa explícita, candidata y no teorema; F(n) ≥ n^c, abierta. Debajo de cada una, dónde se cortó cada camino de este repo. El mismo contenido está en el texto que sigue.">

Hay tres metas, cada una más fuerte que la anterior. **No probamos ninguna.**

- **`F(n)/log n → ∞`** es el problema 82. Lo probaron Howe, Huffman, Kohlmeyer y Kruer, en Lean y
  todavía sin artículo ni revisión por pares. Acá recompilamos un port público, y compila.
- **Una tasa explícita** sigue abierta. Tenemos una candidata con `log₄`, el logaritmo iterado cuatro veces.
  Es una lectura, no un teorema.
- **`F(n) ≥ n^c`** no es parte del problema 82. Sigue abierta.

Dónde se cortó cada camino hacia el problema 82:

- **Ramsey como piso.** No podía alcanzar ni saliendo todo bien: el mayor homogéneo puede quedarse en `2·log₂ n`.
- **Ramsey como hipótesis.** Faltó un teorema de límite local para un grafo *fijo*. Los de dimensión creciente que
  cotejamos suponen aristas al azar ([índice](documentos/R1_INDICE_2026-08-17.md)).
- **Reducciones.** Varios enunciados resultaron equivalentes al propio problema 82. No eran un escalón más fácil.
- **Frente a la prueba de ellos.** No teníamos el teorema inverso (PFR). Además contábamos conjuntos regulares, y ellos
  construyen uno.

En la tasa, el Lean no dice desde qué `n` vale el teorema. Según nuestra lectura, con dos de nuestros recortes (02 y 03)
ese umbral baja de siete a cuatro exponenciales iteradas, y tres lemas lo mantienen ahí:

- `pattern_uniform`: con la tolerancia del banco fija, cambiar los emisores o el exponente 27 no lo saca
  ([39](review/enjambre/39_recorte_pattern_uniform.md), revisado por un agente).
- `prior_density`: el [recorte 40](review/enjambre/40_recorte_prior_density.md) compila hasta el teorema final y lo
  revisó un agente. Que baje el umbral es lectura. Si la lectura vale, la candidata pasaría a `log₃`.
- `tilt_window`: el [recorte 02](review/enjambre/02_tasa_choose_width.md) achica lo que recibe.
  El [recorte 01](review/enjambre/01_tasa_tilt_window.md) cambia el lema mismo, pero según nuestra lectura no baja nada
  sumado a 02 y 03.

Hacia `F(n) ≥ n^c` probamos 17 rutas: 0 probadas, 2 refutadas, 3 cortadas y 12 parciales. Ninguna avanzó. Ese resumen
([174](review/enjambre/174_cierre_lineas_3_y_4.md)) es de un solo agente y no tiene revisión.

**Qué haría falta.** Para la tasa, escribir en Lean el umbral como función explícita. Para `n^c`, como primer paso, una
ruta cuyo primer lema no equivalga a la meta.

## Los caminos recorridos

<img src="docs/img/caminos.svg" width="640" alt="Cinco líneas de trabajo sobre un eje de agosto a diciembre de 2026, con una marca que dice cómo terminó cada resultado. El mismo contenido está en el texto que sigue.">

**1. Modelo aleatorio y techo `√n`.** La versión 1 del paper por tipos afirmaba la cota superior `(√(2e)+o(1))√n` como
teorema propio. Dyson y McKay mostraron que no estaba probada, y la probaron ellos. La
[versión 2](https://arxiv.org/abs/2608.08169) va en la otra dirección, `F(G) ≥ n^{1/2−ε}` en el modelo, condicional a
dos hipótesis. En diciembre salieron pruebas en borrador de las dos, y el orden `c√n`, cuya prioridad es de Charroin. No
encontramos ninguna construcción con `F = o(√n)`, sólo una barrera con límites declarados
([13](review/enjambre/13_techo_bajo_raiz_de_n.md)).

**2. Ramsey como piso.** Dos constantes mejores para `log₂ n`, condicionales a un lema que no pudimos probar. El camino
está congelado por una razón de fondo: el mayor homogéneo puede quedarse en `2·log₂ n`, así que no puede dar
`F(n)/log n → ∞`. Notas del manuscrito: [`paper/ram/`](paper/ram/).

**3. Ramsey como hipótesis.** Se puede suponer que todo homogéneo tiene tamaño a lo sumo `C log n`. Probamos lemas de
casi-gemelos y de vecindarios ricos en esos grafos, y frenamos en un teorema de límite local para un grafo *fijo*.
Índice: [`R1_INDICE`](documentos/R1_INDICE_2026-08-17.md).

**4. Reducciones deterministas.** Varios enunciados resultaron equivalentes al propio #82, como partir en mitades con
pareja fija ([noviembre](documentos/factory_2026-11-11/CIERRE.md)). Sobrevivieron algunos lemas cuantitativos
([diciembre](documentos/caminos_nuevos_2026-12-14.md)) y otros se refutaron. Se probaron diecisiete rutas hacia
`F(n) ≥ n^c`, dieciséis de ellas con un autor y un refutador. Ninguna avanzó: dos refutadas, tres cortadas por repetir
algo ya descartado y doce parciales ([informe 174](review/enjambre/174_cierre_lineas_3_y_4.md), resumen de un agente de
IA).

<img src="docs/img/rutas.svg" width="640" alt="Las 17 rutas probadas hacia F(n) ≥ n^c, agrupadas según cómo terminaron: 2 refutadas, 3 cortadas y 12 parciales, con el motivo y los informes de cada una. El mismo contenido está en la tabla del informe 174.">

**5. La prueba de Howe y otros.** La recompilamos, hicimos un mapa de sus 37 archivos y le buscamos una tasa.

## La prueba por dentro

<img src="docs/img/prueba_howe.svg" width="640" alt="La prueba en cuatro bloques: un teorema inverso, una rama directa, la construcción principal y el teorema final, con lo hecho acá al lado de cada bloque.">

La prueba construye por rondas un subgrafo inducido regular de orden cercano a `A·log n`, con una reserva de vértices y
una corrección exacta de los grados. Cuando la suma de muchas filas se concentra, un teorema inverso (la conjetura de
Marton, PFR) devuelve estructura de subgrupo.

El teorema es cualitativo: dice que hay un umbral, no dónde está. Leímos dos veces los 249 filtros «para todo `n`
grande», con modelos distintos. Tal como está la prueba, el mayor umbral que leímos tiene siete exponenciales iteradas.
Con dos de nuestros recortes (02 y 03) ningún lector encontró uno por encima de cuatro. Eso sugiere la tasa candidata

> `F(n) ≥ c · log n · (log₄ n)^{1/5} / (log₅ n)^{6/5}`, con `log_k` el logaritmo iterado `k` veces.

**Es una lectura, no un teorema.** Para que lo sea falta probar un umbral explícito `N(A)`, desde el cual
`F(n) ≥ A·log n`, con su dependencia en `A`: testigos explícitos donde el Lean sólo dice que existen, todos los umbrales
compuestos, y las constantes ocultas calculadas (de ellas sale `c`). El paso de ese umbral a la tasa ya está hecho en
papel, no en Lean ([68](review/enjambre/68_inversion_en_papel.md), revisado por un agente en
[172](review/enjambre/172_gate_65_68_69.md)).

### Los cuatro recortes

| Recorte | Qué cambia | Hasta dónde compila | Lo revisó (un agente cada vez) | Umbral (**lectura**) |
|---|---|---|---|---|
| [01](review/enjambre/01_tasa_tilt_window.md) | el exponente 80 de la tolerancia depende de `C` | solo, un lema local; teorema final con 02 y 03 | [19](review/enjambre/19_gate_tilt_window.md) (Opus 5.6), [167](review/enjambre/167_gate_de_38.md) (Fable 5.2) | sumado a 02 y 03 no baja nada |
| [02](review/enjambre/02_tasa_choose_width.md) | otro testigo en `choose_sparse`: un peso pasa de exponencial a polinomial | teorema final | [15](review/enjambre/15_gate_lean_choose_sparse.md) (Opus 5.6) | con 03, de siete a cuatro exponenciales |
| [03](review/enjambre/03_tasa_get_smalls.md) | los cuatro bloques se extraen a la vez | teorema final | [14](review/enjambre/14_gate_lean_extraccion_simultanea.md) (Fable 5.2) | solo, de siete a cinco |
| [40](review/enjambre/40_recorte_prior_density.md) | un orden de momento más corto en `prior_density` | teorema final | [169](review/enjambre/169_gate_de_40.md) (Fable 5.2) | con 02 y 03, de cuatro a tres |

Se compilaron juntos: 01 + 02 + 03 en [`Tres.lean`](review/enjambre/_gate38/Tres.lean), y 02 + 03 + 40 en
[`Todo40.lean`](review/enjambre/_gate40/Todo40.lean). No consta ningún archivo que compile 01 y 40 juntos. La última
columna sale de los informes [16](review/enjambre/16_umbral_con_los_dos_recortes.md), 03, 40 y
[170](review/enjambre/170_gate_veredicto_linea_1.md); las revisiones del Lean no la cubren.

Cuatro de los ingredientes habían aparecido acá por separado: la hipótesis de Ramsey, los vecindarios ricos, las filas
como vectores sobre `F₂` y los grados módulo `q`. No teníamos el teorema inverso, y contábamos conjuntos regulares donde
ellos construyen uno.

## Lo que se cayó

Esta lista le puede ahorrar meses a otro. Los certificados hasta octubre están en el
[archivo de entierros](historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md); los de diciembre, en
[`APLICADO.md`](review/enjambre/APLICADO.md).

- Toda ruta que use sólo conjuntos homogéneos: pueden quedarse en `2·log₂ n`.
- Reformular el problema con grados iguales módulo `q`.
- Controlar la densidad de aristas de los grafos con `F ≤ K log n` para todo `K`: equivale a #82.
- Cubrir con bisecciones iguales, y decidir el paso de mitades con un conteo aditivo global.
- La dicotomía exacta para bloques de suma cero, ya en `s = 2`.
- La reducción en dos fases por dispersión de grados: su paso uniforme no existe.
- Tres primeros lemas de diciembre (A₀, B₀, C₀).
- Una barrera `O(log² n)` para el método de Howe y otros: vale sólo para una pieza.

## Cómo leer las etiquetas

Las notas etiquetan cada afirmación: *Probado*, *Reducción*, *Condicional*, *Medido*, *Parcial*, *Refutado*, *Abierto*.

- **Gate de un agente**: otra sesión de IA, casi siempre de otro modelo, rehízo el argumento o recompiló el código. Es lo
  máximo que tiene casi todo lo de acá.
- **Lectura**: alguien leyó el código o el texto y sacó una conclusión. Ninguna máquina la verificó.

## Dónde está cada cosa

| Carpeta | Contenido |
|---|---|
| [`paper/`](paper/README.md) | papers y borradores, con el estado de cada uno |
| [`review/`](review/README.md) | informes y revisiones con fecha; diciembre de 2026 está acá |
| [`documentos/`](documentos/README.md) | notas técnicas, de agosto a diciembre |
| [`codigo/`](codigo/README.md) | solver exacto, experimentos, verificadores |
| [`divulgacion/`](divulgacion/) | explicaciones en prosa |
| [`historia/`](historia/) | versiones anteriores de los documentos principales |
| [`AGENTS.md`](AGENTS.md), [`MAPA.md`](MAPA.md) | contexto interno de trabajo y mapa de decisión |

Un [README anterior, más largo](historia/readme_archivo_2026-12-25b.md), tiene el detalle completo de cada etapa.

## Límites

- La prueba de #82 es de sus autores. Lo que recompilamos es un port público, y no lo pudimos comparar con el original.
- La revisión de un agente de IA no reemplaza a un especialista.
- Ninguna persona leyó a mano las pruebas nuevas del modelo aleatorio.
- No hicimos una búsqueda sistemática de antecedentes para los resultados chicos.

## Referencias

- **Howe, Huffman, Kohlmeyer, Kruer.** Prueba formal de `F(n)/log n → ∞`, 2026.
  [Port público usado acá](https://github.com/CGandGameEngineLearner/goldbach-proofs).
- **Dyson, McKay.** *Ramsey numbers for regular induced subgraphs.* [arXiv:2604.08215](https://arxiv.org/abs/2604.08215).
- **Levy.** *The lower-bound problem for regular induced subgraphs of type-based random graphs*, v2.
  [arXiv:2608.08169](https://arxiv.org/abs/2608.08169).
- **Charroin.** Borrador sobre las hipótesis 4.1 y 4.3, 2026.
  [Repositorio](https://github.com/FrancoisCharroin/levy-regular-induced-subgraphs).
- **Alon, Krivelevich, Sudakov.** *Large nearly regular induced subgraphs.* [arXiv:0710.2106](https://arxiv.org/abs/0710.2106).
- **Krivelevich, Sudakov, Wormald.** *Regular induced subgraphs of a random graph.* [arXiv:0808.2023](https://arxiv.org/abs/0808.2023).
- **McKay.** *Subgraphs of dense random graphs with specified degrees.* [arXiv:1002.3018](https://arxiv.org/abs/1002.3018).
- **Kwan, Sah, Sauermann, Sawhney.** *Anticoncentration in Ramsey graphs and a proof of the Erdős–McKay conjecture.* Forum Math. Pi 11 (2023).
- **Campos, Griffiths, Morris, Sahasrabudhe.** *An exponential improvement for diagonal Ramsey.*
- **Barvinok, Hartigan.** *The number of graphs and a random graph with a given degree sequence.* RSA 42 (2013).
- **Isaev, McKay.** *Complex martingales and asymptotic enumeration.* RSA 52 (2018).
- **McKay, Wormald.** *Asymptotic enumeration by degree sequence of graphs of high degree.* European J. Combin. 11 (1990).
- **Gowers, Green, Manners, Tao.** Conjetura de Marton (PFR), el teorema inverso que porta la prueba formal.
- Página del problema: <https://www.erdosproblems.com/82>

## Licencia

Textos, figuras y datos: CC BY 4.0. Código: MIT. Archivos Lean: Apache 2.0. Detalle y cómo citar:
[`LICENSES.md`](LICENSES.md).

Análisis, cómputo y redacción hechos con asistencia sustancial de IA (Claude, de Anthropic, y otros modelos), declarada en
cada informe.
