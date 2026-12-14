# Revisión de (P) · 14/12/2026

Sesión 01a276d7, gpt-6.3-astra. Autora de [E](RAMA_E.md) 01a276d8.
Revisión individual en papel. Primero fijo el enunciado y reconstruyo desde el árbol
y [E₁ ya revisado](GATE_B2_E1.md). Después contrasto la prueba y las fuentes.

## 1. Enunciado desde las definiciones

Un módulo de G′ es un conjunto al que cada vértice exterior se conecta por completo
o del que queda aislado. El cociente de una partición modular pone un vértice por parte y el
bit común por cruce. En el árbol modular, un nodo interno es serie o paralelo si su
cociente es completo o vacío, respectivamente. En los nodos primos el cociente
no tiene módulos propios de tamaño ≥ 2. Llamo ancho al máximo entre 2 y los órdenes
de estos últimos cocientes. Serie y paralelo admiten refinamiento binario sin perder
la propiedad de módulo de los nodos. Por tanto una cota p del ancho da un árbol de
n hojas con a lo sumo p hijos por nodo.

**Blanco.** Sean G y G′ grafos simples sobre los mismos n vértices. Sean h el número
de pares no ordenados con diferente adyacencia, p ≥ 2 una cota del ancho de G′,
x = n/p e y = n²/h (infinito si h = 0). Si x e y tienden a infinito, probar que

    F(G) ≥ c ln x · min(ln x, ln y)

con c > 0 absoluto desde umbrales absolutos sobre x e y. F es el máximo orden de
un inducido regular. Comparar la inversión para G′ = G con la reducción de F2.
Como control cualitativo, contrastar la obstrucción por diversidad de vecindades
en inducidos de tamaño lineal con las hipótesis exactas de las fuentes.

## 2. Reconstrucción propia por cortes del árbol

**Lema de extracción.** Pongo T = √(np), a = T/(16p) = √x/16.
Para x grande hay W de al menos n/3 vértices tal que G′[W] se particiona en módulos
de tamaños entre a/2 y 2T. La afirmación es sobre el inducido. Un árbol que sea
una cadena con hojas laterales no ofrece en general muchos módulos originales disjuntos
de tamaños intermedios.

**Prueba.** Conservar en el árbol los nodos con al menos T hojas originales debajo.
Se obtiene un árbol enraizado. Si tiene z terminales, z ≤ n/T por disjunción y hay
a lo sumo z−1 nodos con dos o más hijos conservados, por suma de grados de salida.
Los demás tienen un solo hijo conservado. Hay a lo sumo 2z cadenas máximas no vacías
de estos últimos: cada una termina justo antes de un terminal o de una ramificación
y el sucesor identifica la cadena.

Toda hoja original cuelga de un único hijo no conservado de un nodo conservado:
seguir su camino hasta cruzar el umbral. Reparto esa masa disjunta de dos maneras.

1. En terminales y ramificaciones retener por separado los hijos no conservados
   con al menos a hojas. Su orden es < T. La pérdida es ≤ 2zpa ≤ n/8.
2. En cada cadena llamar paquete lateral de un nodo al conjunto de hojas de ese nodo
   que no están debajo de su único hijo conservado. Los paquetes de masa
≥ T se separan en sus hijos no conservados. Hay a lo sumo n/T de esos paquetes en todo
el árbol. En cada uno se aplica la regla 1, con pérdida adicional ≤ (n/T)pa = n/16.
Al cortarlos quedan ≤ 2z+n/T segmentos. En cada segmento los paquetes tienen masa
< T. Acumularlos con la regla de primer total ≥ a, sin separar ningún paquete.
Cada tramo cerrado tiene orden < a+T ≤ 2T. Descartar el último resto de cada segmento
cuesta ≤ 3(n/T)a ≤ 3n/32, pues p ≥ 2.

Cada tramo es A ∖ D, donde A es el módulo del primer nodo y D el del hijo conservado
al salir del último. Cada vértice del tramo tiene bit constante hacia D.
Retener el bit mayoritario, al menos la mitad del tramo. Los vértices fuera de A ven
todo A uniformemente y los de D ven uniformemente la parte retenida. No sobrevive
otro vértice de A ∖ D. Por eso la parte retenida es módulo en G′[W].
Los hijos retenidos por separado también lo son. La masa final es al menos

    (1−1/8−1/16−3/32)n/2 = 23n/64 > n/3.

**Aplicación de E₁.** Con N = |W|, mínimo b y máximo B de esas partes,
b ≥ √x/32, N/B ≥ √x/6. El número de errores entre partes es ≤ h, luego
ρ ≤ 18/y. En E₁ resulta

    r = ⌊min(N/(8B), 1/√ρ)⌋ ≥ ⌊min(√x/48, √(y/18))⌋.

