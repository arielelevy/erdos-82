# F₀ · Ensamblaje de A₁ con B₂ · 14/12/2026
**Corte previo.** Mantengo las hipótesis y los cuantificadores de [A₁](RAMA_A1.md).
Escribo L = log₂ q, B = log₂ b, h = ⌊B/4⌋, de modo que L ≤ B².
Pesado significa fracción minoritaria > ρ = 1/(32Lh²). Los otros dos colores son los bits livianos.
**Prueba de A₁** si F ≥ c_ε BL para todo n grande. **Refutación** sólo con F/(BL) → 0
para un ε fijo en una familia admisible. **Parcial** si hace falta otra hipótesis o hay pérdida.
**Corte del método.** Para la vía de piezas de h filas, basta un cociente de bits J
con F(J) ≥ c_ε L tras limpiar los cruces y uniformar los grados internos.
Descartar una regla de extracción o reducirla a otro problema se etiqueta por separado.
[Encargo](encargo-ola2-astra-A-F.md) · [B₂ §3](RAMA_B2_refutacion.md).
Astra A · sesión 01a276d7-e564-7b53-ade7-7f7ca4e51551 · gpt-6.3-astra. Sólo papel, sin acreditación.

## Ronda 1 · Probado, el patrón vacío alcanza en la escala global

**Probado, tolerancia.** Sea μ el doble del número de pares pesados dividido por q².
Sean r,t enteros positivos con rt ≤ q/8 y 27^t ≤ q/4.
Si μrt ≤ 1/16, se obtienen r bloques de t grupos, cada uno monocromático para
los tres colores, sin un solo par pesado entre bloques. La misma afirmación vale
dentro de un subconjunto reemplazando q y μ por sus valores locales.

En efecto, retener los ≥ q/2 grupos con grado pesado ≤ 2μq. Tras elegir algunos
bloques, sea S su unión. Descartar S y todo x cuyo patrón de conflictos con S
sea no vacío cuesta ≤ rt+2μqrt ≤ q/4. En la clase del patrón vacío quedan ≥ q/4.
Con 27^t candidatos, elegir un pivote y conservar sus vecinos del color más frecuente
permite 3t pasos, porque de 3^j quedan ≥ 3^(j−1) para j ≥ 1.
De los pivotes, t anotaron el mismo color y sirven. Esto itera sin borrados.

**Probado, variante con borrado.** Si μr ≤ 1/64, rt ≤ q/8 y
(8er)^(t/8) 27^t ≤ q/8, alcanza la tolerancia mayor de B₂.
Sobre los mismos candidatos, la suma de tamaños de patrón es ≤ 2μqrt ≤ qt/32.
Quedan ≥ q/8 candidatos con patrón de tamaño ≤ t/8. Hay ≤ (8er)^(t/8)
patrones posibles al acotar Σ_{j≤t/8} binom(rt,j) por (8r)^(t/8)(1+1/(8r))^(rt).
Elegir t del mismo patrón por Ramsey tricolor y marcar ese patrón hacia atrás.
Sin reutilizar grupos, al final se borran ≤ rt/8 grupos. Quedan ≥ 3r/4 bloques
de ≥ t/2 grupos con cruces livianos entre bloques. Ninguna tolerancia permite
aplicar esta garantía dentro de una parte con μ → 1.

**Probado, dicotomía global.** Tomar t = ⌊L/16⌋ y
r = ⌊min(√q,√b)⌋. Por [A₁, ronda 2](RAMA_A1.md), μ ≤ 8/(ρb).
Así μrt = O(L²h²/√b) = o(1) y se cumplen los otros dos requisitos del patrón vacío.
Si aparece siquiera un bloque de color liviano, A₁ da F ≥ th/4 = Ω(BL).
Si no, quedan r = 2^Ω_ε(B) bloques pesados, todos con cruces livianos entre bloques.

**Abierto.** Las entradas entre bloques sobrevivientes en B₂ son todas cero.
Acá cada entrada puede ser un bit distinto. Quedan matrices de t por t bits, no un bit
por par de bloques. Los bloques pesados tampoco tienen un grado interno común.

**Seguir.** Determino qué implicaría resolverlo por un cociente sólo de grupos
sin pares pesados y qué información pierde ese paso.

## Ronda 2 · Probado, equivalencia para la extracción sin pares pesados

**Probado.** Las siguientes afirmaciones son equivalentes.

1. Para cada ε fijo y toda instancia de A₁ suficientemente grande, se pueden elegir
   grupos sin pares pesados, una pieza homogénea de h filas por grupo del mismo tipo,
   y cruces constantes entre las piezas, con F(J) ≥ c_ε L en su cociente J.
2. Para todo grafo X de orden b suficientemente grande, F(X) ≥ c (log₂ b)²
   con c > 0 absoluto.

