# Erdős #82 · Ola 0 · Astra · 14/12/2026

**Refutado con testigo, en los tres casos.** A falla incluso con emparejamientos.
En B la barrera de las parejas completas es exactamente de orden n²/log n.
En C el peor tamaño homogéneo tiene logaritmo de orden √log p · log log p.
Propongo además D, una forma de obtener un regular aunque falle una simetría multiplicativa.

**Abierto.** #82, Q₀, la transferencia TR, la distancia necesaria para F chico en B
y la potencia para regulares generales en C. Ningún ejemplo de abajo refuta esos enunciados.

Sesión `01a276c8-ab85-72b1-a6f1-b4e01b983f51`, `gpt-6.3-astra`. Trabajo a ciegas, sólo papel.
Las etiquetas Probado y Refutado con testigo corresponden al autor, sin revisión independiente.
Los cortes A–C son los de la [propuesta del 12/12](../../2026-12-12/caminos-nuevos.md).
Para la ronda siguiente dejo un blanco y un corte por rama. Todos los logaritmos son en base 2,
salvo ln. F es el mayor orden de un inducido regular y hom el mayor de una clique o un independiente.

## A · El costo de exigir cruces constantes

**Lema A₀ y corte.** Para cada ε ∈ (0,1), ¿existe δ > 0 tal que en toda sucesión con
q ≥ n^ε grupos disjuntos de b → ∞ vértices y D ≤ q se pueden retener eventualmente
al menos q^δ grupos de al menos b^δ filas cada uno con todos los cruces constantes?
D acota por fila la distancia a su representante fuera del grupo.
Basta una sucesión para un ε fijo en la que exigir apenas dos filas por grupo
permita retener sólo q^o(1) grupos.

### Ataque 1 · Refutado con testigo A₀

Tomar q = 2^m, b = m+1, n = qb, ε = 1/2. Dejar un representante sin vecinos exteriores por grupo.
Entre las m filas restantes de cada par de grupos poner un emparejamiento perfecto uniforme,
independiente entre pares. Los interiores son libres. D = q−1.
Incluso se puede invertir cada cruce completo según cualquier grafo sobre los q grupos,
incluyendo en la inversión las posiciones de los representantes. Las discrepancias no cambian.

Si se retienen dos filas por grupo, un cruce constante debe evitar el emparejamiento
(un cuadrado 2 por 2 no puede estar lleno de aristas de un emparejamiento).
Cada grupo retenido aporta al menos una fila distinta del representante.
Para s grupos y una de esas filas por grupo, la probabilidad de evitar todas las aristas marcadas
es (1−1/m)^binom(s,2). La probabilidad de que exista tal elección es a lo sumo

    (qm)^s exp(−s(s−1)/(2m)) < 1    para s = ⌈4m ln(qm)⌉ + 1.

Por lo tanto para cada m grande existe una elección sin tal selección de s grupos.
Si se quiere fijar una familia determinada, tomar la primera lista lexicográfica de permutaciones
con esa propiedad. Como s = O(m²), esto corta simultáneamente todo δ positivo.
La refutación más barata usa los representantes aislados. Allí ellos mismos dan F ≥ q.

### Ataque 2 · Probado, extracción a escala de b

Para todo q ≥ 2, b ≥ 2 y D ≤ q, se pueden retener al menos s/2 grupos con al menos t/2 filas
por grupo y cruces constantes si 1 ≤ s ≤ q, 1 ≤ t ≤ b y st ≤ b/32.

En cada cruce sea X la entrada de una fila y columna uniformes independientes,
Y la entrada de la fila representante en esa columna y Z la de la columna representante
en esa fila. Y y Z son independientes. Si u = P(X ≠ Y), w = P(X ≠ Z), entonces

    min_c P(X ≠ c) ≤ u + min_c P(Y ≠ c) ≤ u + P(Y ≠ Z) ≤ 2u+w.

