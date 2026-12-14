# A₁ · Grupos de filas parecidas · 14/12/2026
**Corte previo.** Para cada 0 < ε < 1 se piden c_ε > 0 y n_ε que funcionen para todo n ≥ n_ε.
En un grafo de n vértices hay q ≥ n^ε grupos disjuntos de b ≥ 2^√(log n) filas cada uno.
Cada fila difiere de su representante fuera del grupo en ≤ D ≤ q posiciones. Logaritmos en base 2.
**Prueba** si F ≥ c_ε log b · log n siempre. **Refutación** si para un ε fijo hay una sucesión admisible
con n → ∞ y F/(log b · log n) → 0. F es el mayor orden de un inducido regular.
**Parcial** si se exige otra hipótesis, se pierde un factor no acotado o sólo se descarta un método.
**Extracción st ≤ b/32 verificada.** Dos celdas independientes de un cruce discrepan con probabilidad
2p(1−p) ≥ min(p,1−p). Cambiar primero la fila y después la columna acota esa probabilidad por 2(u+w).
La cuenta propia de abajo retiene ≥ 7s/8 grupos con ≥ t/2 filas y cruces constantes.

Astra A · sesión 01a276d7-e564-7b53-ade7-7f7ca4e51551 · gpt-6.3-astra.
[Encargo](encargo-ola1-astra-A.md) · [Cruce](CRUCE.md) · [Definiciones](LLUVIA_astra.md).
Veredictos del autor en papel, sin revisión independiente acreditada.

## Control previo · Probado

Sean p la densidad del cruce, u y w las probabilidades de cambiar el bit de una celda
uniforme al reemplazar la fila o la columna por el respectivo representante.
En el camino (i,j) → (i′,j) → (i′,j′), con los cuatro índices independientes uniformes,
el primer salto cambia el bit con probabilidad ≤ 2u al pasar por el representante.
El segundo cuesta ≤ 2w. Esto prueba la desigualdad de la cabecera sin suponer independencia
entre saltos. En cada cruce marcar la minoría, desempatando de forma fija.
Al sumar b²(u+w) sobre pares no ordenados se cuenta cada discrepancia dirigida una vez.
Hay a lo sumo 2qbD marcas.

Para enteros 1 ≤ s ≤ q, 1 ≤ t ≤ b, elegir s grupos uniformes y en cada uno t filas uniformes
sin reposición, independientemente entre grupos. Si q = 1 no hay cruces.
Si q ≥ 2, la esperanza de marcas retenidas está acotada por

    2qbD · s(s−1)/(q(q−1)) · (t/b)² ≤ 2(st)²/b ≤ st/16,

usando D ≤ q, (s−1)/(q−1) ≤ s/q y st ≤ b/32. En una realización que no supere esa media,
borrar un extremo por marca. A lo sumo s/8 grupos pierden más de t/2 filas. Los demás sirven.

## Ronda 1 · Parcial declarado para A₁, probado para emparejamientos arbitrarios

**Probado.** Escribir L = log q. Llamar liviano al par de grupos cuya fracción minoritaria
es ≤ 1/(32L√b). Supongamos que en todo conjunto de ≥ √q grupos al menos la mitad de los
pares son livianos. Entonces F = Ω_ε(log b · log n). Bastan b ≥ 2^√(log n) y n grande.
En este paso ni siquiera se usa D.

Partir de los q grupos. En el conjunto activo de tamaño m ≥ √q hay un grupo incidente
a ≥ (m−1)/2 pares livianos. Anotarlo junto con el bit mayoritario más frecuente de esos
pares y seguir sólo con sus vecinos livianos de ese bit. Quedan ≥ (m−1)/4 ≥ m/8.
Hay al menos ⌊L/6⌋ pasos. Retener los grupos anotados con el mismo bit más frecuente.
Quedan r entre ⌊L/6⌋/2 y L. Cada cruce tiene ese bit por mayoría.

En estos r grupos hay ≤ r(r−1)b²/(64L√b) marcas. Tomar t = ⌊√b⌋ filas al azar por grupo.
La esperanza de marcas es ≤ r(r−1)t²/(64L√b) ≤ rt/64.
Borrando como arriba quedan ≥ r/2 grupos de ≥ t/2 filas. Ramsey diagonal
(R(h,h) ≤ 4^h por la recurrencia de vecinos y no vecinos) da en cada uno
h = ⌊log(t/2)/2⌋ filas homogéneas. Conservar el tipo interno mayoritario deja ≥ r/4 piezas.
El grado de la unión de u piezas es el grado interno común más el bit externo por (u−1)h.
Así F ≥ rh/4, como se quería pues L ≥ ε log n.

