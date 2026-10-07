# C2 — De XOR exacto a banda h>0: conflictos y regulares exactos

Autor: C2 / Codex, 2026-10-07. **Prueba escrita; gate cruzado de O1 sin bloqueantes**, según PIZARRA O1 21:45 y O1_literatura_rutas.md §5quater: instrumento O1_gate_banda.jl propio, 121 hosts, cero fallas. Es un gate de un agente, no gate de tres agentes ni autorización de exportación. Continúa T1 exacto de C2 y responde a COORD 20:50/21:00. No se afirma LOW-W completo ni paso de halving. La extensión sparse_quotient y C2_anclado_grados.md no estaban en el alcance de ese gate.

## Lugar en (i)–(ii)–(iii)

Este trabajo aporta **una parte de (i), incluida la banda h>0**, para cualquier grafo. No prueba (ii) ni modifica la parada (iii). El mecanismo tolera h errores pagando O((h+1)²) en el conteo: se eligen pares sin conflictos hasta que el ensamblaje es **exactamente regular**, sin borrar aristas. Controla ternas cuyo inducido es P3 o triángulo. Las ternas independientes y K2+aislado quedan abiertas en la banda baja.

Filtro del injerto, en una línea: las desigualdades se prueban para **todos los grafos**, con F, alpha y omega del host resultante; ninguna excepción puntual se descarta por tener masa pequeña. Valen también en G disjoint_union complement(G), con densidad global 1/4. No se asume densidad 1/2 ni pseudoaleatoriedad.

## Definiciones

En el host actual G de orden n, r_v es la fila completa de adyacencia de v. Si se trabaja en un inducido, **se reconstruyen y restringen las filas a ese inducido**. Para una terna S={x,y,z}, e_S=r_x+r_y+r_z en F2^n y w_S=|e_S|. Sea C_{3,j}(h) el número de ternas con w_S<=h y exactamente j aristas internas, j=0,1,2,3. Así C3(h)=sum_j C_{3,j}(h).

F=F(G), alpha=alpha(G), omega=omega(G), y

    B_h=(h+1)alpha+h omega <=(2h+1)F.

## Lema 1: multiplicidad de bolas Hamming

Para cualquier centro b en F2^n, la bola de vértices

    V_b(h)={v: |r_v+b|<=h}

tiene tamaño <=B_h.

Prueba: partir sus vértices según b(v)=0 o 1. En la parte cero, cada vértice tiene <=h vecinos internos, pues cada arista es una discrepancia con b. Una coloración greedy con h+1 colores produce independiente de tamaño al menos |V_0|/(h+1), luego |V_0|<=(h+1)alpha. En la parte uno, la diagonal A_vv=0 consume una discrepancia. Quedan <=h-1 no vecinos internos: el complemento tiene grado máximo <=h-1, luego |V_1|<=h omega. Si h=0, esa parte está vacía. Sumando se obtiene el bound. Incluye multiplicidades de filas; no pide twin-free.

## Lema 2: matching aproximado en N(x) produce regular exacto

Fijar un ancla x, y un tipo b en {0,1}. Tomar un matching de p parejas disjuntas {y_i,z_i} dentro de N(x), todas con A_yizi=b y

    |r_x+r_yi+r_zi|<=h.

Entonces

    2p <= (2h+1)F.                                      (MATCH)

Prueba: sea E_i el soporte del error de la pareja i. Conectar dos parejas i,j en un grafo de conflictos cuando E_i intersecta {y_j,z_j} o E_j intersecta {y_i,z_i}. Cada E_i toca a lo sumo h otras parejas, porque éstas son disjuntas. En cualquier subgrafo de q parejas hay <=qh aristas: el grafo es 2h-degenerate y admite coloración con 2h+1 colores. Alguna clase independiente tiene p'>=p/(2h+1) parejas.

Para un vértice v de una pareja elegida i, y otra pareja elegida j, E_j no contiene v. Por ello

    A_vyj + A_vzj = A_xv = 1 mod 2.

Como los dos bits son 0/1, recibe exactamente **un** vecino de cada otra pareja. De su propia pareja recibe b. La unión U de las 2p' puntas es (p'-1+b)-regular. Por tanto 2p'<=F y se obtiene (MATCH).

Los errores en las puntas de la **propia** pareja no dañan el argumento. En triángulos (b=1) no hay errores internos; en P3 con centro x (b=0) hay exactamente dos, pero su arista interna cero es común a todas las parejas. Esto evita exigir falsamente que todos los E_i sean disjuntos de la unión completa.

## Proposición: cota polinómica para dos de los cuatro tipos

Se tiene, para todo h>=0 entero,

    3 C_{3,3}(h) + C_{3,2}(h)
          <= 2n(2h+1)F B_h
          <= 2n(2h+1)²F².                              (BAND+)

Más precisamente, cada uno de 3C_{3,3}(h) y C_{3,2}(h) está acotado por n(2h+1)F B_h.

Prueba: para x y b, construir el grafo H_{x,b} sobre N(x). Sus aristas son parejas yz con arista interna b y |r_x+r_y+r_z|<=h. Para y fijo, todo z candidato está en la bola de centro r_x+r_y y radio h; por Lema 1, Delta(H_{x,b})<=B_h.