Pintar como errores las posiciones distintas de una constante óptima en cada cruce.
Sumando, hay a lo sumo 2qbD errores, pues b²(u+w) cuenta discrepancias en los dos sentidos.
Elegir s grupos al azar y t filas uniformes independientes entre grupos, sin reposición en cada uno.
El número esperado de errores es a lo sumo

    2qbD · s(s−1)/(q(q−1)) · (t/b)² ≤ 2s²t²/b ≤ st/16.

Fijar una selección con a lo sumo esa cantidad. Borrar una punta por error y descartar los grupos
que perdieron más de t/2 filas. Se pierden a lo sumo s/8 grupos. Esto prueba la afirmación.

**Probado, consecuencia.** Si q ≥ n^ε y b → ∞, tomar s = t = ⌊min(q,√(b/32))⌋.
Entonces log t = Ω_ε(log b). En cada grupo elegir un homogéneo de igual orden
⌊log(t/2)/2⌋ y conservar el tipo mayoritario. En el cociente de esos grupos tomar otro
homogéneo de orden ⌊log(s/4)/2⌋. La unión tiene grado interno común más el tamaño
de cada pieza por el número común de piezas vecinas. Da F = Ω_ε((log b)²).
La cota elemental usada acá y en C sale de R(a,b) ≤ R(a−1,b)+R(a,b−1) al separar
vecinos y no vecinos de un vértice. Con R(1,b)=R(a,1)=1, inducción da
R(t,t) ≤ binom(2t−2,t−1) ≤ 4^t.

**Abierto A₁ y corte.** Para cada ε ∈ (0,1), ¿existen c_ε > 0 y n_ε tales que para
todo n ≥ n_ε y todos los grupos de A₀ con b ≥ 2^(√log n), q ≥ n^ε y D ≤ q,
se tenga F ≥ c_ε log b · log n?
Corta una sucesión con F/(log b · log n) tendiendo a cero. Para intentar refutarlo,
tomar q = 2^(m²), b = 2^(m+1), n = qb e invertir los emparejamientos sobre b−1 filas
según un cociente arbitrario. Esta vez la unión aleatoria de A₀ no acota F.
El primer paso positivo es permitir cruces con un vecino por fila en ambos lados,
que también suman grados constantes.
La extracción probada ya da F/log n → ∞ si log b/√log n → ∞.

## B · Cuánto cuesta destruir las parejas completas

**Lema B₀ y corte.** En el [modelo de dos copias, §3.2](../../../documentos/objetivo_2026-11-13/B/FILTRO_2.md)
poner B₀ = J−I−A_G, Δ = B−B₀, h = |supp Δ|. Para toda sucesión con márgenes de Δ nulos,
B binaria y h = o(n²), ¿para cada índice prohibido v hay I que lo evite, de orden ω(log n),
con sumas de fila y columna de Δ[I,I] todas iguales a un mismo c?
Corta una familia infinita con un v y máximo O(log n), aun si F(G) es grande.
En efecto, para k = |I| los grados en las dos copias son k−1 más las respectivas sumas,
incluida la diagonal del cruce. Esto caracteriza las uniones de parejas correspondientes.

### Ataque 1 · Probado, piso universal

Sobre los n−1 índices restantes unir i y j si Δ cambia alguna entrada entre ellos.
Hay a lo sumo h aristas. Conservar en un orden uniforme los anteriores a todos sus vecinos
da un independiente de tamaño al menos Σ 1/(1+grado) ≥ (n−1)²/(n−1+2h)
por Cauchy. Retener la mitad mayoritaria según Δᵢᵢ ∈ {0,1}.
Por tanto el máximo k es al menos (n−1)²/[2(n−1+2h)]. En particular,
h = o(n²/log n) garantiza la conclusión.

### Ataque 2 · Refutado con testigo B₀, en el orden límite

La refutación usa una matriz triangular por bloque y un solo corrimiento que se corta en v.
Tomar m ≥ 5, L = ⌈log m⌉ y n = 2mL. En cada uno de L bloques cíclicos ordenar

    +1, −1, +2, −2, …, +m, −m.

