# La lógica de (RAM), en prosa

> **Texto anterior a diciembre de 2026.** Donde dice o supone que la conjetura sigue abierta, ya no rige: Howe, Huffman, Kohlmeyer y
> Kruer dieron una prueba formal. El estado actual está en el [README](../README.es.md).

*Esta página explica **cómo funciona** la técnica, sin fórmulas más allá de lo
indispensable. Para el estado formal y las dependencias: [`README.md`](../README.md) y
[`documentos/estado_2026-08-09.md`](../documentos/estado_2026-08-09.md).*

---

## 1. El problema, y por qué es difícil de una manera particular

Un grafo es **regular** si todos sus vértices tienen el mismo grado. Dado un grafo `G`,
`F(G)` es el tamaño del mayor subconjunto de vértices que induce un subgrafo regular, y
`f(n)` es el mínimo de `F(G)` sobre todos los grafos de `n` vértices. Erdős, Fajtlowicz y
Staton conjeturaron alrededor de 1980 que `f(n)/log n → ∞`: que **todo** grafo grande
contiene un subgrafo inducido regular considerablemente más grande que `log n`.

La dificultad tiene una forma reconocible. Los cliques y los conjuntos independientes son
regulares, así que Ramsey regala una cota gratis: todo grafo de `n` vértices tiene un
clique o un independiente de tamaño `≈ ½·log₂n`, y por lo tanto `f(n) ≥ ½·log₂n`. Ésa fue,
durante 46 años, **la única cota conocida**, y sólo mejoró cuando mejoró Ramsey — hoy está
en `0.5192·log₂n`.

Y acá está el punto que ordena todo el proyecto: **esa ruta tiene un techo**. Los grafos
aleatorios tienen cliques e independientes de tamaño a lo sumo `2·log₂n`. Así que ningún
argumento que pase por "buscá un clique o un independiente" puede superar `2·log₂n`, ni
siquiera con una teoría de Ramsey perfecta. Como #82 pide `ω(log n)`, **el problema exige
un mecanismo que no sea Ramsey**. Nadie había exhibido uno.

(RAM) es el intento de exhibirlo, aunque sea por poco: probar `f(n) ≥ (½+δ)·log₂n` con un
`δ` que supere lo que Ramsey puede dar. No resuelve #82 — no se le acerca, en realidad —
pero sería la primera evidencia de que existe otro camino.

## 2. El obstáculo real: hay que probar que algo raro ocurre

Contar conjuntos regulares es contar **coincidencias exactas**: que los `y` vértices
elegidos tengan todos exactamente el mismo grado dentro del conjunto. Es un evento
puntual, de probabilidad minúscula.

Para eventos así, la matemática disponible va casi toda en la dirección equivocada. Los
teoremas clásicos —Littlewood–Offord, Halász, y sus descendientes modernos— acotan
`P(X = v)` **por arriba**: dicen que ninguna coincidencia es demasiado probable. Nosotros
necesitamos exactamente lo opuesto: una cota **por abajo**, garantizar que la coincidencia
ocurre alguna vez. La literatura de "pro-concentración vectorial" es, en la práctica,
inexistente.

El primer movimiento de (RAM) es esquivar ese muro en lugar de atravesarlo.

## 3. Primera idea: contar cocientes en vez de contar

En vez de estimar cuántos conjuntos regulares hay —una cantidad absoluta, que nadie sabe
acotar por abajo— se estima el **cociente** entre dos conteos emparentados: el mismo
conteo hecho sobre el grafo entero y sobre el grafo al que se le borró un puñado de
vértices. El cociente es mucho más manejable, porque la técnica de *switching* de McKay
(la herramienta canónica para contar grafos con grados prescriptos) controla precisamente
cómo cambia un conteo bajo una modificación local.

Y el cociente tiene una virtud que el conteo absoluto no tiene: numerador y denominador
comparten sus distorsiones. Si el grafo tiene alguna peculiaridad que infla los conteos,
la infla arriba y abajo, y se cancela. **El cociente es más robusto que cualquiera de los
dos conteos que lo componen.**

Con eso, el problema deja de pedir una cota inferior de una probabilidad puntual —para lo
que no hay herramientas— y pasa a pedir una cota superior de una desviación, para lo que
hay muchas.

## 4. Segunda idea: no probar la hipótesis, disolverla en una dicotomía

Todo el aparato de conteo funciona si el grafo es "suficientemente desordenado": si no
tiene familias grandes de vértices con vecindarios casi idénticos, ni bloques, ni
regularidades aritméticas escondidas. Esa condición es una hipótesis, y probarla en
general es tan difícil como el problema original.

La salida es no probarla. En vez de eso se demuestra que **si la hipótesis falla, el grafo
es estructurado, y un grafo estructurado tiene un clique o un independiente grande**. O
sea: se arma una dicotomía donde las dos ramas terminan bien. Si el grafo es desordenado,
gana el conteo; si es ordenado, gana Ramsey.