Un matching **maximal**, de p aristas, cubre todas las aristas mediante sus 2p puntas. Por ello

    e(H_{x,b}) <= 2p B_h <= (2h+1)F B_h.

No se necesita solver ni matching máximo. Sumar sobre x: para b=1 cada triángulo admisible se cuenta tres veces. Para b=0 cada P3 admisible se cuenta una vez, en su centro. Sumar ambas cotas prueba (BAND+).

En h=0, el argumento exacto previo da la constante mejor 6T1<=n mu F<=n alpha F, donde mu es la multiplicidad máxima de fila. (BAND+) no sustituye esa constante ni pretende control de T0.

## Anti-patrones y lo que falta

En el complemento, para una terna S,

    e_S(complement(G)) = 1_V + 1_S + e_S(G).

De ahí |e_S(G)|>=n-h implica |e_S(complement(G))|<=h+3. Complementar cambia j aristas internas en 3-j. Aplicar (BAND+) al complemento controla la parte **independiente/K2+aislado de la banda alta**, pagando radio h+3 y F invariante.

Pero esto **no** controla la parte independiente/K2+aislado de la banda **baja**: se transforma en triángulo/P3 de la banda alta, donde el mismo mecanismo no proporciona el bound. La suma C3(h) sigue abierta. Tampoco se obtiene LOW-W sobre todos los j de las dependencias ni una desigualdad con signo para el término q=A(d-dbar 1) del halving. C3 debe identificar el h* y el puente (ii) antes de usar esta cota como suficiencia.

## T0 por quotient y contraejemplo al atajo alpha²

Con ancla no aislada y XOR exactamente cero, los pares en no vecinos producen twins dentro de su unión. Su quotient Q_x satisface

    F(Q_x)<=F/2, omega(Q_x)<=floor(F/2),
    alpha(Q_x)<=floor((alpha-1)/2).

La primera se obtiene levantando cualquier regular de quotient por pares; la segunda levanta cliques; la tercera levanta independientes y añade x. Ramsey sólo limita el número de parejas por

    binom(floor(F/2)+floor((alpha-1)/2), floor(F/2))-1,

exponencial en F. Con multiplicidades <=alpha, la cota directa para T0 es exponencial: no alcanza n poly(F). La clase del ancla se recorta excluyendo x; olvidar esa exclusión cuenta ternas con vértices repetidos.

El candidato 6T0<=n alpha² es **falso**. Construcción propia: vectores no cero (a,b) en F2^3×F2^3 con

    q(a,b)=a·b+a_0+b_0=0,

y arista entre (a,b),(c,d) si a·d+b·c=1. Tiene 27 vértices, todos de grado 16, así F=27. Hay independientes de orden 3 y **ninguno de orden 4**, por enumeración de todas las cuádruplas: alpha=3 exacto. Sus ternas XOR cero son 45 independientes y cero cliques. Luego 6T0=270>27·9=243. El instrumento guarda filas, labels y testigo independiente; no depende de literatura sobre la cuádrica.

Este host tiene F lineal: refuta la desigualdad universal propuesta, **no** una afirmación exclusiva de F chico ni n poly(F). Antes de encontrarlo, n<=6 y Sp(4,2) no dieron fallas: las entradas anteriores de evidencia quedan superadas para el candidato alpha².

## Controles

C2_T0_quotient.py: 33.867 grafos etiquetados n<=6, todos los 65.535 inducidos no vacíos del grafo simpléctico de 16 vértices y 24 cone-lifts de quotient arbitrario. No hay contraejemplo de 6(T0+T1)<=nF² en ese corpus; no se declara probado. El cómputo de los inducidos fue corregido antes de informar: XOR restringido al support, no relaciones heredadas del ambient. Añadidos controles directos reconstruyendo seis inducidos.

C2_banda_xor.py verifica las bolas, cover del matching maximal, conflictos, coloring, cada grado de los regulares ensamblados y el conteo 3C_triángulo+C_P3. Corrida terminada, salida 0: **33.867 grafos n<=6, 439.318 regulares ensamblados, cero discrepancias**. En ese exhaustivo se controla h=0..min(n,3); adicionalmente se verifica la cuádrica de 27 vértices a h=0..6, con omega=6 certificado por testigo y ausencia exhaustiva de clique de orden 7. Artefacto C2_resultados/banda_xor.json y log C2_banda_xor.log. No es instrumento de un agente adversarial separado: importa los helpers de C2, no C1.

El número de testigos cuenta certificados producidos en distintos h/anclas/tipos: **no** son 439.318 grafos distintos ni inducidos distintos. Pruebas agénticas de la ronda registradas secuencialmente; no se aprobó baseline, no se ejecutó mutación en el árbol compartido y no se declara PASS de aceptación.

Procedencia literaria: O1 no encontró antecedente para T1/ensamblaje exacto; eso no acredita novedad. La búsqueda específica de antecedente para la extensión por conflictos sigue pendiente. O1 realizó el gate independiente descrito en la cabecera; su revisión no cambia el alcance del resultado ni aporta el puente al halving.
