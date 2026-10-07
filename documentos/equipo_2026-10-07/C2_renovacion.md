# C2 — Renovación bajo F chico, 2026-10-07

Autor: Codex, rama C2. Continúa C2_renovacion.py; incorpora certificados escritos por C1 durante la reasignación errónea. **Sin gate adversarial**. No cambia etiquetas de documentos primarios ni del paper.

## Resultado y criterio

El mejor candidato es **la mitad clique de LOW-W a nivel 3**, mediante ensamblaje XOR. Segundo candidato: la mitad independiente del mismo núcleo, que exige otro argumento. La coloración simpléctica renueva el diagnóstico de rango pero es publicada y no necesita F chico. R3 cuadrático recibe un contraejemplo matemático, no sólo un fallo de instrumento.

Criterio previo: sólo se renueva un paso si se escribe una consecuencia de F chico ausente bajo hom chico y se identifica el cuantificador. Excluir un host finito con un testigo F grande no prueba exclusión asintótica. Una cota sobre T1 no es una cota sobre T0+T1. Los tests contrastan aristas/grados exactos, no optimizadores aproximados.

## Filtros que no se deben saltar

F(G)<=K log n implica hom(G)<=K log n, **no autoriza afirmar casi-aleatoriedad espectral, densidad 1/2 ni small bias de orden alto**. Para H=G disjoint_union complement(G), F(H)<=2F(G), |H|=2n y q(H)->1/4. En el vector balanceado entre bloques, el cociente de Rayleigh de PAP tiene módulo (n-1)/2: cada bloque aporta sus aristas y el total es n(n-1)/2. Por tanto la dilución también impide deducir B_spec global de F chico para todo K sin resolver primero #82. Complementar preserva F y lleva esta obstrucción a un host conexo.

Un gadget B de b vértices satisface F(G disjoint_union B)<=F(G)+b. Si b=O(log n), cualquier hipotética familia con F chico admite el gadget con otra constante K. Esto impide excluir contraejemplos locales por la sola hipótesis universal en K; no demuestra que los contraejemplos locales dominen una media pesada.

## Tabla de herramientas

La nota structural_intractability se llama a sí misma catálogo de trece técnicas; PARA_EL_QUE_SIGA dice dieciséis. No invento tres nombres: abajo separo trece entradas del catálogo y tres mecanismos adicionales explícitos del mapa. Las razones generales del draft, incluida su afirmación de que AKS tiene densidad insuficiente para DRC, **no son certificados universales de imposibilidad**.

| Paso / entierro | Por qué murió en el corpus | ¿Revive bajo F chico? / argumento | Costo de revivir | Test barato |
|---|---|---|---|---|
| 1 DRC | Common neighborhoods no dan igualdad interna exacta; explicación de densidad del draft retirada | Condicional: F chico puede restringir los common neighborhoods, no prueba regularidad | Escribir puente de grados | Verificar regularidad tras selección, no sólo tamaño |
| 2 Containers asimétricos | Restricciones exactas de regularidad globales | Condicional: ausencia de regulares sí puede forzar estructura; no tiene certificado general de entierro | Hipergrafo de obstrucciones y codegrees | Núcleo XOR T1, ejecutado |
| 3 Pseudoaleatoriedad rala | Jumbledness no disponible | No por deducción automática: dilución rompe mezcla global | Localizar bloques y controlar pérdidas | Cociente Rayleigh anterior |
| 4 Erdős–Sauer / Janzer–Sudakov | Borra aristas; salida no inducida | No para la transferencia actual: F chico no permite borrar aristas | Nuevo puente inducido | Grados sobre filas originales |
| 5 Combinatoria aditiva | Estructura algebraica sin puente a grados enteros | Sí parcialmente: relaciones XOR clique ensamblan regulares | Conteo T0 y relaciones de mayor peso | T1 exacto, ejecutado |
| 6 Espectral | B_spec no es consecuencia disponible del host | No globalmente: dilución; condicional tras deflación | Certificado de bloque y selección | Rayleigh exacto |
| 7 Malliaris–Shelah | Estabilidad no deducida; partición no regular inducido | Condicional, falta demostrar estabilidad o explotar inestabilidad | Nuevo lema | Medir half-graphs sólo con certificado |
| 8 Lorentzianos/matroides | Soporte regular no hereditario; huecos de coeficientes | No para R_G directo: C4 conserva hueco al injertarlo | Objeto polinomial distinto | C4=[1,4,6,0,1], ejecutado |
| 9 KSSS escalar | Anti-concentración de e(U) no existencia de diagonal del vector | Condicional: richness sobrevive; igualdad conjunta sigue abierta | Lema vectorial | No leer histograma escalar como regularidad |
| 10 AKS near-regular | Colapso cuantitativo al exigir spread<1 | Condicional: cambia régimen, no elimina brecha entera | Retención acumulada; rama C3 | Test adversarial spread1, corresponde C3/O2 |
| 11 Pro-concentración/reverse LO | Dimensión fija vs codimensión creciente | Condicional: F chico no reduce dimensión automáticamente | Concentración vectorial | P3 varianza normalizada 2/9, ejecutado |
| 12 Entropía | Acoplamiento entre restricciones; falta descomposición | Condicional: usar ausencia de regulares para estructura | Nueva medida y condicionamiento | Distinguir conteo absoluto/media |
| 13 TDA/graphons | Invariantes y límites aproximados no igualdad entera | No por transferencia actual; condicional con control microscópico | Nueva estabilidad cuantitativa | Perturbación de una arista |
| 14 AFK/Chevalley–Warning | Una variable por restricción en caso inducido | No: F chico no altera conteo de variables | Formulación algebraica distinta | q-modular no implica igualdad si q<=|U|-1 |
| 15 LLT host fijo | Azar de aristas confundido con muestreo de vértices | No automáticamente: F chico no crea independencia | LLT para dependencias del host | Control contra conjunto aleatorio, no G(n,p) |
| 16 Embedding secuencial/P–R/absorción | Último paso pincha; gadgets unitarios inexistentes | No unitario; condicional por bloques globales | Disponibilidad de bloques compatibles | Paso unitario: sólo homogéneos |

