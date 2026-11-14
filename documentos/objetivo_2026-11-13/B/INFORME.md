# Camino B — Q₀, regular menos un vértice

Fecha: 2026-11-13. Procedencia: Codex, frente de la ola 2; una sesión, sin agentes adicionales.
Etiqueta de los argumentos de esta nota: **pruebas candidatas del autor, sin gate independiente**. Los censos se etiquetarán aparte según evidencia. #82 sigue abierto.

Fuentes de alcance: `../OBJETIVO.md`, completo; ficha Factory y aclaraciones de la coordinadora recibidas el 13/11 a las 19:53 y 19:55. Criterio anterior al cómputo: `CRITERIO.md`. No se modifican MAPA, AGENTS ni los otros frentes.

## 1. Filtro: lo que se demuestra y lo que falta

Escribir

    q(m) = min { min_v F(R−v) : |R|=m, R regular }.

Así Q₀ significa q(m)/log m→∞, con uniformidad en R y v; no un ω que dependa de un grafo fijo.

### B1. Implicación conocida por inclusión de clases

**Cuenta candidata.** q(m)≥f(m−1), porque R−v es un grafo de orden m−1. Por lo tanto #82 implica Q₀. Esta desigualdad tiene la dirección incorrecta para demostrar la recíproca.

Una reducción suficiente para la recíproca sería: constantes C,a independientes de G, y para todo G de orden n un regular R que lo contiene inducido, con n≤m≤n^a y un vértice v tales que F(R−v)≤C F(G). Entonces q(m)≤C F(G); como log m≥log n y m→∞, Q₀ daría F(G)/log n→∞ uniformemente. **No se ha construido esa reducción.**

La restricción de orden polinomial es suficiente pero no necesaria para esa implicación lógica: basta m≥n y el control con C absoluto, pues F(G)/log n≥[q(m)/(C log m)]·[log m/log n]. Bajo una familia hipotética F(G)≤K log n, el mismo control y la cota de Ramsey q(m)≥c log(m−1) ya fuerzan m≤n^{O(K)}. El hueco esencial es controlar los regulares propios creados, no sólo controlar el tamaño de la extensión.

**Caracterización exacta de los hosts no regulares de Q₀ (cuenta candidata).** Un grafo H no regular admite completación regular agregando un único vértice si y sólo si sus grados son d−1,d y el número de vértices de grado d−1 es exactamente d. En efecto, para terminar con grado d el vértice nuevo debe unirse a todos los de grado d−1 y a ninguno de grado d; su propio grado será la cantidad de bajos. La completación es por tanto única sobre H etiquetado. Si H es regular, una completación regular con un solo vértice sólo existe para H vacío o completo, casos triviales.

Así, Q₀ no cubre automáticamente toda secuencia de spread 1: impone además «cantidad de bajos = grado alto». Otro modo suficiente de cerrar el filtro sería transformar cualquier contraejemplo hipotético a #82 en un H con ese balance y F(H)≤C F(G). Tampoco se ha demostrado esa transformación.

### B2. Certificado del fallo del doble complementario

Sea A la matriz de G y J la de unos. El grafo con matriz

    [ A         J−I−A ]
    [ J−I−A     A     ]

es (n−1)-regular. Para cualquier I⊆V(G), seleccionar las dos copias de cada elemento de I produce un (|I|−1)-regular: hacia cada otro índice cada vértice recibe exactamente una arista entre las dos copias. Dado v, se omite su índice completo y quedan 2n−2 vértices regulares que evitan v. El candidato no controla F(R−v) por F(G).

### B3. Obstrucción a regularizadores con plantilla homogénea de t tipos

**Lema candidato, sin gate; no es una afirmación sobre toda inmersión regular.** Sea G un grafo **no regular** de orden n≥3 y 1≤t≤n. Cada vértice i de G se reemplaza por una fibra de t tipos. Dentro de cada fibra se pone la misma matriz simétrica D, diagonal cero. Entre fibras i,j se pone una de dos matrices simétricas 0–1 B₀,B₁, según ij sea no arista o arista de G. Las plantillas pueden depender de G y n, pero son las mismas para todos los índices y pares de índices. Si el resultado R es regular, entonces toda unión de fibras completas induce un regular. En particular, F(R−v)≥t(n−1).