Así ln b ≥ (ln x)/2 − O(1) y ln r ≥ min(ln x,ln y)/2 − O(1).
Los términos constantes son absolutos y se absorben porque x,y → ∞.
E₁ aplicado **a la plantilla restringida** da (P) por F(G) ≥ F(G[W]).
Los interiores no se usaron. Con h = 0 y F(G) ≤ K ln n se obtiene
ln x ≤ C_K √ln n, también si x está por debajo del umbral absoluto al aumentar C_K.
Con h = o(n²), F chico excluye p ≤ n^(1−δ) en cualquier subsucesión para δ > 0 fijo.

**Reconstrucción cualitativa condicional.** Si todo inducido de masa lineal de G
contiene otro de masa lineal con sólo l^η vecinos cercanos por vértice en distancia
de filas, aplicar esto a W, donde l es el tamaño del último inducido. Para p ≤ n^(1−δ)
hay O(n^(1−δ/2)) partes, todas de tamaño o(n). Eliminar para el conteo los vértices
con más de εn ediciones incidentes deja masa lineal pues se pierden ≤ 2h/(εn).
Por promedio una parte aporta Ω(n^(δ/2)) vértices restantes. Sus vecindades dentro
del inducido de orden l difieren en ≤ B+2εn posiciones. Elegir ε fijo suficientemente
chico después de conocer la constante de separación y η < δ/2 da contradicción.
La distancia se mide sin borrar del dominio las columnas de los vértices descartados.

## 3. Contraste con [RAMA_E §§3.1–3.4](RAMA_E.md)

### 3.1 Citas y cuantificadores · Correcto