El detalle fino que hace que esto funcione es que la dicotomía se **gradúa por escalas**:
para cada nivel de "desorden" se calcula exactamente cuánta masa de excepciones tolera el
conteo, y se verifica que por encima de ese umbral el argumento estructural ya alcanza. No
hay hueco entre las dos ramas — y verificar que no lo hay es una optimización numérica
concreta, que da el valor de `δ`.

Vale la pena señalar por qué la rama estructural no arruina el argumento "no-Ramsey". No
usa el *teorema* de Ramsey, que vale para todo grafo y por eso paga una constante mala:
usa un **lema local** de la literatura de Ramsey, aplicado a una configuración cuya
densidad nosotros certificamos. Es usar su caja de herramientas donde nuestra dicotomía la
habilita. Y los grafos genuinamente difíciles —los minimizadores que el proyecto midió—
caen del lado del conteo, donde Ramsey no aporta nada.

## 5. Tercera idea: apuntar a "casi regular" en vez de a "regular"

Pedir regularidad exacta choca con una degeneración: la suma de los grados de un grafo es
par, así que el vector de grados vive en un subretículo y no puede tomar cualquier valor.
Esa restricción de paridad es la única degeneración que aparece en todo el problema —el
proyecto lo probó, con álgebra lineal sobre `F₂`: el núcleo del objeto relevante es
exactamente la paridad y nada más.

La maniobra es trabajar con conjuntos de **ventana 1**: aquellos donde todos los grados
son iguales salvo uno, que difiere en una unidad. Esa familia mezcla las dos paridades, de
modo que la degeneración deja de morder, y está a un solo paso de la familia que
realmente interesa. Después se demuestra que desde la ventana 1 se puede bajar a la
regularidad exacta, contando cuántos movimientos de un paso hay disponibles.

## 6. Cómo encajan las piezas

Puesto todo junto, el argumento es una cadena:

1. **Normalizar.** Un teorema clásico permite suponer que el grafo es denso y casi
   regular; y como `F` no cambia al pasar al complemento, se puede suponer además que la
   densidad es al menos ½. Eso último tiene una consecuencia agradable: todos los casos
   ralos desaparecen de golpe, y sólo hay que trabajar en una banda de densidad del 4 %.
2. **Dicotomía.** O el grafo es desordenado a todas las escalas, o tiene estructura. En el
   segundo caso, terminado por la vía de Ramsey local.
3. **Contar movimientos.** En el caso desordenado se cuenta cuántos "intercambios de un
   vértice" hay disponibles, y se demuestra que son muchos. Esto reemplaza al segundo
   momento —que no está disponible— por un argumento de flujo: hay tantos movimientos que
   la familia de conjuntos casi regulares no puede estar aislada.
4. **Bajar de nivel.** Un telescopio: si en cada nivel del potencial hay más bajadas que
   subidas, la familia del nivel cero (los regulares) no puede estar vacía.
5. **El último escalón.** Bajar del último nivel a cero es donde se concentra toda la
   dificultad técnica, y es donde vive el cociente de la idea 3.

Los cinco pasos están probados salvo dos enunciados del quinto, que es donde el proyecto
está trabajando hoy.

## 7. Qué se aprendió, más allá del resultado

Dos cosas que sobreviven aunque (RAM) no cierre.

**La primera es un inventario de técnicas** con vida propia: el análisis de Fourier sobre
subconjuntos de tamaño fijo con constantes explícitas (el toolkit estándar supone
coordenadas independientes, que acá no lo son); la resolución algebraica de la
degeneración de retículo; el patrón de eliminar hipótesis por dicotomía graduada; y sobre
todo la maniobra del cociente, que es una forma de obtener pro-concentración a partir de
herramientas que sólo saben dar anti-concentración.

**La segunda es un descubrimiento sobre el problema en sí.** El proyecto había acumulado
cuatro resultados negativos separados, todos de la forma "acá los argumentos constructivos
no funcionan". Resultó que los cuatro son la misma cuenta: los movimientos locales que
cambian un vértice **existen** por debajo de la escala `log₂n` y **desaparecen** por
encima. Eso parecía una barrera del problema. No lo es: es una barrera del *movimiento*.
Si en vez de cambiar un vértice se cambian `k`, el umbral se corre, y se corre sin
límite. Un `k` que crezca arbitrariamente lento con `n` empuja el umbral hasta `ω(log n)`,
que es exactamente lo que #82 pide.

Eso no prueba #82, ni mucho menos. Pero convierte una pared en un parámetro, y ésa es la
clase de cambio que suele preceder al progreso.

---

*Estado formal, dependencias y lo que falta:
[`documentos/estado_2026-08-09.md`](../documentos/estado_2026-08-09.md). Todas las
afirmaciones del proyecto están etiquetadas Probado / Reducción / Medido / Abierto, y las
mediciones se hacen con el criterio de corte fijado antes de mirar los datos.*