**Prueba.** Sean b₀(a),b₁(a) las sumas de fila de las matrices cruzadas y δ(a) la suma de fila de D. El grado de (i,a) es

    δ(a)+(n−1)b₀(a)+deg_G(i)(b₁(a)−b₀(a)).

Comparar dos índices i,j con grados distintos en G obliga a b₁(a)=b₀(a) para cada a. Escribir b(a) para ese valor. La regularidad entre dos tipos a,c da

    (n−1)(b(a)−b(c)) = δ(c)−δ(a),
    (n−1)|b(a)−b(c)| = |δ(c)−δ(a)| < n−1.

Para t<n, la última desigualdad usa |δ(c)−δ(a)|≤t−1. Para t=n también es estricta: un grafo simple no puede tener a la vez un vértice aislado y uno universal, luego su spread es ≤t−2 (el caso t=1 es directo). La integridad implica b(a)=b(c), y luego δ(a)=δ(c). Una unión de k fibras tiene grado (k−1)b+δ independiente de vértice. Omitir la fibra de v demuestra la última afirmación. □

El doble complementario es t=2, D=0, B₁=I₂ y B₀=J₂−I₂. La versión inicial de esta nota requería universalidad sobre G y t<n; la comparación entre índices de grados distintos elimina esa hipótesis y cubre t=n. Esto es relevante bajo F chico: si F(G)<n, G necesariamente es no regular. **No** se excluyen conexiones dependientes del par de índices, bloques cruzados no simétricos con orientación de índices, fibras con grafos internos distintos, tamaños distintos, t>n u otros gadgets.

Para una plantilla homogénea que escape a esa conclusión con t>n, necesariamente b(a) no es constante. Entonces los grados de D son todos congruentes módulo n−1 y su spread es al menos n−1; por la misma observación sobre aislados/universales, t≥n+1. Es sólo una condición necesaria, no una imposibilidad de todos los gadgets de orden polinomial.

Si además se pretende F(R−v)≤C F(G), otra fibra completa evita v y obliga a F(D)≤C F(G). El caso no excluido exige, pues, un D de orden t>n, grados congruentes módulo n−1 y F controlado. No se construyó tal D con las garantías que faltan.

### B3bis. La inmersión polinomial por diferencias únicas tampoco basta