- [Bukh y Sudakov, *Induced subgraphs of Ramsey graphs with many distinct degrees*,
  pp. 614–615](https://people.math.ethz.ch/~sudakovb/distinct-degrees.pdf#page=3).
  En la definición previa al lema 2.2, el exponente de las excepciones es **1/5**.
  El lema da tamaño lineal (con umbral sobre el tamaño de entrada) y separación
  lineal en el inducido. La observación de p. 615 permite cualquier exponente fijo
  en (0,1) ajustando las constantes. El lema aislado sin la observación no da todo
  lo que se usa. No hay que identificar la fracción de tamaño con la de separación:
  se puede tomar el mínimo de ambas.
- [Narayanan, Sahasrabudhe y Tomon, *Ramsey graphs induce subgraphs of many different
  sizes*, versión 3, p. 4](https://arxiv.org/pdf/1609.01705#page=4).
  La definición anterior al **teorema 2.2** mide las vecindades en el grafo que
  recibe el atributo de diverso. El teorema, atribuido allí a Bukh y Sudakov,
  da para C y η fijos una constante c > 0 independiente del orden u.
  Hay un inducido L con l = |L| ≥ cu. Para cada x de L, a lo sumo l^η vértices y
  tienen distancia entre vecindades en L menor que cl. La definición usa exponentes
  en (0,1), suficiente para la aplicación. Este es exactamente el enunciado necesario.
  Ninguna fuente permite tomar η tendiendo a cero con n y conservar c uniforme.
- [Habib y Paul, teorema 2, pp. 6–7](https://arxiv.org/pdf/0912.1457#page=6)
  confirma la tricotomía en el árbol de módulos fuertes. La binarización se deduce
  porque toda unión de hijos de un nodo serie o paralelo es un módulo.
- Como controles del contexto, la [definición 2 de Habib, Mouatadid y Zou](https://www.cs.utoronto.ca/~lalla/files/ApproxMDHard.pdf#page=5)
  y las [definiciones 5–6 de Habib, Mouatadid, Sopena y Zou](https://arxiv.org/pdf/2101.08881#page=7)
  ponen tolerancias por vértice exterior. En el segundo texto el criterio está
  justo después de la definición 6, y el lema 2 trata conjuntos pequeños.
  Los [resultados 1.6 y 1.7 de Fox, Nguyen, Scott y Seymour](https://arxiv.org/pdf/2307.00801#page=4)
  cubren hasta cuatro vértices y la conservación por sustitución. No son premisas de (P).

### 3.2 Diversidad · Correcto

La autora elimina las filas con demasiadas ediciones antes de extraer L.
Es válido elegir primero C para todo inducido de orden ≥ αn/2, porque
hom ≤ F ≤ K ln n y el cambio de base y de escala sólo afecta la constante.
Fijar luego η, c ≤ 1 y λ = c²/16. Se eliminan o(N) filas. Con l ≥ cN/2
se cumple 2λN = c²N/8 ≤ cl/4. Dos vértices de un módulo de G′[W] sólo pueden
diferir en la plantilla sobre las columnas del propio módulo. Si éste corta L
en menos de cl/2 puntos, las dos filas de G[L] difieren en menos de 3cl/4.
Por diversidad el corte tiene a lo sumo l^η+1 vértices. La holgura de una unidad
cubre la convención sobre contar a x. El mismo L sirve para todos los módulos
de la plantilla elegida, sin afirmar uniformidad de L sobre plantillas.

En el árbol para W = V, el nodo mínimo que alcanza cl/2 hojas de L es interno.
Cada hijo queda por debajo y aporta ≤ l^η+1. Hay Ω(n^(1−η)) hijos, más de dos
eventualmente. No puede ser un nodo binario introducido por refinamiento.
Esto prueba la consecuencia cualitativa para cada exponente fijo, sin transportar
F chico a un cociente editado ni dar la tasa de §3.4 por sí solo.

### 3.3 Prueba cuantitativa de la autora · Correcto

En su notación R = x^(1/3), T = n/R. Hay ≤ n/T terminales y menos de n/T
ramificaciones. Los hijos chicos que se separan en ellos o en cortes de masa
lateral ≥ T aportan ≤ 3pn/T piezas. Quedan ≤ 3n/T cadenas, pues cada corte
agrega a lo sumo una. Hay ≤ n/T tramos llenos y ≤ 3n/T sobrantes. Cada tramo
aporta hasta dos piezas. El total es ≤ (3p+8)n/T ≤ 7pn/T para p ≥ 2.

El argumento de A ∖ D de mi reconstrucción verifica el cruce exterior de cada
pieza. Al conservar **ambos** bits, las dos piezas hermanas podrían no tener
cruce constante entre sí. La autora borra ese cruce y sólo ése en cada tramo.
El costo total es ≤ 2Tn por disjunción de los tramos. Entre tramos distintos,
fijar un extremo y luego el otro da un único bit. También vale con los hijos
separados, que ya eran módulos.

Descartar piezas menores que R cuesta ≤ 7Rpn/T = 7n/R, pues p = n/R³.
Entonces N ∼ n, b ≥ R, B ≤ 2T y ρ ≤ 2(h+2Tn)/N² = O(1/y+1/R).
Por tanto ln r ≥ min(ln y, ln R)/2 − O(1). E₁ da (P) con constante absoluta.
Mi variante conserva una fracción lineal y evita editar los cruces entre hermanas.
Ambas cuentas toleran altura arbitraria y nodos con masas muy desiguales.

**Controles en papel.** En una cadena, supóngase que el primer lateral a está
aislado hacia abajo, el siguiente b está unido hacia abajo y el siguiente c
aislado. Entonces a y c comparten bit 0 hacia el resto, pero b distingue a de c.
Esto rompe la pretensión de que ambos colores ya formen módulos simultáneamente.
La edición de la autora y mi restricción evitan el problema. En un nodo con
varios hijos chicos cada uno de orden < T, su suma sí puede exceder T.
Ambas pruebas separan explícitamente esos paquetes. Con h = 0, el costo auxiliar
2Tn de la autora todavía deja ln(1/ρ) ≥ ln R − O(1). Con p comparable a n
no se invoca E₁ sin comprobar escalas.

### 3.4 Consecuencias y comparación con F2 · Correcto

Si p ≤ n^(1−δ) y h/n² → 0, la razón F(G)/ln n diverge por (P).
La negación de una separación uniforme para K,δ fijos daría precisamente una
sucesión así. La localización a orden u ≥ n^γ usa F(G[U]) ≤ F(G) ≤ (K/γ) ln u.
Para h = o(n²), si ln(n/p) no fuera o(ln n) habría una subsucesión con
ln(n/p) ≥ δ ln n. En la plantilla editada sólo se concluye tamaño.

**Con h = 0 mejora la cota de tamaño de PRIMO-RED.** Tomar p igual al ancho real.
Para n grande se supera 2, así que un nodo primo lo realiza. Un representante
por hijo induce su cociente Q en G. Bajo F(G) ≤ K ln n,

    |Q| = p ≥ n exp(−C_K √ln n),     F(Q) ≤ F(G).

El [teorema 2 de F2](../../../documentos/equipo_2026-10-07/F2_primo_red_completo.md)
recogido en [MAPA, tanda 2](../../../MAPA.md) garantiza n^(1/5). La nueva garantía
dividida por n^(1/5) tiende a infinito porque (4/5)ln n−C_K√ln n → ∞.
También supera el refinamiento n^(1/2−o(1)) comentado por F2. La candidata
n^(1−o(1)) de F1 es otra línea. Aquí se cuantifica el déficit del exponente
por O_K(1/√ln n). La equivalencia de #82 con su restricción a primos ya era
de F2. Lo que mejora es el orden garantizado del cociente, sin resolver #82.

## Dictamen

**(P) correcto.** Cero hallazgos bloqueantes, graves o menores en los pasos
revisados. La diversidad sustenta la vía cualitativa. La cuantitativa usa E₁
y la descomposición modular. Sin afirmación de prioridad bibliográfica.
