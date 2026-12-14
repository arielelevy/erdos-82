# Revisión independiente de B₂ débil y E₁ · 14/12/2026

Sesión 01a276d7, gpt-6.3-astra. Autora revisada 01a276d8. [Encargo](encargo-gate-astra-A.md).
Sólo papel. Al investigar F₀ ya había leído B₂ §3 y el cruce de la ola anterior.
Esta revisión no es ciega. Primero fijo los blancos desde las definiciones y las hipótesis.
Reconstruyo con otra cuenta antes de contrastar las demostraciones. No intervine en su autoría.

## 1. Blancos reconstruidos antes del contraste

**B₂.** En un grafo simple de n índices, reemplazar en el cruce entre dos copias la matriz
base J−Id−A por una binaria simétrica B. Llamar Δ a la diferencia y h al número de entradas
no nulas, contando dos veces cada par fuera de la diagonal. Excluir el índice de v.
La diagonal restante es binaria. Elegir la fibra mayor, de N ≥ (n−1)/2 índices, y poner
ρ = min(1,max(1/N,h/N²)). Busco una submatriz principal en esa fibra en que la suma
firmada por fila, incluida la diagonal, sea independiente de la fila. Su orden debe ser
al menos ln N/(16384ρ ln(e/ρ)) desde cierto N absoluto. Hay que justificar por qué da
el doble de vértices en un regular que evita v y qué impone a h si F(R_B−v) ≤ K ln n.

**E₁.** En una unión W de módulos disjuntos de una plantilla G′, escribir N = |W| y b,B
para los extremos de sus tamaños. En G registrar únicamente los h_W pares no ordenados
entre módulos de W cuyo bit difiere de G′. Poner ρ = 2h_W/N² y

    r = ⌊min(N/(8B), 1/√ρ)⌋,

con segundo argumento infinito para ρ = 0. Si b, N/B tienden a infinito y ρ tiende a cero,
busco un regular en G[W] de orden ≥ c ln b ln r con c absoluto. Debo deducir la separación
en distancia para masa lineal de módulos de tamaños entre n^δ y n^(1−δ), δ fijo positivo,
y distinguir el caso en que el máximo sólo es o(n). En ambos blancos F mide orden inducido.

## 2. Reconstrucción propia

**Cuenta común.** Sea S la lista de vértices ya elegidos, de longitud ≤ rt, incluidos
los reservados para borrar. Si cada candidato tiene a lo sumo λt conflictos con S,
sus patrones se codifican como multiconjuntos de k = ⌊λt⌋ símbolos entre |S|+1:
anotar cada conflicto y completar con ceros. Para k = 0 sólo hay un patrón.
Para k > 0 el número de códigos es a lo sumo

    binom(rt+k,k) ≤ (e(rt+k)/k)^k ≤ exp(λt ln(e(1+r/λ))).

La primera desigualdad sale de k! ≥ (k/e)^k por integración de ln x, la segunda
de la monotonía en x > 0 de x ln(e(1+rt/x)). No se requiere independencia.
Si se agrega un bloque de candidatos del mismo patrón, basta marcar los índices del
patrón en S. Tras todos los pasos, borrar su unión cuesta ≤ λrt y deja cada par
interbloque sin conflicto. Contar sólo el número de conflictos por candidato no bastaría.

### 2.1 B₂ con otros redondeos

En la fibra diagonal, el grafo de conflictos (aristas donde Δ fuera de la diagonal
no es cero) tiene suma de grados ≤ ρN², también al truncar ρ en 1. Retener U de
grado ≤ 2ρN, con |U| ≥ N/2. Usar

    r = ⌈1/(128ρ)⌉,    t = ⌈ln N/(10 ln(e/ρ))⌉.

Para N ≥ 1024, 27^t ≤ 27 N^(ln(27)/10) ≤ N/2, suficiente cuando r = 1.
Ramsey tricolor aquí se verifica por pivotes: con 3^j vértices, uno tiene al menos
3^(j−1) vecinos del mismo color por redondeo de (3^j−1)/3, para j ≥ 1.
Desde 27^t se hacen 3t pasos y al menos t pivotes anotan el mismo color.
Todo par de éstos tiene el color anotado por el más temprano.