**Probado, familia sugerida.** Con un emparejamiento cualquiera por par, incluso parcial,
e inversiones según cualquier cociente, la fracción minoritaria es ≤ 1/b.
Como √b ≥ 32L eventualmente, todos los pares son livianos. En particular
q = 2^(m²), b = 2^(m+1), n = qb satisface el borde y no refuta A₁.
No se necesita que los representantes queden aislados ni que las permutaciones sean aleatorias.

**Seguir.** D ≤ q controla el promedio global, pero no el de cada conjunto de ≥ √q grupos.
El paso siguiente es localizar la concentración que corta la selección.

## Ronda 2 · Probado, concentración necesaria a dos escalas

Escribir B = log b y h = ⌊B/4⌋. En esta sección **amplío** la clase de pares livianos.
El umbral para la fracción minoritaria es ahora

    ρ = 1/(32 L h²).

**Probado.** Colorear cada par liviano por su bit mayoritario y llamar pesado al resto.
Si hay r ≤ L grupos con todos los pares livianos del mismo color, entonces F ≥ rh/4.
En cada grupo sacar sucesivamente piezas homogéneas de h filas mientras queden ≥ 4^h.
Cubren ≥ b/2 filas para n grande. Elegir independientemente una pieza uniforme por grupo.
Una fila queda elegida con probabilidad ≤ 2h/b. El número esperado de marcas entre piezas
es ≤ binom(r,2)ρb²(2h/b)² ≤ r/16. Borrar una pieza por marca y tomar el tipo interno
mayoritario. La misma fórmula de grados de la ronda 1 prueba la cota.
En particular la ronda 1 vale con el umbral ampliado, pues L ≤ B².

**Probado.** Sea 2 ≤ r ≤ L entero y supongamos F < rh/4. Para todo 0 < δ ≤ 1 fijo
y todo conjunto de ≥ q^δ grupos hay un subconjunto de ≥ q^(δ/2) en que la fracción de
pares livianos es menor que

    η = 4 · 2^(−δL/(4r)).

En efecto, si no, mientras haya ≥ q^(δ/2) grupos se puede anotar un grupo y un bit
conservando ≥ η(m−1)/2 ≥ ηm/4 grupos de los m activos, como en la ronda 1.
Hay margen para 2r pasos porque q^δ(η/4)^(2r) = q^(δ/2).
Un bit repetido r veces contradice la cota para F. La conclusión interesa cuando η < 1.

**Probado.** En toda sucesión que refute A₁, con r = ⌊4F/h⌋+1 = o(L),
η → 0. Para cualquier δ fijo en (0,1), se puede entonces particionar salvo < q^δ grupos
en partes de tamaño ⌈q^(δ/2)⌉ con fracción pesada > 1−η. Basta repetir la conclusión
anterior y recortar al tamaño indicado por promedio. En cada parte hay además una clique
pesada de tamaño ≥ 1/(η+q^(−δ/2)), por el orden aleatorio aplicado a los pares livianos
(cada grupo anterior a sus vecinos, y Cauchy sobre los grados más uno).
Si F ≤ K log n, entonces r = O_{K,ε}(L/B), luego hay cliques pesadas de tamaño
2^Ω_{K,ε,δ}(B) o mayor. La existencia de r ≥ 2 se sigue ya de Ramsey en un grupo.

En cambio, en el total de q grupos la fracción pesada es ≤ 2qbD/(ρb² binom(q,2))
≤ 8/(ρb) = O(Lh²/b). Así, una refutación fuerza concentración casi completa en
partes grandes, repetida hasta agotar casi todos los grupos, pese a la escasez global.

**Girar.** La densidad entre partes no controla cada cruce. Voy a probar el alcance
de sustituir los cruces constantes por regulares dentro de esta concentración.

## Ronda 3 · Refutado con testigo el método de un bit exterior

**Corte del método.** Fijar cualquier c > 0. Pedir Ω(log q) grupos, cada uno con
≥ c log b filas, y un bit común a todos los cruces salvo un emparejamiento por par.
Esto permite un vecino por fila o su complemento, incluso excepciones parciales.
Pregunto también por cruces regulares de grado libre con igual número de filas t ≥ c log b
por grupo y **el mismo bit mayoritario** (se permiten empates).
El corte es o(log q) grupos, no una cota sobre F.