## Cuatro obstrucciones y retractaciones

| Paso / entierro | Certificado o fallo | ¿Revive? | Costo | Test |
|---|---|---|---|---|
| Incremento de densidad | Densidad no fuerza progreso exacto | No como argumento de densidad sola; dilución preserva F chico | Nueva coordenada | H=G union complement(G) |
| Cancelación de signos | Sólo niveles pares y condición t^ell>2ell²/(m-ell) | Condicional fuera del dominio; no se levanta por F chico | Suma firmada exacta | No usar valores absolutos |
| Pivotes+increment | Sigue heredando hom | No para ganancia superlogarítmica heredada de hom | Manufacturar grado medio | Separar F_d, d extremo/medio |
| Quitar H1 conservando delta | Se pierde el peaje | No para identidad antigua | Nuevo presupuesto | Contabilidad exacta de corte |
| Vara geométrica por vértice | Cola polinomial; tasa tiende a 1 | No para modelo/refutación puntual; condicional agregada | Masa pesada real | No extrapolar curva finita |
| L2.2 ventana paso 1 | k²w²=kL², no L² | No: es aritmética de ensemble | Usar centrado en fibra | Costo por vértice |
| J0 real forzado / supremum | Patrón único con X->1 | No uniforme por F chico: gadget logarítmico admisible; no refuta media | Telescopio absoluto/nu | Objeto condicionado correcto |
| Torre por segunda CS | Pérdida algebraica; raíces evitan torre | Renovada algebraicamente, no por F chico | Transporte a host sigue abierto | A-raíz ya gateada |
| COLA-e / HEAVY / H-infinito | Orden 2 no controla orden k | Condicional: F chico podría excluir algunos adversarios | Certificar F del adversario, luego lema agregado | Testigo XOR en j3 no certifica código-ventana |
| LOW-W desde rango | Rango no determina enumerador de pesos | Renovación parcial T1; T0 abierto | Cota signed/affine, no sólo rank | Dos grafos mismo rank, conteos distintos |

## R1 A–H, R2–R6 y cola VM

| Rama | Renovación bajo F chico | Acción / costo / test |
|---|---|---|
| A switchings | Condicional: ausencia de regulares puede forzar estructura; A y B siguen abiertos | Necesita cola conjunta y no sólo conteo; no duplicar C3 |
| B estabilidad/containers | Mejor candidato: T1 se controla por F, no hom | Ataque detallado abajo; T0 sigue abierto |
| C R3 | QP x^tAx-c||x||² no fuerza soporte regular | P3 exacto para todo c>0, abajo |
| D B_spec | Dilución mata consecuencia global universal | Deflación local, no revivir global |
| E densidad o(1) | F-DENS para todo K equivale a #82 | No tratarlo como escalón más fácil |
| F Frieze–Kannan | Condicional; cut norm no controla igualdad exacta | Derivar presupuesto de rounding microscópico |
| G y adaptativo | Sigue sin alinear todos los grados | Test conjunto, no aproximación diofántica de pocas clases |
| H más doblajes | Medición, no insumo nuevo | Certificar F y poder antes de CPU |
| R2 minimizadores | Circularidad escrita el 22/08 sigue vigente | No repetir test ya corrido ni ganancias no iterables |
| R3 regularización | Matemáticamente falla QP concreto; otros funcionales abiertos | Escribir nuevo funcional antes de optimizar |
| R4 k-swaps | C4 medido en banda; C3 falla con tau=O(1) | Condicional: F chico podría modificar disponibilidad; enumeración topa k=4. Falta puente, no repetir C3 como pendiente |
| R6 técnicas enterradas | No es una técnica adicional: remite al conjunto de certificados | Revisión por mecanismo en las dos tablas anteriores; no revivir por nombre |
| R5 h*(m) | Ya leído el 22/08; correlaciones finitas no hipótesis asintótica | m~100 certificado requiere más costo, no test olvidado |
| VM rank mínimo | Coloración publicada da rank>=2log2(n/alpha-1) | Retirar rank como único desconocido; pesos sí abiertos |
| VM gamma spread1 | Presupuesto y adversario no resueltos por typical | C3/O2; no relanzar curva vieja |
| VM hom / halving / pipeline | Requiere certificados y objeto correcto | Costos altos; sin corrida nueva C2 |
| VM DFT k32/48 | Ya hecha; evidencia no prueba puntual | RAM congelada; no relanzar |
| VM blanco B8 | Piso tapa señal finita | Nueva consecuencia de F antes de ampliar m |