Si r ≥ 2, r ≤ 1/(64ρ). Como ρ ln(e/ρ) crece en (0,1] y ρ ≥ 1/N,
rt ≤ N/64 + N/640 < N/8. Usar siempre S ⊆ U. La suma sobre U sin S
de los tamaños de patrón es ≤ 2ρNrt ≤ Nt/32 por incidencia desde S.
Tras excluir a quienes superan t/8 quedan ≥ N/8 candidatos. Para t < 8 sólo queda
el patrón vacío. Para t ≥ 8, 1+8r ≤ 1/ρ y t ≤ (8/7)ln N/(10 ln(e/ρ)).
La cuenta común con λ = 1/8 da ≤ N^(1/70) códigos y basta una clase de ≥ 27^t.
Para evitar ajustar umbrales, N ≥ 2^20 basta uniformemente, pues
N^(1−1/70)/8 ≥ 27 N^(ln(27)/10). Elegir t homogéneos de esa clase y repetir.

Al menos 3r/4 bloques conservan ≥ ⌈t/2⌉ índices. Al menos r/4 coinciden
en color σ ∈ {−1,0,1}, tomando σ = 0 si t = 1. Igualar tamaños a u = ⌈t/2⌉.
Todas las filas suman d+σ(u−1) con d la diagonal común. Se logra

    M ≥ rt/8 ≥ ln N/(10240ρ ln(e/ρ)).

**Dos copias.** Para I así obtenido y ambos ejemplares de cada índice de I,
en la primera copia el grado es |I|−1 más la suma de fila de Δ[I,I].
En la segunda se añade la suma de columna al mismo |I|−1. La base cancela exactamente
el grado interno y la diagonal del cruce enlaza vértices diferentes. La simetría
iguala las dos correcciones. Por tanto F(R_B−v) ≥ 2M. Los márgenes prescritos hacen
regular al grafo total, pero no se usaron para el inducido. Véase
[FILTRO_2 §3.2](../../../documentos/objetivo_2026-11-13/B/FILTRO_2.md).

Para K > 0 fijo, ln N ≥ (ln n)/2 eventualmente. Si F(R_B−v) ≤ K ln n,
entonces ρ ln(e/ρ) ≥ 1/(10240K) con nuestra cuenta. El miembro izquierdo tiende
a cero en cero. Por tanto ρ queda separado de cero en toda instancia posible
y para n grande el piso 1/N no interviene. Así h ≥ c_K n².

### 2.2 E₁ por promedio dentro de un módulo

El grafo de conflictos registra sólo ediciones entre módulos de W. Su suma de grados
es ρN². Retener U de grado ≤ 4ρN, con |U| ≥ 3N/4, incluido ρ = 0.
Usar el r del blanco y t = ⌊(log₂ b)/4⌋. Al comenzar un paso, excluir de U
todos los módulos ya usados cuesta ≤ rB ≤ N/8. Quedan ≥ 5N/8 candidatos.
Como S ⊆ U, la incidencia desde S es ≤ 4ρNrt. Si ρ > 0,
descartar patrones de tamaño superior a λt, con λ = 32√ρ, cuesta ≤ N/8.
Si ρ = 0 no se descarta nada y se toma λ = 0.

Dentro de algún módulo nuevo queda al menos la mitad de sus vértices por promedio
ponderado por tamaños. En ese módulo hay ≤ exp(λt ln(e(1+r/λ))) patrones para λ > 0.
Como r ≤ 1/√ρ, el coeficiente del exponente es ≤ 32√ρ ln(e(1+1/(32ρ))) → 0.
Para ρ suficientemente chico vale λ ≤ 1/8 y hay ≤ 2^t patrones, también para ρ = 0.
Una clase tiene ≥ b/(2·2^t) ≥ 4^t para t ≥ 1. Allí elegir t vértices homogéneos
en G por Ramsey diagonal: separar vecinos y no vecinos da por inducción
R(t,t) ≤ binom(2t−2,t−1) ≤ 4^t. No se usó el interior de G′.