Escribir z_i ∈ {1,−1} para el signo. Dentro del bloque poner Δᵢⱼ = z_i z_j
en el triángulo superior incluida la diagonal, y cero debajo. Agregar una entrada −1
de cada −r al +r del bloque siguiente, salvo del último al primero, donde el destino
es +(r+1) con m+1 leído como 1. El resto es cero. Prohibir el +1 del primer bloque.

**Probado, admisibilidad.** Dentro del triángulo, las sumas de fila son 0 en los positivos
y 1 en los negativos, por la suma alternada hasta el final. Las de columna son 1 en
los positivos y 0 en los negativos, por la suma desde el principio. Las entradas entre bloques
anulan exactamente esos márgenes. No hay posiciones opuestas no nulas fuera de la diagonal.
Poner en G una arista por cada +1 fuera de la diagonal y ninguna otra.
Así B₀ vale 0 en cada posición positiva y 1 en cada negativa, luego B = B₀+Δ es binaria.
El número de cambios es

    h = L[m(2m+1)+m] = 2Lm(m+1) = n²/(2L)+n = Θ(n²/log n).

**Probado, exclusión.** Sea I no vacío admisible. En cada bloque escribir Z para la suma
de los signos seleccionados. Para i seleccionado sea e_i el indicador de que su única pareja
entre bloques también se seleccionó. Al sumar fila y columna se obtiene

    2c = 1 + z_i Z − e_i.

El 1 adicional cuenta la diagonal por segunda vez. Si aparecen ambos signos en un bloque,
2Z = e_positivo − e_negativo obliga a Z = 0. Como c es entero, e_i = 1 y c = 0.
En un bloque monocromo ocupado de tamaño k se tiene 2c ≥ k, así que los dos tipos
de bloque ocupado no pueden coexistir.

Si sólo hay bloques monocromos, en uno positivo las filas suman k,k−1,…,1,
sin salidas hacia otros bloques. En uno negativo las columnas suman 1,…,k,
sin entradas de otros bloques. Luego k = 1 en cada uno y |I| ≤ L.

Si c = 0, en todo bloque ocupado hay igual cantidad de cada signo y cada seleccionado
tiene su pareja externa. Por la biyección entre negativos y positivos consecutivos,
todos los bloques tienen la misma cantidad a ≥ 1 de cada signo.
La suma de la columna de un positivo es el saldo de signos previo más 1 menos 1.
La de un negativo es 1 menos el saldo previo. Por tanto se alternan empezando en positivo.
Si P_j y N_j son las sumas de los rangos absolutos de los positivos y negativos
en el bloque j, se obtiene P_j ≤ N_j al emparejar en orden. Pero

    P_{j+1} = N_j  (j < L),         P_1 = N_L + a.

El salto m → 1 no puede usarse porque su destino es v. Sumando resulta
ΣP_j = ΣN_j + a, imposible. Esto agota los casos. Tomar un +2 por bloque logra L
con c = 1. El máximo es exactamente L.

**Abierto B₁ y corte.** Para todo K fijo, ¿existen η_K > 0 y n_K tales que
F(R_B−v) ≤ K ln n implique h ≥ η_K n² para todo n ≥ n_K y toda completación admisible?
Corta una sucesión con ese mismo K y h/n² → 0. El testigo anterior tiene una clique
de m en G. Para intentar refutar B₁ habría que romper esas cliques. Para probarlo,
empezaría por el caso de soporte orientado completo dentro de bloques, con signos
z_i z_j. En ese caso una clase de signo ya induce una clique de al menos medio bloque,
cualquiera sea la orientación. El hueco es forzar alguna estructura así o aprovechar
S ≠ T en los rectángulos de §3.2. La refutación de las parejas no decide B₁ ni TR.