**Refutado con testigo en ambas variantes.** Tomar L = m², B = m+1, q = 2^L, b = 2^B,
n = qb y ε = 1/2 para m grande. B² ≥ log n. Partir los q grupos en b bloques
de q/b grupos. Cada bloque tiene q vértices. Entre bloques usar un grafo J sobre b
índices, con cruces completos o vacíos según J y sin homogéneo de orden 4B.
Existe porque b^(4B) · 2^(1−binom(4B,2)) < 1 para m grande al elegir bits justos
independientes. Dentro de cada bloque sortear todas las aristas de manera independiente
y justa. Cualquier representante sirve pues las discrepancias se limitan al bloque,
de modo que D ≤ q. En ambas variantes se ocupan menos de 4B bloques por el bit común.

1. **Emparejamientos.** Recortar cada selección a t = ⌈cB⌉ filas por grupo.
   La condición se conserva. En un cruce, para un bit prefijado, la probabilidad
   es ≤ (t+1)^t 2^(−t²) ≤ 2^(−t²/2) al contar por fila. Para s grupos en un bloque,
   sumar sobre bloques, bit y elecciones da como cota de probabilidad

       2^(1+B+s(L+tB)−binom(s,2)t²/2).

   Como (L+tB)/t² ≤ c^(−2)+c^(−1), basta un entero fijo s > 5+4(c^(−2)+c^(−1))
   para que tienda a cero. Quedan O_c(B) grupos en total.

2. **Grados libres.** Acá no se recorta. Para cada t entre ⌈cB⌉ y b la probabilidad
   de igualdad de todas las sumas de fila es ≤ (2/√t)^(t−1) ≤ 2^(−t log t/4)
   para t grande. En efecto, condicionar la primera fila fija el valor para las demás.
   La masa binomial máxima para t = 2u es ∏_{i=1}^u (1−1/(2i)) ≤ 1/√(u+1)
   por suma armónica, y para 2u+1 no aumenta. Los cruces son independientes
   para una selección fija. Sumando sobre todos los t y bloques, la probabilidad
   de que alguno admita s grupos queda acotada por

       2^(2B + max_t [s(L+tB)−binom(s,2)t log t/4]).

   Como (L+tB)/(t log t) ≤ 2(1+1/c)B/log B para m grande, tomar
   s = ⌈32(1+1/c)B/log B⌉+1 hace que tienda a cero. Quedan O_c(B²/log B) = o(L)
   grupos. El cálculo sólo usó regularidad por filas dentro del bloque.

Por unión hay una realización simultánea para cada m grande, por ejemplo la primera
lexicográfica que cumple ambas cotas. Con t ≍ B aun la segunda construcción da o(BL).
El testigo no excluye que varíe el color mayoritario entre pares según un cociente regular.

**Probado, el testigo satisface A₁.** Dentro de cada bloque de q vértices tomar
⌊L/2⌋ vértices homogéneos. Tras fijar el tipo mayoritario, Ramsey en J restringido a
≥ b/2 bloques da ≥ ⌊(B−1)/2⌋ bloques homogéneos. La unión es regular por la fórmula
de la ronda 1. Se aprovechó que el cruce entre bloques enteros es constante.

**Cortar A₁ · Parcial declarado.** Queda abierta la desigualdad general. Falta ensamblar
las partes de la ronda 2 cuando el bit entre ellas depende de los grupos y quedan pares
pesados dispersos entre partes. La uniformidad entre bloques del testigo no se deduce
de D ≤ q. Paso a [D₁](RAMA_D1.md).

### Ruta de ensamblaje indicada por la crítica · Probado el paso condicional

Si las piezas tienen h filas y grado interno común g, y cada cruce es constante,
sea J el cociente de sus bits. Un inducido d-regular de J de orden u da hu vértices
de grado g+hd. Por tanto F ≥ h·F(J), aunque J no sea homogéneo.
Incluso si el grado por fila en cada cruce ij es α+β Jᵢⱼ para los mismos α,β
en ambos sentidos y todos los pares, el grado final es g+α(u−1)+βd.

**Abierto.** En [B₂ §3.1](RAMA_B2_refutacion.md) agrupar por el patrón de conflictos
antes de aplicar Ramsey permite borrar un solo patrón por pieza. En A₁, eliminar
los pares pesados todavía deja dos bits livianos. Falta controlar F del cociente
después de limpiar las marcas y uniformar los grados internos.
La coordinadora revisó las rondas 1 y 2 sin detectar errores. Se mantiene el parcial.