Tras los borrados quedan ≥ 3r/4 bloques con ≥ ⌈t/2⌉ vértices. Retener ≥ 3r/8
del mismo tipo y recortar cada uno a u = ⌈t/2⌉. En G′ dos módulos disjuntos
tienen cruce constante: fijar un extremo permite variar el otro y viceversa.
Los pares sobrevivientes entre bloques conservan ese bit en G. Ramsey en el cociente
da w = ⌊log₄(3r/8)⌋ bloques homogéneos. La unión tiene grado

    d_interno + ξu(w−1),   d_interno ∈ {0,u−1},   ξ ∈ {0,1},

con los dos parámetros comunes. Como b,r → ∞, uw ≥ c ln b ln r uniformemente.
Por ejemplo, para b,r ≥ 256 se tiene u ≥ (log₂ b)/16 y w ≥ (log₂ r)/4.

Si N ≥ αn, b ≥ n^δ y B ≤ n^(1−δ), con α,δ fijos positivos, entonces
ln r ≥ min(δ ln n, (ln(1/ρ))/2) − O_α(1) y ρ ≤ 2h/(αn)².
Con h = o(n²) resulta F(G)/ln n → ∞. B = o(n) basta para ln r → ∞
aunque se pierde la tasa polinómica de N/B. Para K fijo, si F(G) ≤ K ln n
a lo largo de una familia así, h_W/N² no puede tender a cero en ninguna subsucesión.
La cota usa sólo pares externos, incluso si se reescriben **todos** los interiores.

## 3. Contraste con los originales

### [B₂ débil, §3](RAMA_B2_refutacion.md) · Correcto

- Con los pisos de la autora, r = 1 sólo necesita Ramsey. Para r ≥ 2,
  rt ≤ N/64 + N/512 por ρ ≥ 1/N y ρ ln(e/ρ) ≥ (1+ln N)/N.
  Elegir siempre en U garantiza S ⊆ U aun con marcas pendientes. La incidencia
  desde S cuesta ≤ Nt/32, quedan ≥ N/2−N/8−N/4 = N/8 candidatos.
- Si t ≥ 2, z = 1/(8r) da z^j ≥ z^(t/8) en cada término. El logaritmo del
  conteo es ≤ (t/8) ln(8er) ≤ (ln N)/64. Si t = 1 el único patrón es vacío.
  Para N ≥ 2^20, N^(63/64)/8 ≥ 27 N^(ln(27)/8) ≥ 27^t.
  El mismo umbral cubre r = 1. Es uniforme incluso si ρ depende de N.
- Cada marca apunta a un índice anterior. La simetría elimina las dos entradas.
  Se puede perder hasta rt/8 índices, nunca más de r/4 bloques con pérdida > t/2.
  El perfil común del §2.1 da rt/8, y 128·16·8 = 16384. Con h = 0
  la fibra entera sirve. Para ρ = 1 se usa el caso r = 1.
- El cálculo de dos copias del §2.1 coincide con el modelo, incluida la exclusión
  del índice en ambos lados. No requiere conexión del soporte. No verifica B-ES
  fuerte, el caso asimétrico ni la transferencia de colas.

### [E₁, §§2.1–2.2](RAMA_E.md) · Correcto

- En la prueba original se usa el umbral 2ρN, distinto del 4ρN del §2.2 de este
  informe. S ⊆ U y los módulos no se repiten. Quedan ≥ N/2−N/8−N/4 = N/8
  candidatos con patrón de tamaño ≤ 8ρrt. Alguno de los ≤ N/b módulos contiene
  ≥ b/8 de ellos. Con ρ = 0 el argumento prescinde de dividir por ρ.
- Para 0 < 8ρ < 1, ponderar por (8ρ)^j da logaritmo del conteo ≤
  8√ρ ln(e/(8ρ)) t = o(t). En particular, eventualmente hay ≤ 2^t patrones.
  Si b ≥ 4096, b/(8·2^t) ≥ √b ≥ 4^t. La última desigualdad lleva el sentido
  correcto con el piso. El tamaño de clase alcanza para Ramsey en G.
- El costo relativo de borrar es ≤ 8ρr ≤ 8√ρ, eventualmente ≤ 1/8. Tras el recorte,
  para cualquier inducido d-regular del cociente restringido a los módulos J que
  quedaron, el grado de la unión es d_interno + ud. Así F(G[W]) ≥ u F(Q[J]),
  con |J| ≥ 3r/8. Esto recupera también la desigualdad intermedia más fuerte
  del original. El óptimo se elige **después** de recortar.