**Abierto B₂ y corte, antes de B₁.** Repetir la pregunta suficiente con Δ simétrica
y el mismo corte de B₀. Primer intento de refutación barato, duplicar índices y usar
la matriz por bloques con Δ y Δᵀ fuera de la diagonal y ceros en ella.
Falla porque una mitad entera evita v y tiene todas las sumas nulas.
Para el ataque positivo, dentro de cada componente del soporte las filas suman cero.
Todas las componentes que no contienen a v pueden tomarse juntas. Sólo queda el caso
de una componente de n−O(log n) índices.

## C · La escala óptima de los homogéneos con pocos tramos

**Lema C₀ y corte.** Sean p primo impar, M = (p−1)/2, u = log p.
Cada coloración de [1,M] da un circulante al colorear diferencias por su valor absoluto
mínimo módulo p en las coordenadas de un generador. Si en algún generador hay
r ≤ 2^√u tramos constantes, ¿existen δ > 0 y p₀ absolutos tales que hom ≥ p^δ
para todo p ≥ p₀ y toda esa clase? Corta una familia con hom = p^o(1) para p no acotado.
Acotar sólo la longitud de una construcción particular no alcanza.

**Probado, resultado de los dos ataques.** El mínimo de log hom en esa clase es
Θ(√u log u). Los homogéneos de la cota inferior caben en [0,M] y se trasladan
fuera de cualquier v, pues hay a lo sumo tantos traslados prohibidos como puntos.
Esto da Q₀ en la clase.

### Ataque 1 · Refutado con testigo C₀

La refutación barata usa dos dígitos iniciales de cada distancia.
Sea B = ⌊2^(√u/3)⌋. Partir cada banda de enteros [B^j,B^(j+1)) en intervalos consecutivos
de longitud max(1,B^(j−1)), truncando en M. Hay a lo sumo B² por banda y
a lo sumo (1+u)B² ≤ 2^√u intervalos en total para p grande.
Colorear cada intervalo con un bit uniforme independiente.

Fijar t = ⌈4u⌉. La probabilidad de que existan t puntos homogéneos cuyas
binom(t,2) distancias caigan todas en intervalos distintos es a lo sumo

    p^t · 2^(1−binom(t,2)) < 1

para p grande. Fijar una coloración sin esa configuración, por ejemplo la primera
lexicográfica. Falta controlar los conjuntos con distancias repetidas.

Partir [0,p−1] en [0,M] y [M+1,p−1]. Dentro de cada mitad las distancias son ordinarias.
Encerrar cada mitad en un intervalo de B^d enteros con d = ⌈log_B p⌉ y subdividir
recursivamente en B hijos iguales. En un nodo de B^k enteros, k ≥ 1, elegir un punto
del homogéneo por hijo ocupado y conservar la paridad mayoritaria de los números de hijo.
Los candidatos distan al menos W = B^(k−1) entre sí. Toda distancia en el nodo es
menor que B^k y su intervalo de color tiene longitud a lo sumo W.

Si ya hay l < t puntos con distancias en intervalos distintos, al agregar x hay dos peligros.

1. Para un punto previo y un intervalo ya usado, a lo sumo dos candidatos tienen
   distancia en él, uno por lado. Se excluyen a lo sumo 2l binom(l,2).
2. Para dos puntos previos y,z, si |x−y| y |x−z| caen en el mismo intervalo,
   x debe estar entre ellos porque |y−z| ≥ W. Entonces |2x−y−z| < W.
   Se excluye a lo sumo un candidato por par por la separación W.

Contando los l ya elegidos, se excluyen menos de 4t³ candidatos. Con más de 8t³ hijos
ocupados se llegaría a t, contradicción. El número de hojas ocupadas en ambas mitades
es a lo sumo 2(8t³)^d. Como d = O(√u), log hom = O(√u log u) = o(u).
Este argumento cubre cualquier homogéneo, incluso en otras coordenadas.

### Ataque 2 · Probado, muchos dígitos por escala