Esto sigue siendo cierto si en 1 sólo se exige el caso concentrado que deja la ronda 1
cuando ninguna selección tricolor puede producir t grupos de un mismo bit liviano.

**Prueba de 2 ⇒ 1.** En cada grupo empaquetar piezas homogéneas disjuntas de h filas
hasta cubrir ≥ b/2 filas como en A₁. Elegir una uniforme en cada grupo independientemente.
Declarar en conflicto todo par pesado y todo par con alguna marca entre piezas,
donde una marca es una entrada distinta del bit mayoritario del cruce original.
Una marca queda elegida con probabilidad ≤ 4h²/b². Hay ≤ 2qbD marcas, luego en
alguna realización el doble del número de conflictos dividido por q² es

    ν ≤ μ + 16h²/b = O(Lh²/b).

El orden aleatorio de los grupos da ≥ q/(1+νq) grupos sin conflictos conservando
cada grupo anterior a todos sus vecinos y aplicando Cauchy. Fijar el tipo mayoritario
deja al menos la mitad. El logaritmo del número que queda es Ω_ε(B) porque
L ≥ εB, L ≤ B² y h ≤ B. Todos los cruces son constantes. Por 2,
F(J) = Ω_ε(B²) = Ω_ε(L), y F ≥ h F(J).

**Prueba de 1 ⇒ 2.** Dado cualquier X de orden b, poner

    q = b ⌊2^(B²−2B)⌋,    n = qb,    ε = 1/2.

Entonces log₂ n ≤ B², L ∼ B² y q ≥ √n. Formar b partes indexadas por X,
cada una de q/b grupos de b filas, o sea q vértices. Entre partes usar el bit de X.
Dentro de cada parte distinguir ⌊b/2⌋ filas de cada grupo y, entre grupos, conectar
sólo las parejas de filas ambas distinguidas. Dejar vacíos los interiores de los grupos.
Toda discrepancia está en la misma parte, así D ≤ q. Todo par de grupos dentro
de una parte es pesado por tener densidad tendiente a 1/4.

Para asegurar el caso concentrado sin salida liviana, si X ya tiene t = ⌊L/16⌋
vértices homogéneos se obtiene 2 directamente. En caso contrario no hay t grupos
homogéneos livianos, pues una selección sin pares pesados usa a lo sumo un grupo
por parte. Su cociente de bits es siempre un inducido de X. Por 1,
F(X) ≥ F(J) ≥ c_{1/2} L = Ω(B²).

**Alcance.** La afirmación 2 implicaría #82. La equivalencia se refiere al método
con prohibición de pares pesados, no a A₁. En el ejemplo los grupos individuales
ya son independientes de orden b. El ejemplo no acota F del grafo construido.

**Girar.** Para aprovechar las partes grandes hay que permitir varios grupos de
una misma parte. Paso a las filas, conservando información sobre los bits exteriores.

## Ronda 3 · Probado, ensamblaje con pocos patrones por cruce en el borde

**Probado.** Fijar 0 < a < 1. Considerar m partes disjuntas de igual tamaño ≥ q^a
grupos cada una, que cubran al menos q/2 grupos. Se permite cualquier estructura
interna, incluso todos los pares pesados. Para un par de partes mirar la matriz de
tres colores entre sus grupos. Llamarlo complejo si **en ambas orientaciones**
hay más de 2^u filas distintas, con u ≥ 0. Poner

    s = ⌊min(B/32, √(aL)/8, aL/(16(u+2)))⌋,      M = 4^s.

Si s → ∞, m ≥ M y la fracción de pares complejos es ≤ 2^(−5s), entonces

    F ≥ c_a s L.

En particular si B ≍ √L y u = O(B), entonces s ≍ B y se obtiene A₁ en esa clase.
Las constantes dependen de a y de las constantes implícitas. Los patrones pueden
cambiar de una parte a otra. No se supone una partición común que sirva en todos
los cruces. Cuento el color pesado como tercer símbolo, sin pedir que el bit
mayoritario tenga sentido dentro de él.

### 3.1 Probado · anclas y clases de patrones

Muestrear M partes distintas uniformemente. Elegir dentro de cada una un grupo
al azar, su ancla, independientemente. La probabilidad de algún par complejo es
≤ M² 2^(−5s) = o(1). La probabilidad de algún par pesado de anclas es ≤ 8M²μ.
En efecto, el número de parejas ordenadas de grupos en partes distintas es
≥ (q/2)²(1−1/m) ≥ q²/8, y hay ≤ μq² parejas pesadas ordenadas.
Como 4s ≤ B/8 y μ = O(Lh²/b), el costo también es o(1).