- Los umbrales son sobre b, N/B y ρ. Por ejemplo bastan b,r ≥ 2^12 y ρ ≤ 2^(−20)
  en la cuenta original: 8√ρ ln(e/(8ρ)) ≤ (1+17 ln 2)/128 < ln 2
  por monotonía en ese intervalo. No se exige una velocidad común de convergencia
  que permita un N inicial universal para todas las sucesiones.
- Con el tope n^(1−δ) la separación es uniforme para K, δ, α fijos.
  Con sólo B = o(n) y masa lineal sigue la consecuencia superlogarítmica, sin
  reemplazar ln(N/B) por δ ln n. Para cada partición, la mejor plantilla en W
  copia los interiores de G y elige un bit mayoritario por cruce. La cota sobre
  errores externos vale igualmente si fuera de W se cambian otros pares.
  E₀ sin reparto de masa y la prioridad bibliográfica quedan fuera de la revisión.

## 4. Intentos de refutación en papel

Estos ejemplos rompen versiones con alguna hipótesis omitida. Ninguno contradice
los dos resultados revisados.

| Paso probado | Control pequeño |
|---|---|
| Incidencia desde S | En la estrella de seis vértices con ρ = 10/36, tomar S sólo con el centro daría 5 incidencias desde las hojas, más que 2ρN = 10/3. El centro no pertenece a U. |
| Patrón común | Ocho candidatos emparejados uno a uno con ocho índices viejos tienen tamaño de patrón 1 = t/8 para t = 8. Su unión borraría ocho índices. Son ocho clases, no una. Si todos apuntan al primero sólo se borra uno. |
| Borrado diferido | Con tres bloques A,B,C, si B marca un vértice de A y C lo vuelve a marcar, la unión cobra uno. Si C marca también un vértice de B se borran dos. Ninguna arista conflictiva puede quedar por reutilización, porque S conserva ambos bloques. |
| Ramsey y pisos | En un triángulo con tres colores distintos no se puede pedir un triángulo homogéneo. El argumento exige 27³ candidatos. Para t = 7 el patrón permitido en B₂ sigue vacío. Para b = 17, t = 1 en E₁ y 4 < √17. |
| Color, tamaño y grado | Dos bloques de tamaño dos con cruce vacío, uno completo y otro vacío, dan grados 1 y 0. Dos cliques disjuntas de tamaños 2 y 3 tampoco se ensamblan. Con tamaños y tipo iguales el grado interno coincide. |
| Diagonal | Con G vacío sobre dos índices, Δ diagonal (1,0) da sumas externas a la diagonal iguales pero grados 2 y 1 en las parejas. Se evita el error fijando la diagonal. Aquí no se exigen márgenes. |
| Simetría aun con márgenes | Tomar G con única arista 23, v en Y de índice 3 y Δ de filas (1,−1,0), (0,0,0), (−1,1,0). B es binaria y los márgenes de Δ son cero. En I = {1,2} las filas suman 0 y las columnas 1,−1. Los grados son 1,1 en X y 2,0 en Y. |
| Ediciones internas | Dos módulos vacíos de dos vértices unidos por cruce completo forman un ciclo de cuatro. Agregar la arista de un módulo rompe el regular total sin cambiar h_W = 0. Elegir en G y uniformar tipo evita heredar el grado viejo. |
| Cociente posterior | El camino de tres vértices tiene un inducido regular de dos en sus extremos. Si se descarta un extremo ya no sirve ese óptimo, aunque las dos restantes formen otro regular. |
| Escalas | Un único módulo de tamaño N con ρ = 0 da r = 0. Módulos unitarios dan t = 0. Ninguno satisface simultáneamente b → ∞ y B = o(N). |

## 5. Dictamen

**B₂ débil, correcto. E₁, correcto.** Cero hallazgos bloqueantes, graves o menores.
No hace falta modificar los enunciados revisados. Es una revisión individual de otra
sesión del mismo modelo. No resuelve #82.
