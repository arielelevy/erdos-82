# C · La demostración, primera mitad: muestreo, Fourier y momentos

23/12/2026. Autor: teorema-A (`claude-opus-5-6`). **Estado: PARCIAL.** Explica la arquitectura leída en el Lean. La
validez la da el kernel (informe B); esta lectura no la reemplaza y no cubre cada lema.

Notación: `n` es el tamaño del conjunto de trabajo y `L = log n`. Entre paréntesis va el lugar en el Lean.

## 1. Por el absurdo, a un reservorio rico
Se fija `C` y se supone que hay grafos arbitrariamente grandes sin inducidos regulares de `C log n` vértices (`Bad`).
De ahí sale un conjunto `R`, con `|R| ≥ √N`, que es **rico** (`Rich.reservoir`, Part001):
- para todo `S ⊆ R` con `|S| ≥ |R|^{1−σ}`,
- salvo a lo sumo `|R|^{1/8}` vértices, cada `x ∈ R` tiene en `S` al menos `ρ|S|` vecinos y al menos `ρ|S|` no vecinos.

Si la riqueza fallara siempre, se bajaría a subconjuntos cada vez más sesgados. Un Ramsey con pesos daría entonces un
homogéneo demasiado grande. En `R`, todo inducido regular tiene a lo sumo `2C log|R|` vértices.

## 2. Partir: o hay regular, o el grafo se parece a una matriz de rango bajo
`SplitLemma` (Part017) dice que en un conjunto rico pasa una de dos cosas:
- hay un inducido regular de `⌈A log n⌉` vértices;
- hay `S` y `T` enormes (`n^{1−τ/64}` y `n^{1−τ/16}`) donde la adyacencia coincide con una matriz sobre `F₂` de rango
  `≤ K(1+log(1/τ))·log n`, salvo una fracción media `exp(−(log log n)^M)`.

Con `A = 4(C+1)` la primera salida contradice la hipótesis. Queda la segunda. Cómo se prueba está en el informe D.

## 3. De rango bajo a bloques casi sin correlación
`PoolLemma` (Part015) usa la segunda salida muchas veces:
- cuatro bloques grandes con estructura de rango `≤ D log n` y norma `≤ n^{−ξ}`;
- dentro de todo subconjunto grande, unos `(log log n)^B` bloques disjuntos «ordinarios», con densidad
  `exp(−log n/log log n)`. Entre bloques distintos la matriz de signos tiene norma normalizada
  `≤ exp(−(log log n)^M)`.

Es el sustituto del azar: el grafo es arbitrario, pero entre bloques se comporta como uno cuasialeatorio.

## 4. Muestrear y mirar los grados con Fourier
`SampleConstruction` (Part017) elige al azar unos `A log n` vértices repartidos en los bloques ordinarios. Quiere que
todos tengan **el mismo grado** en la muestra.
1. La probabilidad de un vector de grados exacto se escribe como integral de Fourier.
2. El arco principal da la masa gaussiana esperada. Las normas chicas del paso 3 acotan el resto.
3. Una inclinación exponencial (`Tilt`) centra los grados en la mitad del tamaño.
4. `SourceMomentFinish.finish` (Part001) condiciona al evento «grados exactos». Existe una ley `ν` soportada en ese
   evento cuyos momentos difieren de los originales en a lo sumo `η + ε + 3σ`.

## 5. Para qué sirven los momentos
La muestra sola no cierra: quedan vértices correctores cuyos grados hay que arreglar. Los momentos controlan bits,
pares, adyacencias y cuñas (`Comparison`, Part000). La suma de costos es menor que 1, y eso deja al menos una muestra
buena para todos los controles a la vez (`to_ready`, Part001). Con ella empieza la corrección del informe D.

## Qué es nuevo respecto de lo que probó este repo
- No se elige un subconjunto uniforme en un grafo arbitrario: primero se fabrica una zona con normas espectrales chicas.
- El caso estructurado no se descarta: el rango bajo es lo que alimenta la construcción.