Sea R = ⌈2^√u⌉ y supongamos r ≤ R. Partir de {0}, con suma máxima S = 0.
En cada escala elegir un entero a > S para que, para todo 1 ≤ j ≤ R,
el intervalo [ja−S,ja+S] no cruce un corte. Para cada corte entre c y c+1,
un a malo satisface |ja−c| ≤ S. Se excluyen a lo sumo 2S+1 enteros por corte y j.
Entonces alcanza con

    S < a ≤ S + R²(2S+1) + 1,       S' = S + Ra.

Se tiene S'+1 ≤ 8R³(S+1). Con D = ⌊log(M+1)/log(8R³)⌋ escalas
todos los intervalos quedan dentro de [1,M], y D = Θ(√u).

En los dígitos 0,…,R colorear cada par por el color de su distancia multiplicada por a.
Por la recurrencia de A hay un homogéneo de tamaño T = ⌊log(R+1)/2⌋.
Trasladarlo para que empiece en cero. Retener al menos D/2 escalas del mismo color
y tomar todas las sumas de un dígito por su paso en cada escala retenida.
En la mayor escala discrepante la diferencia absoluta es ja con un error de a lo sumo S.
Como a > S, las sumas son distintas y tienen todas las diferencias del color elegido.
Por tanto log hom ≥ (D/2) log T = Ω(√u log u).

**Abierto C₁ y corte.** ¿Existe δ > 0 tal que todo circulante primo R_g
con r ≤ 2^√u tiene F(R_g−v) ≥ p^δ para todo v y p suficientemente grande?
Corta una sucesión de la misma clase con F(R_g−v) = p^o(1).
El primer ensayo adverso es la misma coloración por intervalos. Para un ataque positivo,
en el segundo argumento conservar todos los niveles y elegir dígitos regulares
de grados posiblemente distintos entre niveles. Cada nivel agrega su grado por
el producto de tamaños inferiores, constante sobre todos los puntos. El obstáculo
es obtener una potencia de R en los dígitos en una fracción positiva de las escalas.
El contraejemplo homogéneo no da una cota superior para F.

## D · Camino nuevo hacia Q₀ por defectos de un multiplicador

**Lema D₀ y corte.** Sea p primo impar, S = −S ⊆ 𝔽_p^× el conjunto de conexiones,
a de orden impar l ≥ 3 y H = ⟨a⟩. Medir d = |S △ aS|. Para cada p y a, propongo
que el menor d que vuelve irregulares todas las copias multiplicativas xH, x ≠ 0, es
exactamente 4τ, con τ definido abajo. Corta un solo par p,a con un ejemplo por debajo
o una prueba de que la igualdad es imposible. Se permite trasladar aditivamente
cualquier xH regular para evitar v. El caso d = 0 ya está en
[B7](../../../documentos/objetivo_2026-11-13/B/INFORME.md).

En Q = 𝔽_p^×/(±H), de orden N = (p−1)/(2l), escribir [x] para la clase de x.
Definir T = {[h−1] : h ∈ H, h ≠ 1}, k = |T|. Sea τ la menor cantidad de
trasladados multiplicativos de T⁻¹ que cubren Q. En particular τ ≥ N/k.
Vale k ≤ (l−1)/2 porque h y h⁻¹ dan la misma clase.

### Ataque 1 · Probado, condición necesaria de cobertura

Llamar mala a una clase de Q donde S no es constante. Sus dos ciclos de longitud l
bajo multiplicación por a son disjuntos porque l es impar. Tienen el mismo patrón
por S = −S. Si la clase es mala hay al menos dos cambios por ciclo, de modo que
el número de clases malas es a lo sumo d/4.

Las diferencias no nulas entre puntos de xH tienen clases exactamente [x]T,
pues xh₂−xh₁ = xh₁(h₂/h₁−1). Si no tocan clases malas, multiplicar por a
preserva todas las adyacencias del inducido y actúa transitivamente. Por tanto,
si todas las copias son irregulares y U es el conjunto de clases malas, se cumple
Q = ⋃_{y ∈ U} yT⁻¹. Esto obliga a d ≥ 4τ.