En cada par no complejo fijar antes de elegir anclas una orientación i → j
con ≤ 2^u filas distintas desde i. Para todo conjunto I de s partes sin par complejo,
y cada i en I, clasificar los grupos de i por su patrón con I sin i.

- Hacia cada j con i → j registrar la fila tricolor completa sobre j.
- Hacia cada j con j → i registrar sólo el color frente al ancla de j.

Hay a lo sumo 2^((u+2)s) patrones en i. Condicionando las partes y todas las anclas
salvo la de i, las clases están fijas. La probabilidad de que el ancla de i caiga en
una clase de menos de q^(a/2) grupos es ≤ 2^((u+2)s−aL/2). Sumando sobre I e i
la probabilidad de cualquier falla queda acotada por

    s · 2^(2s²+(u+2)s−aL/2) = o(1).

Se usaron 2s² ≤ aL/32 y (u+2)s ≤ aL/16. La unión se hace antes de condicionar
al éxito de los otros eventos. Así la elección posterior de I por Ramsey es válida.

Fijar una realización sin fallas. Los M grupos ancla tienen cruces livianos,
luego existe un I de s anclas de un mismo bit por Ramsey diagonal.
Retener en cada parte i de I la clase de su ancla para ese I.
Para i → j, un grupo x retenido en i tiene la misma fila que su ancla frente a j.
Un grupo y retenido en j tiene el mismo color que su ancla frente al ancla de i.
Por ambos pasos, el par x,y tiene el color de las dos anclas. En particular
todos los pares entre clases son livianos y del mismo bit.

### 3.2 Probado · limpieza a escala de las filas

Sea V_i la unión de los vértices de todos los grupos de esa clase, de orden v_i ≥ b q^(a/2).
Entre V_i y V_j hay ≤ ρv_i v_j marcas. Dentro de V_i empaquetar piezas homogéneas
disjuntas de g = ⌊aL/8⌋ vértices mientras queden ≥ 4^g. Como 4^g ≤ q^(a/4),
se cubre al menos la mitad de V_i. Acá sí se permite mezclar grupos pesados.

Elegir independientemente una pieza uniforme por parte. Cada vértice sale con
probabilidad ≤ 2g/v_i, luego el número esperado de marcas entre piezas es

    ≤ 4 binom(s,2) ρg² ≤ 2s²ρg² ≤ sg/8,

por s ≤ B/32, g ≤ L y h ≥ B/5 para B grande. Fijar una elección con esa cota.
Borrar un extremo por marca. Al menos 3s/4 piezas conservan ≥ g/2 vértices.
Recortarlas a ⌈g/2⌉ y conservar el tipo interno mayoritario deja ≥ 3s/8 piezas.
Su cociente J es homogéneo, de modo que F ≥ ⌈g/2⌉ F(J) ≥ 3sg/16.
Más generalmente, la limpieza funciona igual para cualquier I con bits constantes
por par de clases y da el producto con el cociente de las piezas sobrevivientes.

### 3.3 Parcial declarado · qué exige ahora un contraejemplo

En el borde B ≍ √L, aplicar el resultado a las partes de [A₁, ronda 2](RAMA_A1.md)
para δ = 1/2. Tienen tamaño ⌈q^(1/4)⌉, cubren al menos q/2 grupos y hay más de M.
Con a = 1/4, para cada C fijo positivo y u = CB, una sucesión con F/(BL) → 0
debe tener eventualmente **más de 2^(−5s)** de sus pares de partes complejos.
Esto vale para cada partición de esos tamaños. En esos pares hay más de b^C patrones
de tres colores desde ambos lados. La misma necesidad vale si F ≤ K log n
para K fijo, porque fuera del borde la extracción de A₁ ya da F = Ω_ε(B²).

**Refutado con testigo, inferir pocos patrones en una partición dada sólo de D ≤ q.**
Tomar q = 2^(4j²), b = 2^(2j+1), n = qb y partes de q^(1/4) grupos numerados
en cada parte del mismo modo. Dentro de cada parte usar los cruces pesados de
la ronda 2. Entre partes poner cruces completos si coinciden los números de grupo
y vacíos si no. Entonces D ≤ b q^(1/4) ≤ q para j grande. Cada matriz exterior es
la identidad en los bits livianos y tiene q^(1/4) filas distintas en ambos sentidos,
más de b^C para todo C fijo y j grande. Esto no excluye recortar las partes
o elegir otra partición. Los grupos son independientes y el ejemplo satisface A₁.

**Cortar F₀ en parcial.** El patrón de conflictos funciona globalmente. El paso
por filas permite partes pesadas y variación de bits, con el límite cuantificado
arriba. Queda abierto ensamblar cuando hay muchos pares complejos en ambas
direcciones para toda partición admisible. No se refutó A₁.
