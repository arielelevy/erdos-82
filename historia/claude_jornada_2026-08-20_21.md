# Jornada 2026-08-20 / 21 — de dos papers a uno, tres gates, y un bug que mejoró el estado

> Registro narrativo. El estado vigente está en `CLAUDE.md`, `MAPA.md` y
> `paper/PLAN_unificado_2026-08-21.md`.

## Lo que pasó, en orden

**1. Se restauró una ruta que estaba viva y fuera del mapa.** Al revisar las rutas R2–R6 del
brainstorm apareció la **reducción por retención** (07/08), que (RAM) había desplazado sin
entierro y que no figuraba ni en el MAPA ni en `PARA_EL_QUE_SIGA`. Es la que terminó siendo
el paper A.

**2. Su experimento decisivo se corrió y sobrevivió.** Retención adversarial de un halving:
`0,700 / 0,708 / 0,714 / 0,750 / 0,750` a `m = 20..36`, con `hom`/spread certificados por
CP-SAT y criterios prefijados. Y las rutas lineales para *probar* el paso quedaron
enterradas con medición (el azar da pendiente 1; el tilt afín en el grado se cancela:
assortatividad `≈ 0` medida en `gnp` y `aks`) ⟹ **el contenido del paso es cuadrático**.

**3. Los dos mecanismos de segundo orden, medidos, y sus constantes derivadas.** Banda por
tipo: `θ ≈ β²` (pendiente 2) en `aks` y en la escalera de 12 tipos. Borrado dirigido: en el
host de dos átomos halvea el gap de medias exacto con retención `¾` — o sea que **el `0,75`
del recocido era la aritmética de un mecanismo**, no un número misterioso.

**4. La ventana de densidad y el K(q)-al-revés.** El adversario de `min-hom` a densidad fija
afeita ~2 puntos aditivos y **no aplana** la curva. Y al escribir el lema-ventana se vio que
la curva `K` probada del repo topa en `0,75` ⟹ **vacía para `C = 2,5`**; lo que sí quedó
probado es la ventana débil con constantes vía Erdős–Szemerédi explícito (Liu 2026):
`q̄₀ ≈ 3,5·10⁻⁴`. La ventana fuerte es equivalente-en-dificultad a mejorar tasas
biased-Ramsey (la barrera ½-vs-2, abierta desde 1947).

**5. KSSS transporta — y corrige el alcance de una nota nuestra.** El paper de la prueba de
Erdős–McKay no estaba en el chequeo de transporte del 17/08, y es el único que trabaja en el
espacio de R1 (grafo fijo, subconjunto aleatorio), con **cota inferior puntual**. Seis
correspondencias estructurales con lo que R1 había construido independiente — dos de las
cuales el gate B después mostró falsas.

**6. Paper A: dos gates, 29 hallazgos graves, todos dispuestos.** El primero (21 agentes)
sobre los enunciados fuente encontró que la hipótesis de la reducción era **vacua** sin
cuantificación uniforme, y que el techo era **condicional** al exponente del endgame. El
segundo (24 agentes, 6 lentes) sobre el LaTeX encontró un teorema **falso** sin la hipótesis
de heterogeneidad, el lema-ventana **roto por paridad**, la cota de AKS mal citada dos
veces, y las iniciales de Dyson y McKay mal escritas. Todo corregido; el paper quedó en 11
páginas con dos figuras, dos tablas y una sección de Discussion.

**7. Paper B: el gate lo paró.** 17 bloqueantes, 43 graves, 14/14 verificaciones
confirmadas. Falla el marco: el Lema 2 está dominado por richness de KSSS, el Lema 3 es
falso como identificación (el arreglo es el preorden vicinal, clásico), la degeneración sólo
es equivalencia a `y=3`, y dos de las seis correspondencias con KSSS son falsas.

**8. Y el bug que mejoró el estado.** El gate encontró que el contraejemplo `2com` —el que
sostenía «`B_spec` global es falsa en clase»— estaba **mal construido en el código** (era un
`G(m,0.75)` homogéneo) y que, bien construido, **está fuera de clase con certificado**
(clique 26 contra el cap 25). ⟹ la refutación quedó retirada y la cadena de casi-gemelos
volvió a colgar de **una** hipótesis en vez de tres. **Una corrección que deja el proyecto
mejor de lo que estaba.**

**9. Richness: un abierto menos.** Leída KSSS §4.1 completa: `(ND-w)` en su forma de
*tamaño* sale por iteración del Lema 4.4, y el Lema 2 queda dominado en los dos parámetros.
Pero el frente real nunca fue el tamaño de las clases — es el **balance** — y ahí richness
no llega (la restricción `ρ^{w−2} ≥ m/n` compra `w` contra tamaño de clase).

**10. La serie de retención cambió de lectura dos veces en un día.** Al extender a `m=40,44`
apareció que el presupuesto por arista caía `20×` y correlacionaba con la «serie creciente»
⟹ artefacto. Y al normalizar el presupuesto, la serie resultó **plana en `¾`**, con los
valores más bajos (`0,700`) en los tamaños que habían recibido más presupuesto. Conclusión:
la evidencia **no separa** `¾` de `2^{−1/2}`.

**11. Y el frente nuevo: el paso 1 del lema ventana, probado.** El cambio de medida
ventana→homogéneo cuesta `e^{O(L²)}` —una **constante**, no un factor exponencial en `k`—
porque en un kernel aditivo el único término no aditivo de `(f_u+f_v)²` es `2f_u f_v`, y su
suma sobre cualquier grafo está acotada por `k²w²/8 = L²/8`. Verificado exhaustivo.

## Las lecciones de método que se pagaron

- **«Es escritura» / «es elemental» / «ya está en la literatura» son afirmaciones**, y se
  testean escribiendo o leyendo el enunciado exacto. Falló tres veces en tres días: el
  ingrediente (A), el K(q)-al-revés, y el «(ND-w) es nuestro frente».
- **Comparar valores de un optimizador entre tamaños exige normalizar el presupuesto** por
  el tamaño del espacio de búsqueda. Sexta vez que el instrumento explica la forma de una
  curva en este repo.
- **Un bug de construcción de host puede sostener una refutación entera.** El `2com` pasó
  dos días siendo citado en `CLAUDE.md` como contraejemplo mientras era un `G(m,p)`
  homogéneo. Lo cazó un referee adversarial leyendo el código, no la matemática.
- **Los gates multi-agente encuentran lo que tres lecturas a mano no ven** — 13, 16 y 17
  bloqueantes en tres gates, con verificadores escépticos confirmando cada uno.

## Estado al cierre

Paper A listo y esperando decisión de envío. Paper B suspendido. Plan unificado escrito, con
el paso 2 del lema ventana como el trabajo que decide de qué categoría es el paper. La VM
vuelve el 22/08 con cuatro cosas en cola.
