# Review C1 — fibras pesadas

2026-10-07, Codex C1; revisión local sin gate independiente.

Alcance nuevo: `C1_fibras_grados.py` y las afirmaciones de `C1_fibras_pesadas_grados.md`.

- Entrada: grafos simples reconstruidos de códigos de aristas y dos vectores explícitos. No importa código ni resultados de C3.
- Exactitud: Fraction para grados centrados, productos, covarianza e injerto; ninguna comparación flotante.
- Cobertura: todos los grafos etiquetados n≤6; host regular, vacío y completo incluidos. No implica disponibilidad asintótica.
- Hallazgo corregido en el enunciado: centrar por la media global no es estable por injerto. Se escribe la corrección exacta y no se declara pérdida relativa pequeña.
- Límite del certificado: suma pesada determina covarianza, no el vector q; la nota mantiene ambos objetos separados.
- Ejecución directa: salida 0, 33.867 grafos, cero discrepancias. Sin baseline aprobada, sin PASS de compuerta.

No hay hallazgos pendientes de implementación dentro de este instrumento. Quedan los abiertos matemáticos de signo, localización y transporte bajo injerto; no se presentan como problemas resueltos.

## Extremos ventana, respuesta 21:45

Review local de `C1_ventana_extremos.py`: enumera todos los grafos por Gray code, conserva secuencias etiquetadas y recalcula directamente RN de los dos extremos. Certifica F por todos los subconjuntos, con testigo explícito; controles independientes F=4 en los dos hosts C3. Fracciones exactas para ambos perfiles cuadráticos. Salida 0; nueve amplitudes reproducidas, 18 extremos. Se documentan empates numéricos y ausencia de minimización de F sobre todos los maximizadores. No hay inferencia asintótica ni prueba de (★).

Hallazgos de enunciado comunicados: f externo del kernel no coincide necesariamente con f de grados; el término cuadrático completo se cancela a q=1/2. No se modifica la nota histórica ni el manuscrito; se pide a C3 el contraste de cuantificadores. Sin gate independiente ni PASS de compuerta.

## Asortatividad: filtro de tres copias y complemento

Alcance: `C1_asortatividad_dilucion.py`. Revisión de composición de perfiles: permite bloques vacíos y exige mismo grado en los bloques seleccionados; el complemento transporta cada tamaño alcanzable, no sólo el máximo. F(X) se calcula combinando máximos de los dos perfiles por grado. Controles literales sobre X y complemento de bases n≤2. Fraction para W, norma y todas las desigualdades; sin RNG en controles exhaustivos, seed fija en muestras adicionales. La demostración no usa los números finitos para inferir F chico asintótico. Sin errores de implementación identificados; el gate independiente matemático sigue pendiente.

Verificación terminada de dilución: 33.867 bases exhaustivas n≤6 y 16 bases aleatorias n=8,12; salida 0, criterios fijados satisfechos. Se certifica F por composición exacta, con contraste literal de X para n_base≤2.

## DESVÍO aditivo

Alcance: C1_desvio_aditivo.py. Probabilidades exactas por comparación de enteros; seed fija, Fraction en observables y controles de masa/momentos. Norma nula tratada explícitamente, sin dividir por cero. Revisión de complemento/reversión y cambio de signos; la varianza externa no se presenta como varianza probada para grados realizados. Los 512 grafos no reciben ninguna etiqueta de F. Salida0 y controles exactos n4, 64 realizaciones. Hallazgo corregido: kernel literal del tablero podía exceder1; se identifica por separado el kernel válido usado. Sin hallazgos pendientes de implementación; relación con F y gate independiente pendientes.

## Filtro modular de DESVÍO

Alcance: C1_filtro_modular.py. Módulos según predicado literal, overlap simétrico y maximales fuertes; partición de hijos comprobada. Componentes y cocomponentes retiran capas series/parallel. Representantes de cada hijo construyen el quotient inducido. Complemento borra diagonal correctamente. Los cuatro transportes se comparan con Fraction; norma cero explícita. Caso negativo de centrado por componente y ejemplos de Φ positivo incluidos. Revisión de F literal en quotients y host. Salida0, 33.867 grafos, 135.468 transformaciones, 27.828 controles F. Algoritmo de módulos exponencial limitado a n≤6; no se propone para la corrida n≥48 de O2. Sin pendientes de implementación detectados; suficiencia, tamaño del core y gate independiente pendientes.

Extensión acotada C1_modular_aditivo.py: reutiliza instrumento C1, no instrumentos C3/O2. Umbrales enteros del kernel válido, controles GNP apareados por draws y seed. 192 grafos n8/10/12 con F literal; salida0. Agrupación por Φ no se presenta como inferencia causal ni evidencia asintótica. La declaración anterior de límite n≤6 corresponde al barrido exhaustivo; esta extensión usa enumeración de módulos hasta n12 en sólo 192 muestras. No hay módulo eficiente para n48.

## PRIMO-RED: enunciado y test

Revisión C1_PRIMO_RED.py: F/alpha/omega literales, extractor C1 ya contrastado; ancho mínimo2, casos sin primos explícitos. Cota real contrastada logarítmicamente con tolerancia, segunda cota con exponente entero sin float. Mínimos F/FQ no se confunden con garantía multiplicativa; cociente1 aparece también en quotient propio. 36.939 grafos y 5.418 perfiles auxiliares, salida0. Perfil de sustitución no es gate de SUST C2. Contraejemplo del producto F(Q)*minF_i registrado con filas. Revisión de prueba: pairwise x_i+x_j<=1 en ambos tipos de adjacency, convexidad y endpoints correctos, series/parallel por suma de potencias; extracción pierde loglog y se declara. Sin errores detectados de implementación. Antecedentes, gate independiente y reducción completa pendientes.