## Ataque elegido: ensamblaje XOR clique

Sean r_v las filas de adyacencia completas. Una terna distinta con r_x+r_y+r_z=0 en F2 es necesariamente un triángulo o independiente: mirar las coordenadas x,y,z iguala las tres aristas. Denotamos sus conteos no ordenados T1 y T0.

Fijar x. Agrupar filas en clases C_a, multiplicidad m_a. Cada pareja no ordenada {a,a+r_x} dentro de N(x) contribuye m_a m_b ternas ancladas. Escoger h=min(m_a,m_b) vértices por lado en cada pareja. Para cualquier vértice seleccionado v, r_x(v)=1; la relación entre filas emparejadas implica que v es adyacente exactamente a una clase de cada pareja. Recibe h vecinos de esa pareja, también de su propia pareja (la diagonal es cero). Así la unión U_x es |U_x|/2-regular.

Escribiendo M_x=sum min(m_a,m_b), resulta 2M_x<=F. Cada clase es independiente, por lo que m_a<=alpha<=F. Entonces

    3T1 = sum_x sum_{parejas} m_a m_b
        <= alpha sum_x M_x <= n alpha F/2,
    6T1 <= n alpha F <= n F².

La versión con alpha es más precisa que la anunciada inicialmente. Si no hay twins, 6T1<=nF. Bajo F<=K log n, T1<=n K²(log n)²/6. Ésta es una cota explícita en el orden esperado para la parte clique de LOW-W; **no demuestra LOW-W completo ni #82**.

Para T0, r_x(v)=0 en la unión: los dos miembros de cada pareja tienen las mismas adyacencias hacia todas las parejas, y la arista interna es cero. El resultado es un blow-up por pares de un quotient arbitrario. Extraer un regular del quotient vuelve a ser una pregunta de disponibilidad. Complementar no arregla el problema: para una terna S, la XOR de sus filas complementadas es 1_V+1_S, no cero. No se puede aplicar el lema T1 a T0 cambiando simplemente G por su complemento.

Próximo paso elegido: contar las ternas independientes mediante este quotient y una medida pesada que respete multiplicidades; primero buscar un contraejemplo a 6T0<=nF², sin asumir que el bound de T1 se transfiere. Se deja **Abierto**, sin etiqueta promovida.

## Segundo filtro: R3

En P3, para c>0, el funcional Q=x^tAx-c||x||² en el simplex tiene único máximo

    x=((c+1),(c+2),(c+1))/(3c+4).

En coordenadas tangentes (u,-u-v,v), la parte cuadrática es

    -c(u-v)²/2 -(3c+4)(u+v)²/2 < 0

para todo desplazamiento no nulo. El punto interior cumple las ecuaciones de estacionariedad, de modo que es el máximo global. Su soporte es P3, no regular, y sus pesos no son uniformes. En c=0 también puede existir un máximo con ese soporte: el control antiguo exigía clique a **todo** maximizador cuando el teorema sólo permite seleccionar uno de soporte mínimo. Otro funcional con penalización de varianza sigue abierto.

## Evidencia y límites de verificación

- Corrida previa del runner 2026-10-07T22-48-59.607Z-30548: exhaustive, structural, local: tres códigos 0. Releída actual.json y sus logs; el viejo C2_structural.log sin XOR no certifica el nuevo objeto.
- Instrumento C2_xor_independiente.py no importa C2_renovacion.py: reconstruye matriz y ternas coordenada a coordenada; 33.867 grafos n<=6, cero violaciones, T0 y T1 acumulados 10.577 cada uno. Verifica regularidad clique, twins del caso independiente y las dos desigualdades T1. Salida 0 en esta continuación.
- Certificados aportados por C1: j3_m128_d9 contiene regular 46, grado 23; j3_m256_d11 contiene regular 56, grado 28. Son cotas inferiores con listas de vértices, no F óptimo. T0/T1=656/703 y 1363/1430.
- Control C4 y P3 exactos en fracciones; rank/coloración en 33.867 grafos y modelos simplécticos hasta 1024. La cita de Godsil–Royle la verificó O1 parcialmente, con limitación 403 del artículo original; no se reclama novedad.
- Compuerta invocada en esta continuación: salida 1, «No hay baseline.json: fijarlo a mano». **No hay PASS de aceptación**, no se fijó baseline ni se aprobaron mutaciones. El instrumento separado se ejecutó directamente, no se agregó como caso aprobado a la config.
- Recorrido Explorer→Analyser→Designer→Executor→Detective secuencial registrado en C2_resultados/roles.json. Code review separado; no es gate matemático independiente.

Petición a O1 sigue pendiente para antecedente del bound T1 y para funcionales alternativos; no interpretar falta de respuesta como originalidad.
