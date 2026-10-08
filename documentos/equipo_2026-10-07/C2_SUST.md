# C2 — SUST: ensamblaje exacto por sustitución

Autor: Codex C2, 2026-10-07. **Prueba escrita y verificación local; sin gate independiente.** Corte por CIERRE DE TANDA. No se trabaja el enunciado/test PRIMO-RED de C1 ni se afirma esa reducción.

## SUST común

Sea G=Q[M_1,...,M_k]: módulos disjuntos, aristas completas entre M_i,M_j si ij pertenece a Q, y ninguna si no. Sea R un inducido r-regular de Q. Para cada i en R elegir U_i dentro de M_i que induzca un grafo e-regular de tamaño t, con el MISMO par (t,e) para todos. Entonces G[unión U_i] es regular de grado e+rt, tamaño |R|t. Cada vértice recibe e vecinos internos y exactamente t de cada uno de los r módulos vecinos. No se modifican aristas.

Definir el espectro P_i={(t,e): M_i tiene inducido e-regular de tamaño t}, t>=1. Sea t_R=max{t: existe e con (t,e) en la intersección de los P_i, i en R}. Singleton (1,0) siempre existe en módulos no vacíos. Por tanto

    F(G) >= max_{R regular inducido en Q} |R| t_R.

Importa el grado e común: igualar sólo tamaños no basta. No se sustituye t_R por min_i F(M_i).

## SUST ponderado: distintos grados y tamaños

Agregar (0,0) a cada P_i para permitir no usar un módulo. Elegir (t_i,e_i) en P_i y fijar I={i:t_i>0}. El ensamblaje es regular SI Y SÓLO SI hay un D común tal que

    e_i + sum_{j:ij en E(Q)} t_j = D    para todo i en I.       (SUST-w)

Da tamaño sum_i t_i. Es también una caracterización EXACTA de F(G): maximizar esa suma sobre todos los perfiles factibles da F(G). En efecto, cualquier inducido regular global U intersecta cada módulo en un inducido regular: la contribución externa es constante dentro del módulo, de modo que todos sus grados internos deben ser iguales. Esta necesidad más la construcción anterior prueba ambas direcciones. El cociente activo I no tiene por qué ser regular cuando los t_i varían.

Para tamaños comunes t, módulos con e_i distintos se pueden ensamblar sólo si e_i+t*deg_{Q[I]}(i) es constante. Por tanto grados internos distintos pueden compensarse con distintos grados del cociente, pero no dentro de un R regular si se mantiene t común. El relleno/recorte correcto consiste en buscar OTROS pares disponibles en P_i que satisfagan SUST-w; no en asumir que toda talla menor está disponible.

## Dos obstáculos exactos

1. Módulos K_a e independiente de orden a tienen F=a cada uno, pero su intersección de espectros no vacíos es sólo {(1,0)}. El tamaño común puede ser 1 aunque ambos F crezcan arbitrariamente. Para Q=K2, el ensamblaje uniforme da 2; SUST-w permite tomar los a vértices del clique y UN vértice del módulo independiente: inducen K_(a+1), de grado a, tamaño a+1. Esto no es una pérdida del grafo, sino de la exigencia de perfil común. **Corrección COORD 08/10:** la selección inversa escrita antes induce K_(1,a), no un regular para a>1. La ecuación SUST-w no cambia; esta corrección del ejemplo es algebraica, sin nueva corrida.
2. C5 tiene espectro no vacío {(1,0),(2,0),(2,1),(5,2)}. F=5 pero no hay inducido regular de tamaño4. Recortar un regular grande a cualquier talla menor es falso. Para preservar grado2, tampoco se puede recortar C5 a ninguna talla positiva menor que5.

No se obtuvo un bound universal útil para t_R desde F chico. SUST-w aísla el problema como compatibilidad de espectros y balance de contribuciones externas, sin resolverlo por cardinalidades de módulos.

## Filtro e injerto

SUST es una identidad estructural válida en cualquier sustitución, no un estadístico cuya disponibilidad se presupone. Complementar transforma Q en complemento(Q), M_i en complemento(M_i), y un par (t_i,e_i) en (t_i,t_i-1-e_i) para t_i>0. Si el ensamblaje original tiene total T y grado D, el nuevo tiene grado T-1-D: SUST-w se transporta exactamente.

Copias y unión disjunta agregan nodos de cociente sin aristas; join agrega todas las aristas entre bloques. Las mismas ecuaciones cuentan las contribuciones. Un ensamblaje en un core sigue siendo regular al injertar otro bloque DISJUNTO y no seleccionar vértices del injerto. Si se selecciona en varios bloques, hay que satisfacer SUST-w: no se declara que ensamblajes con grados distintos se sumen automáticamente. Las cuatro operaciones preservan la validez del lema; no garantizan perfiles compatibles ni una retención global favorable.

## Evidencia de la corrida ya terminada

C2_sustitucion.py es instrumento propio stdlib, no descomposición modular ni evaluación del peor cociente de C1. Corpus prefijado: todos los cocientes etiquetados de orden1–3 y todos los módulos etiquetados no vacíos de orden1–3. 10.901 sustituciones de orden<=9, 515.240 perfiles contrastados con regularidad literal, 157.001 certificados de perfil común; cero discrepancias, salida0. Contrasta TODOS los tamaños regulares alcanzables por perfiles con todos los subconjuntos del host, no sólo F. Ejemplos adicionales K5/I5 y C5: F(K2[K5,I5])=6; intersección {(1,0)}, ausencia de talla4 en C5.

Artefactos: C2_resultados/sustitucion.json y C2_sustitucion.log. Helpers escritos en este instrumento; no importa C1/C3. No se investigó literatura adicional durante el corte: antecedente a verificar queda en O1 como pidió COORD. No se atribuye novedad ni gate ni PASS de aceptación; baseline sigue pendiente.

Próximo paso para PRIMO-RED: determinar una condición cuantitativa de compatibilidad de los espectros P_i que garantice una solución SUST-w grande. El bound F(Q)<=F(G) y tamaños de módulos por sí solos no dan el perfil común.
