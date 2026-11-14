# C — criterio fijado antes de ejecutar

2026-11-13, Codex, sesión 01a1d71b-b05c-7390-bcaa-5c0a082e9290. Una sesión, cinco roles secuenciales. Cómputo y pruebas sólo en erdos3. Etiqueta matemática: candidatos del autor sin gate.

## Enunciado sometido a refutación

La lectura literal de OBJETIVO §3.3.2 afirma: para toda familia finita W⊆{0,1}^D con cada coordenada igual a 1 en |W|/2 elementos, y s par, si no existen s elementos distintos cuya suma entera sea (s/2)1, entonces existe Q≠∅ y b∈F₂ con Σ_{i∈Q}w_i=b para todo w∈W. Una versión útil exige además incompatibilidad s b ≠ (s/2)|Q| (mod 2). El caso s=2 basta para refutar cualquiera de esas afirmaciones universales.

No se presupone F chico ni pertenencia a la clase RAM: no figuran entre las hipótesis de ese ZS. Un contraejemplo no refuta una versión con hipótesis adicionales que todavía no se enunciaron. Tampoco basta llamar «paridad» a cualquier ausencia de una solución entera.

## Candidato fijado, antes de mirar el instrumento

E = {x∈{0,1}^5 : peso(x) par}; A={00000,00011,11101,11110};
W=(E\A) ∪ {1−a : a∈A}.

Predicciones de papel: 16 vectores distintos, cada coordenada con ocho unos, ninguna pareja complementaria y envolvente afín F₂ completa. Como A tiene cuatro filas y dos unos por columna, el cambio preserva balance. Se cambia una elección en cuatro parejas antipodales de E (en dimensión impar E ya elige exactamente una por pareja). Quedan doce puntos de E: otro hiperplano afín de dimensión cuatro sólo podría contener ocho de E. Los cuatro puntos nuevos impiden que W=E. Por ello ningún carácter no trivial es constante.

También W×{0,1} tiene D=6, 32 elementos, coordenadas balanceadas y envolvente afín completa, sin antípodas: el D par permite un reservorio con seis coordenadas para tres bloques de tamaño dos. No se afirma que baste para la elegibilidad por bloque.

## Versión elegible por bloque, y grafo reproducible

Codificar x∈W por z(x)=(x₁,1−x₁,…,x₅,1−x₅). Cada traza tiene exactamente un vecino en cada pareja. Tomar P de diez vértices, parejas S_i={(i,0),(i,1)}, y aristas (i,a)(j,a) para i≠j. P=2K₅ es 4-regular y es un 2-lift de K₅.

Fuera de P tomar U con los 16 elementos de W en orden numérico. Dentro de U usar el circulante de Z/16Z con conexiones ±1,±2,±3,8 (grado siete). Conectar el vértice x a (i,0) si x_i=1 y a (i,1) si x_i=0. Predicción: el host tiene 26 vértices, es 12-regular, P induce el bloque anterior, cada traza es elegible y cada coordenada externa tiene ocho unos. No hay dos vértices de U que extiendan P mediante un bloque de cruce c=1.

Los caracteres constantes de z(W) son exactamente los que eligen parejas enteras: si los coeficientes de una pareja son a_i,b_i, la dependencia reducida tiene coeficientes a_i+b_i; la envolvente afín completa de W los obliga a cero. Todos esos Q tienen tamaño par. Para s=2 la condición de incompatibilidad es imposible: s b=0 y (s/2)|Q|=0 módulo dos. Las dependencias forzadas de la codificación no son obstrucciones útiles ni un bloque nuevo.

## Segundo cálculo y límites

Un programa construye los conjuntos, calcula rango afín y comprueba antípodas mediante XOR. Un segundo programa no importa al constructor: lee sólo JSON de vectores y aristas; enumera todas las parejas sumando coordenadas enteras, todos los caracteres y todos los grados desde la lista de aristas. Ambos deben coincidir. El grafo y los conjuntos se conservan en JSON, con hashes de fuentes normalizadas LF y salida íntegra.

No se ejecutará F ni h₁. Tampoco habrá un censo del problema ampliado c∈{0,1,2}: la coordinadora lo excluyó a las 21:46. El número literal para c=1 es 2 si t=1 e infinito si t≥2, por los grafos vacíos; no se sustituye por otro problema. Se probará en papel que la familia completa de seis vértices coincide con todos los regulares de orden seis.

## Corte y aceptación de evidencia

Si el certificado sobrevive a ambas verificaciones, la dicotomía exacta de paridad queda refutada bajo sus hipótesis literales; no se declarará que equivale literalmente a TD-cierre §4. Se compararán las hipótesis y se nombrará el puente que falta para una versión cuantitativa. La bibliografía debe distinguir grado de regularidad, número de hiperaristas y tamaño s prescrito. Sin cota subexponencial pertinente ni una dicotomía verdadera que produzca regulares, el veredicto será entierro con certificado de la formulación propuesta, sin prohibir versiones nuevas con hipótesis diferentes.

Las verificaciones del autor no son un gate independiente. Se conserva el veredicto real del runner y cualquier limitación de aceptación; ningún resultado cambia de etiqueta.