**Probado, consecuencia para Q₀.** Si d < 4N/k, en particular si
d < 4(p−1)/(l(l−1)), entonces F(R−v) ≥ l para todo v.
Sirve a escala superlogarítmica cuando l/log p → ∞. No presupone que a preserve S.

### Ataque 2 · Probado, testigo en la igualdad

El intento más barato de refutar la garantía es elegir una cobertura mínima
y poner en S sólo un par ±s_y por cada clase y de esa cobertura.
Hay exactamente dos cambios en cada uno de sus dos ciclos. Luego d = 4τ.
Cada xH contiene al menos una arista, porque las diferencias en cada clase que toca
recorren toda esa clase al multiplicar ambos extremos por H e intercambiarlos.

Para contar cuántas aristas puede tener, agrupar sus pares no ordenados por
el cociente h de sus extremos, identificado con h⁻¹. Hay (l−1)/2 grupos.
Para cada representante h los pares son {xu,xuh}, u ∈ H, sin repeticiones
porque h² ≠ 1. Sus diferencias xu(h−1) son distintas incluso salvo signo
porque −1 ∉ H. En la clase correspondiente hay a lo sumo un par ±s_y elegido.
Queda a lo sumo una arista por grupo. Entre 1 y (l−1)/2 aristas hay algún
vértice aislado y algún vértice no aislado. Eso prueba la irregularidad de todas
las copias y la igualdad de D₀. No excluye otros regulares.

**Abierto D₁ y corte.** ¿Existe C absoluto tal que τ ≤ C N/k para todos los pares
p,a anteriores? Corta una familia con τk/N no acotado. El ensayo adverso es que
T se comporte como un conjunto disperso con pocas coincidencias entre trasladados.
El primer paso positivo es promediar sobre y. Si quedan b clases descubiertas,
algún yT⁻¹ cubre al menos bk/N. Tras ⌈(N/k) ln k⌉ pasos quedan a lo sumo
N exp(−ln k) = N/k clases, cubribles una a una. Así τ ≤ ⌈(N/k) ln k⌉ + N/k.
Para quitar el logaritmo buscaría agrupaciones de cocientes (h−1)/(h'−1)
que permitan cubrir el resto en bloques. D₁ mide la precisión del criterio,
sin garantizar órbitas más allá del umbral exacto.

## Prioridad para la ronda de papel

**Abierto · Orden propuesto por probabilidad de avance adicional.**

1. **B.** Verificar primero el corrimiento y atacar el caso simétrico Δ = Δᵀ.
   Ahí desaparece la orientación triangular que permite el testigo.
2. **A.** Intentar A₁ en el borde log b ≍ √log n permitiendo cruces regulares.
   El costo st ya está acotado para cruces constantes.
3. **D.** La cobertura da un objeto finito exacto. Buscar primero familias de T
   que teselen Q y comparar con el límite N/k.
4. **C.** Para homogéneos ya coinciden los órdenes del exponente.
   La potencia para regulares exige una idea adicional sobre los dígitos.

**Alcance de la búsqueda.** Contrasté [MAPA](../../../MAPA.md), el
[archivo de entierros](../../../historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md),
[OBJETIVO §§1–3](../../../documentos/objetivo_2026-11-13/OBJETIVO.md) y el filtro de B.
Busqué también multiplicadores, órbitas, simetrías aproximadas, coclases multiplicativas
y coberturas por trasladados en documentos e historia. Encontré el antecedente exacto
de simetría en B7. No encontré el umbral por defectos en esas fuentes.
La síntesis de Charroin §§2–3 (referencia local no versionada: `review/2026-12-14/charroin/SINTESIS_coordinadora.md`) usa probabilidades
condicionadas de aristas. Acá la aleatoriedad sólo establece existencia de testigos
en A y C. No se traslada ninguna ley de grafos por tipos a un grafo fijo.
Las cuentas son autocontenidas. Sin cómputo, sin censo y sin afirmación de prioridad externa.