**Cuenta candidata, sin gate.** La embebibilidad inducida en grafos de Cayley es clásica (véase [Babai, handbook §3.4](https://people.cs.uchicago.edu/~laci/handbook/handbookchapter27.pdf)). Se puede verificar el obstáculo sin usar ese teorema: para n≥2, poner a_i=i+2ni², 0≤i<n, L=a_(n−1), y M=2(L+1). En Z/MZ tomar como conexiones ±(a_i−a_j) exactamente para las aristas ij de G.

Las diferencias positivas son únicas: a_i−a_j ≡ i−j (mod 2n), y 1≤i−j<n determina i−j; al dividir por esa diferencia, el cociente 1+2n(i+j) determina i+j, luego i,j. Como M>2L, tampoco se confunden diferencias positivas con negativas módulo M. Por lo tanto los a_i inducen G, y el Cayley resultante es regular de orden M=O(n³).

Pero M es par y las dos coclases de 2Z/MZ inducen regulares de orden M/2. Una evita cualquier v, de modo que F(R−v)≥M/2 y F(R−v)/F(G)≥M/(2n)→∞, incluso sin suponer F chico. Esta inmersión cumple la parte fácil (regularidad, inducción y orden polinomial) y falla por completo el control de F. **No** se excluyen inmersiones en circulantes de orden primo ni toda inmersión Cayley.

La obstrucción se extiende a cualquier inmersión por diferencias únicas en un grupo **abeliano de orden compuesto**: las C(n,2) parejas necesitan clases de diferencia no nula distintas, luego m≥C(n,2)+1; B6 fuerza F(R−v)≥√m=Ω(n), incompatible con un control constante bajo F(G)=o(n). En grupos impares la cuenta mejora a m≥n(n−1)+1, contando diferencias ordenadas. No se usa esto para excluir los grupos primos.

Otra condición necesaria, incluso en orden primo: el conjunto de conexión creado tiene tamaño ≤2e(G). Turán en R−v da F(R−v)≥(m−1)/(2e(G)+1). Por tanto el control F(R−v)≤C F(G) exige m≤1+C(2e(G)+1)F(G)=O(n²F(G)). Bajo F(G)≤K log n, una inmersión Sidon en orden primo tendría que vivir en la ventana Ω(n²)≤m≤O(n² log n) y controlar los regulares propios; ninguna de esas dos condiciones por sí sola demuestra la reducción.

**Veredicto del filtro: abierto.** Ni la recíproca Q₀⇒#82 ni una separación están demostradas aquí. Descartar el candidato o una familia de gadgets no demuestra que Q₀ sea un escalón estrictamente más débil. El criterio de corte condicional de OBJETIVO §3.2 no se activa sin demostrar equivalencia.

## 2. Clases: resultados con hipótesis explícitas

Búsqueda previa y control posterior en el corpus: `rg` sobre `documentos/`, `codigo/`, `historia/`, excluyendo B, con `fuertemente regular|Cayley|coclase|cosets|arco.transitiv` y, para B3bis, `Sidon|Sídon|inmersi.n.*Cayley|embedding.*Cayley`. Antecedentes localizados: `../OBJETIVO.md:133`, `documentos/equipo_2026-10-07/O1_literatura_rutas.md:272` (mecanismo de coclases), `documentos/factory_2026-11-11/G3/INFORME.md:175` (Evans/SRG) y `documentos/R1_ramaB_rango_LITERATURA_2026-08-22.md:107`. No se afirma novedad por no hallar la misma fórmula: B4 y B6 se presentan como pruebas elementales candidatas del autor, pendientes de gate.

### B4. Fuertemente regulares: cota lineal

Sea R fuertemente regular con parámetros (m,d,λ,μ). Para cada v, N(v) induce un λ-regular: para u vecino de v, sus vecinos en N(v) son exactamente los λ vecinos comunes de u,v. El conjunto M(v)=V\(N(v)∪{v}) induce un (d−μ)-regular: cada u∈M(v) tiene μ vecinos en N(v), no es vecino de v y tiene d vecinos totales. Por tanto

    F(R−v) ≥ max(d,m−1−d) ≥ (m−1)/2.

Ambos conjuntos evitan v; no se presupone transitividad ni existencia de una coclique que alcance Hoffman. Si uno de los conjuntos es vacío, se usa el otro. Para completos y vacíos la conclusión es F(R−v)=m−1. Es un argumento elemental desde la definición; no se anuncia novedad.

**Hipótesis y rango:** grafo simple finito fuertemente regular, primitivo o imprimitivo; vale para **cada** vértice v, sin que v se elija favorablemente. Sólo se usan d,λ,μ constantes de la definición. Los casos completos/vacíos se tratan directamente como arriba, incluso si una convención bibliográfica los excluye de los SRG.

### B5. Arco-transitivos: cota de raíz

Si R es arco-transitivo de grado d>0, el estabilizador de v actúa transitivamente en N(v), de modo que ese inducido es regular y tiene d vértices. Además, cualquier grafo de orden m−1 y grado máximo ≤d tiene un independiente de orden al menos ⌈(m−1)/(d+1)⌉: tomar sucesivamente un vértice y borrar a lo sumo d+1 vértices. En consecuencia

    F(R−v) ≥ max(d,⌈(m−1)/(d+1)⌉)
             ≥ (√(4m−3)−1)/2.

La última desigualdad se obtiene separando d por encima o por debajo de la raíz de d(d+1)=m−1. Si d=0, el conjunto completo R−v es independiente. La cota es uniforme y prueba Q₀ en esta clase.

### B6. Cayley abelianos de orden compuesto: cota de raíz

Sea R=Cay(A,C), A finito abeliano de orden compuesto m y C=−C, 0∉C. Si H<A es cualquier subgrupo propio, cada coclase a+H induce una copia de Cay(H,C∩H), regular. Para cualquier vértice prohibido v hay una coclase que no lo contiene.

Sea p el menor primo divisor de m. Existe un homomorfismo sobreyectivo A→Z/pZ (por la estructura de grupos abelianos finitos), cuyo núcleo H tiene índice p. Como m es compuesto, p≤√m; así

    F(R−v) ≥ |H| = m/p ≥ √m.

No hace falta balance de conexiones entre las otras coclases: se toma **una sola** coclase. Más generalmente, cualquier Cayley, incluso no abeliano, satisface la cota |H| para todo subgrupo propio H, eligiendo una coclase en la convención de acción correspondiente.

**Hipótesis y rango de la cota √m:** A finito abeliano, m compuesto (m≥4), C simétrico sin identidad, grafo simple; no se requiere conexión ni transitividad de arcos. Vale para **cada** v, eligiendo cualquier coclase del núcleo que no lo contenga. La generalización no abeliana da |H|, no afirma √m.

**Límite exacto:** para A de orden primo los únicos subgrupos son {0},A. El argumento da sólo 1, no una cota polinomial. Los circulantes primos siguen como subclase pendiente en el caso general; los de Paley quedan cubiertos por B4.

### B7. Vértice-transitivos: criterios suficientes, caso general abierto

Toda órbita O de cualquier subgrupo de Aut(R) induce un regular, porque ese subgrupo es transitivo sobre O. Si O es propio, la transitividad total de Aut(R) permite trasladarlo para que evite un v prescrito: elegir w∉O y un automorfismo que lleve w a v. Así una órbita propia de tamaño L da F(R−v)≥L para todo v.

En particular, si el estabilizador de v tiene a lo sumo r órbitas sobre V\{v}, la mayor tiene tamaño ≥(m−1)/r. Rangos r≤m^(1−ε) dan Q₀ polinomial. Un bloque propio de imprimitividad también sirve: el estabilizador conjuntista de un bloque es transitivo sobre él, y otra copia puede evitar v.

Estos criterios no se cumplen automáticamente para todo grafo vértice-transitivo. En un circulante primo cuyo estabilizador sólo contiene identidad e inversión, las órbitas del estabilizador tienen tamaño 2; las traslaciones no tienen órbitas propias grandes. No se concluye de ahí que Q₀ falle: se identifica el límite de estos argumentos.

Para orden primo, todo vértice-transitivo es un circulante: por órbita-estabilizador, p divide |Aut(R)|; Cauchy da un elemento de orden p, que en p puntos es un p-ciclo. Por tanto los circulantes primos son una dificultad real de ambas clases, no un borde que se pueda omitir.

## 3. Censo y verificación

Instrumentos propios en `codigo/objetivo_2026-11-13/B/`: enumeración C++ para todos los vértices borrados en una pasada; CP-SAT de cardinalidad **al menos k**, sin objetivo, para los circulantes. El complemento conserva exactamente la regularidad de cada conjunto S, con grado |S|−1−d_S, y conmuta con borrar v. Se pueden reconstruir los grados complementarios y los circulantes complementarios sin volver a resolverlos.

Para circulantes primos, las clases por multiplicadores son todas las clases de isomorfismo: en S_p la potencia de p que divide p! es p. Los dos subgrupos cíclicos regulares de orden p que se obtienen de una isomorfía son Sylow de Aut(R), luego son conjugados en Aut(R). Componer la isomorfía con esa conjugación la hace normalizar el ciclo de traslaciones. Su normalizador es el grupo afín x↦ax+b; b no cambia diferencias y a multiplica el conjunto de conexión. Para los grafos no dirigidos se identifican a y −a. Se agrega el complemento como ahorro, con multiplicidad explícita de 1 o 2 clases de isomorfismo; no se confunde complemento con isomorfismo.

**Pruebas focales, ejecutadas en VM:** 33.867 grafos etiquetados de órdenes 1..6, comparando barrido C++ y enumeración independiente, sin diferencias y con control de complemento. CP-SAT coincide con otra enumeración en los 51 grafos no isomorfos de órdenes 2..5. Pasaron siete métodos de test, que además comprueban 1.098 entradas del gadget inválido, las 12 plantillas universales de dos tipos halladas entre las 128 posibles, coclases, un SRG de retícula y controles de Paley en 5,13,17,29. Los controles de Paley verifican un testigo de orden (p−1)/2 por recuento de grados; no declaran que ese orden sea el máximo.

Log conservado: `pruebas-inicial.log`; salida del runner: `pruebas-inicial.json`. La batería tiene código 0; el runner inicial tiene código 1 únicamente por falta de baseline. Ver `roles.json` y `CODE_REVIEW.md`: cinco roles en una sesión y revisión del autor, sin gate independiente ni aceptación humana de propuestas.

### Cobertura y tablas

**Etiqueta: censo exacto ejecutado por el autor, sin gate independiente.** [TABLAS.md](TABLAS.md) contiene los mínimos, la cantidad de minimizadores, un testigo y las razones contra el orden, su mitad entera y su raíz. Cada celda regular muestra ambos grados complementarios y distingue sus cantidades por grado.

- Regulares: todas las clases de isomorfismo simples de órdenes 1..14, conexas o no. Se procesaron directamente 25.546.000 grafos en 44 celdas de grado ≤(n−1)/2, y el complemento cubre 50.724.122 clases de todos los grados. Cada shard terminó, y el número declarado por geng coincidió con el consumido por C++. Se contrastaron además las celdas grandes con los conteos externos de Meringer y la descomposición en componentes para incluir los desconectados.
- La celda (14,6) sí se ejecutó completa: 21.609.301 grafos. La muestra de rendimiento previa, 201.664 grafos en 24/2400 particiones, proyectó 246,16 s y 369,24 s con margen 1,5, por debajo del corte de tres horas. La muestra sólo decidió presupuesto; no se usó para declarar un mínimo.
- Circulantes: todos los primos 2,3,5,7,11,13,17,19,23,29,31. Se resolvieron los 1.854 representantes por multiplicadores y complemento. No quedó ningún UNKNOWN. Los registros exactos tienen un testigo verificado y un INFEASIBLE en F+1, salvo F=p−1, donde la cota superior es la cardinalidad del host sin 0.
- Auditoría del cierre: cada testigo extremo de las 44 celdas regulares se contrastó por enumeración independiente de combinaciones para **todos** sus vértices borrados. Se revisaron las decisiones y testigos de los circulantes. El driver terminó con código 0, entre 20:12:55 y 20:22:53 ART (9 min 58 s para las fases del censo, sin contar preparación, descarga ni revisión).

Artefactos: `evidencia.json.gz` (25.712 bytes, SHA-256 `8780d61a6f094e2b41085f4e7ca913d7a8170834a71326887440dcd2e8d91b66`), `censo-manifest.json` y `estimacion.json`. La transferencia completa también se verificó por SHA-256. Los datos incluyen multiplicidades, testigos, límites, umbrales INFEASIBLE, histogramas y vectores independientes de los extremos. Los registros de todas las decisiones por instancia y por shard se conservan en `erdos3:/home/azureuser/objetivo_2026-11-13/B/results/`.

Huellas del cálculo del censo: `e238143751a4da7140f029d37e3ed73f939625ecd41d928a6583734393ca1e0a` (combinación de `census.py` y `q0_enum.cpp`). Versiones observadas: Python 3.12.3, OR-Tools 9.15.6755, nauty 2.8.8+ds-5 y g++ 13.3.0. Las ampliaciones posteriores del test de B3 no cambiaron esas dos fuentes ni invalidaron el censo.

### Pregunta original y pregunta nueva

La **pregunta original**, q/p<1/2, tiene respuesta sí: C₅−v=P₄ y F(P₄)=2. No hay un regular de orden 3 ni 4 en P₄, y dos vértices sí sirven; razón 2/5.

La pregunta **NUEVA**, F(R−v)<(p−1)/2, quedó fijada en CRITERIO.md a las 20:05:07 ART, antes de ver resultados de F(R−v) para p>5. El primer primo del censo que la satisface es **19**: R=Cay(Z/19Z,±{2,4,5}) tiene F(R−0)=8<9. Un testigo 3-regular es {1,3,5,6,8,9,11,13}, máscara 11114 en decimal; CP-SAT declaró INFEASIBLE el umbral 9. La transitividad lleva la misma conclusión a cualquier v. Hay seis clases de isomorfismo minimizadoras en p=19.

Para p=23,29,31 los mínimos son 10,11,12, respectivamente. La razón q/p oscila: para p≥13 está entre 0,3793 y 0,4706; q/√p está entre 1,6641 y 2,1553. Estos números describen la franja censada, **no** prueban monotonía, una ley de raíz ni ningún exponente asintótico. Refutan la cota universal finita F(R−v)≥(p−1)/2 en circulantes primos; no refutan Q₀ ni acercan por sí solos una decisión de #82.

### Un extremo regular que muestra por qué importa el vértice fijado

El censo completo da q(13)=q(14)=5. En (14,6) sólo 30 clases alcanzan 5. Un testigo, con vértices numerados desde 0, es:

```text
graph6 = M?`FFDwFo}~_|GnG?
v = 11
S = 0x153
F(R−v) = 5
F(R−i), i=0..13: 6,6,8,8,6,6,8,8,6,8,8,5,6,6
```

El vector completo fue calculado por el oráculo independiente. Sólo v=11 da 5 en este ejemplo; no se presenta como un grafo en el que todos los vértices tengan el mismo valor. Los otros extremos, cantidades de minimizadores e histogramas están en las tablas y los datos.

### Comprobación ampliada de B3

Al fortalecer B3 se extendió sólo su caso focal: se recorrieron exhaustivamente las 128 plantillas de dos tipos y las 32.768 de tres tipos sobre los ocho hosts de orden 3. En las seis bases no regulares hubo 72 y 408 regularizaciones aplicables, respectivamente; todas conservaron regulares en las uniones de fibras. También se reencuentran 12 y 68 plantillas universales. La prueba focal terminó con código 0 en 1,452 s en VM. Es control del autor en n=3,t=2,3, incluido el borde t=n; **no** es un gate del lema para todos los órdenes.

Tras revisar ese delta y reutilizar la evidencia vigente de los otros métodos, se fijó por IA el baseline con una corrida unitaria del caso remoto: código 0, 36.529 ms de transporte+ejecución; los siete métodos Python terminaron en 1,750 s. Se conserva en `pruebas-unitarias.*`. El baseline no se fijó para esconder ningún fallo: el caso inicial y el delta ya habían pasado. No se repitió ningún censo.

Para que Factory pueda repetir también el cierre de datos con una sola PRUEBA, se añadió la auditoría de `summarize.py` al mismo comando, con comparación SHA-256 contra `evidencia.json.gz` versionado. Se verificó ese cambio de transporte: **código 0, 35.243 ms**, siete métodos Python en 1,752 s, 44 extremos auditados y evidencia con hash idéntico. Estos son los resultados de `pruebas-final.*`; la corrida unitaria anterior queda en `pruebas-unitarias.*`. La entrada persistente de VM queda ligada al artefacto versionado, y cualquier diferencia hace fallar el comando. No se vuelve a generar el censo.

Se comprobó además la copia limpia: `core.autocrlf=true` podía cambiar los bytes de texto. El verificador normaliza sólo CRLF→LF en script y fuentes; el gzip se compara byte por byte. Una copia temporal explícita con todos los archivos de código convertidos a CRLF ejecutó el comando actual con **código 0**, siete métodos en 1,750 s, los 44 extremos y el mismo hash. Ver `pruebas-crlf.log`; no se modificó Git ni se repitió el censo. No se midió por separado el tiempo total de transporte de esta regresión.

La compuerta, ejecutada con el mismo contexto de permisos que el runner, terminó con **ESCALAR, código 3**: no hay medición de mutación ni aceptación humana de casos y requisitos. Ver `compuerta.md`. Un intento previo dentro del sandbox no pudo lanzar Node→git (`EPERM`) y mostró «sin-git»; se diagnosticó y se volvió a consultar la compuerta fuera del sandbox, sin volver a ejecutar tests. No se afirma PASS ni gate M4.

## 4. Ataque general por conjuntos borrados: qué es lineal y qué no

Sea y=1_T, con v∈T. En un d-regular, R[V\T] es regular si y sólo si existe c tal que (Ay)_u=c para todo u∉T. Para un **T fijo** son ecuaciones lineales, pero al elegir T el conjunto de filas exigidas depende de y. Una escritura global correcta es

    (1−y_u)((Ay)_u−c)=0,  y_u∈{0,1}, y_v=1.

Hay productos y_u y_w y también c y_u: la búsqueda no se volvió un sistema lineal entero por el cambio de variable. La solución fraccional y=t·1 tiene residuo cero en un regular para cualquier t, pero no demuestra redondeo exacto. Discrepancia pequeña tampoco implica discrepancia cero en cada fila superviviente.

Imponer Ay=c·1 en **todas** las filas sería más fuerte y pierde soluciones. Por ejemplo, en K_m, A=J−I obliga a y constante si Ay es constante: no hay y binario no trivial. Sin embargo todo subconjunto propio no vacío de K_m induce un regular. Esa relajación/restricción no puede reemplazar la condición externa.

Para un fuertemente regular vale A²=(d−μ)I+(λ−μ)A+μJ. Esa identidad por sí sola no convierte un T externo-regular en partición equitativa: también haría falta controlar Ay sobre T. Si, además, R[T] es a-regular y el cruce desde afuera es b-constante, entonces Ay=(a−b)y+b·1 y el vector centrado de y es un autovector restringido con autovalor a−b. No se impone esa hipótesis extra en Q₀. B4 obtiene la cota sin necesitar un teorema de existencia de conjuntos equitativos.

En el caso no trivial, los dos autovalores restringidos son las raíces de x²−(λ−μ)x−(d−μ)=0; la condición adicional exigiría a−b∈{r,s}. Esa restricción es una consecuencia **si** T es también regular, no una prueba de que exista el T que Q₀ necesita.

**Balance del ataque general:** quedan abiertos el redondeo exacto y una garantía superlogarítmica para todos los regulares. No se probó un nuevo lema de entropía o coloreo parcial que cierre Q₀.

## 5. Pendientes reales y entrega

- Falta decidir Q₀⇒#82 o una separación: la obstrucción B3 y las inmersiones fallidas no prueban ninguna de las dos. M2 queda satisfecho en su parte de censo, **no** en su exigencia de decisión demostrada del filtro.
- Falta una cota polinomial para todos los Cayley abelianos de orden primo y para los vértice-transitivos generales. B4–B7 precisan las clases que sí cubren y sus límites; no se presenta la clase completa como resuelta.
- El criterio de corte de §3.2 era condicional a demostrar equivalencia. Aquí no se activa, y no se sustituye por «no encontré reducción».
- M4 corresponde a otro frente, con instrumento propio. Este trabajo no lo sustituye ni solicita lanzar agentes adicionales.
- No se hizo stage, commit, push, publicación, cambio de NSG ni escritura en AGENTS/MAPA. La VM queda encendida; la coordinadora debe hacer la verificación remota que quiera conservar antes de desalocarla. No quedan censos ni tests propios corriendo.

ESTADO: Camino B bloqueado: el filtro Q₀⇒#82 sigue sin decidir; censo exacto y argumentos por clases entregados sin gate independiente
