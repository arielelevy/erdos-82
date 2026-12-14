# E · Distancia de edición a una partición modular · Astra · 14/12/2026

**Corte previo, E₀.** Para toda sucesión con n → ∞, sean G y G′ grafos simples sobre los mismos
n vértices y h = |E(G) △ E(G′)| = o(n²), contado en pares no ordenados. G′ tiene una partición
en m → ∞ módulos de tamaños ≥ s → ∞. Se pide F(G)/ln n → ∞, donde F es el máximo orden
de un inducido regular. Refuta una sucesión así con F(G) ≤ K ln n para algún K fijo.
Una equivalencia con #82 decide el valor de E₀ como escalón y deja su verdad abierta.
Una cota con condiciones adicionales se etiqueta parcial para E₀. Sólo papel.

**Resultado en tres rondas.** E₀ equivale a #82. E₁ excluye aproximaciones con masa repartida (§2).
La [revisión independiente de E₁](GATE_B2_E1.md) no encontró fallas. La hizo otra sesión del mismo modelo.
La extensión (P) a árboles de sustituciones (§3.3) queda sin revisión independiente.
Su consecuencia cualitativa también se deduce de la diversidad de vecindades (§3.2).

[Encargo](encargo-ola2-astra-B-E.md) · [B₂](RAMA_B2_refutacion.md) · [A₁](RAMA_A1.md).

## Ronda 1 · Controles previos y filtro

**Probado · bordes.** Si m puede quedar acotado, m = 1 admite cualquier grafo.
Incluso para m = 2 de tamaños iguales, dos copias disjuntas de X tienen F = 2F(X).
En efecto, las porciones de un regular son regulares de igual grado en las copias
que toca, y repetir un óptimo alcanza la cota. Si el mínimo puede quedar acotado,
los módulos unitarios sirven para todo grafo. Para mínimo fijo b ≥ 2 también
sirve el injerto de abajo con ⌊ln u⌋ grupos de b aislados, a costo O_b(ln u) en F.

**Probado · sustitución exacta.** Sean Q el cociente y hom(Y) el mayor tamaño
de una clique o un independiente en Y. Si los módulos son copias del mismo Y,
entonces F(Q[Y]) ≥ F(Q) hom(Y). Repetir el mismo homogéneo en los módulos
de un regular de Q da grado g + td, con t su tamaño, g su grado interno
y d el grado en el regular del cociente. Para módulos distintos basta
un perfil común (t,g) en los índices utilizados. Sin esa condición el producto
con el mínimo de hom falla. Dos módulos sin aristas entre ellos, uno K_b y el
otro independiente de tamaño b ≥ 2, dan F = b+1 < 2b. Un regular que toca al
independiente tiene grado cero y usa a lo sumo un vértice de K_b.

**Probado · cota que sí vale en general para h = 0.** Si q módulos tienen tamaño
≥ b, en cada uno elegir un homogéneo de tamaño t = max{1,⌊(log₂ b)/2⌋}.
La cota diagonal de Ramsey R(t,t) ≤ 4^t se obtiene por la recurrencia de vecinos
y no vecinos con bordes R(1,a) = R(a,1) = 1. Conservar el tipo mayoritario
deja un conjunto J de ≥ q/2 módulos. Entonces

    F(G′) ≥ t F(Q[J]) ≥ c ln(1+b) ln(1+q)

para alguna constante absoluta c > 0, por el mismo Ramsey en Q[J].
Con m módulos comparables de tamaño ≍ n/m y ambos tamaños de escala m y n/m
divergentes, esto es ω(ln n), pues ln n = ln m + ln(n/m). En general ln n
puede superar ampliamente ln m + ln s.

**Probado · cuatro operaciones e injerto.** Complementar conserva F, los módulos
y la distancia. Para unión disjunta o unión completa, F es a lo sumo la suma
de los dos F, pues cada porción recibe un aporte constante del exterior.
Por eso k copias con k fijo, el complemento, X ⊔ X̄ y X ⊔ (X ∨ X) conservan
F = O(ln n) si se parte de esa hipótesis. Las particiones de las copias se
pueden concatenar y los errores internos se suman. Pero la condición de E₀
**no pasa el filtro del injerto**. A diferencia del [máximo de órdenes de
cocientes primos](../../../documentos/equipo_2026-10-07/F2_primo_red_completo.md),
m puede crecer sólo por piezas pequeñas.

### Probado · E₀ equivale a #82, incluso con h = 0

Sea X arbitrario de orden u grande y a = ⌊√ln u⌋. En X ⊔ I_{a²}, donde I denota
un grafo vacío, usar X como un módulo y repartir los aislados en a módulos de a
vértices. Aquí n = u+a², m = a+1, s = a y h = 0. Se tiene

    F(X) ≤ F(X ⊔ I_{a²}) ≤ F(X)+a² ≤ F(X)+ln u.

E₀ aplicado a esta familia implica F(X)/ln u → ∞ para toda sucesión de X.
La recíproca es inmediata por #82. El argumento funciona con módulos en el
sentido del encargo, sin exigir que sean fuertes ni maximales.

**Probado · para h = o(n²) ni siquiera hace falta injertar.** En cualquier G
de orden n, aislar a² vértices con a = ⌊√ln n⌋ cuesta a lo sumo na² ediciones.
El resto forma un módulo y los aislados se agrupan como antes. Así la distancia
mínima a la clase pedida es O(n ln n) para **todo** G. La pregunta de lejanía
bajo F chico sólo podría tener respuesta afirmativa porque no existiera tal
sucesión de grafos. Esto no construye un contraejemplo a #82.

**Decisión · girar.** E₀ queda abierto exactamente al nivel de #82. Para aislar
un caso útil hay que exigir que muchos módulos aporten masa suficiente y que
la limpieza de conflictos deje un cociente aprovechable.

## Ronda 2 · Probado E₁ para masa repartida, parcial para E₀

**Corte.** Fijar 0 < δ ≤ 1/2. E₁ pide la conclusión de E₀ si **todos** los
módulos tienen entre n^δ y n^{1−δ} vértices. La refutaría un ejemplo así con
F(G) ≤ K ln n. La alternativa de exigir sólo ≥ n^δ módulos de tamaño ≥ n^δ
sigue siendo equivalente a #82 para δ < 1/2 si se permiten módulos adicionales
sin tope. En efecto, aislar ⌈n^δ⌉² = o(n) vértices cuesta o(n²) y deja el resto
como un módulo más, también de tamaño ≥ n^δ. Para δ = 1/2 la condición, si es
realizable, agota n y exige tamaños iguales.

### 2.1 Probado · extracción cuantitativa

Sean W una unión de módulos de G′, N = |W|, b y B los tamaños mínimo y máximo
de los módulos utilizados. Sólo interesan los h_W pares cambiados **entre**
módulos de W. Poner ρ = 2h_W/N². Suponer b → ∞, B = o(N) y ρ → 0.
Con ρ^{−1/2} = ∞ si ρ = 0, definir

    r = ⌊min{N/(8B), ρ^{−1/2}}⌋,      t = ⌊(log₂ b)/4⌋.

Entonces r,t → ∞ y, para N suficientemente grande en la sucesión,

    F(G[W]) ≥ ⌈t/2⌉ F(Q[J]) ≥ c ln b · ln r                           (E)

para algún J de al menos 3r/8 módulos del cociente Q de G′[W] y c > 0 absoluto.
En particular ln r tiene orden min{ln(N/B), ln(1/ρ)}. La pérdida logarítmica de
B₂ se evita aquí reduciendo el número de bloques, porque el cociente aporta ln r.

**Selección.** Sea H el grafo de los h_W conflictos. En W hay un conjunto U
de ≥ N/2 vértices con grado en H ≤ 2ρN. Elegir r bloques de t vértices en U,
en módulos distintos. Sea S la unión de los bloques elegidos antes de un paso,
incluidos todos los vértices ya marcados para borrar. Descartar como candidatos
los módulos ya usados cuesta ≤ rB ≤ N/8 vértices. Para los candidatos x restantes
en U escribir P(x) = N_H(x) ∩ S. Entonces

    Σ_x |P(x)| ≤ 2ρN |S| ≤ 2ρNrt.

Quedan ≥ N/8 candidatos con |P(x)| ≤ 8ρrt, ya que como mucho N/4 superan
ese umbral. Para ρ = 0 todos sirven. Como hay ≤ N/b módulos, alguno no usado
aporta ≥ b/8 candidatos. En él, si ρ > 0 es suficientemente pequeño, poniendo
z = 8ρ < 1, la cantidad de patrones P posibles está acotada por

    Σ_{0≤j≤8ρrt} binom(rt,j) ≤ z^{−8ρrt}(1+z)^{rt}
                             ≤ exp(8ρrt ln(e/(8ρ))) = exp(o(t)),

porque ρr ≤ √ρ y √ρ ln(e/(8ρ)) → 0. Para ρ = 0 hay un solo patrón.
En ambos casos una clase tiene ≥ (b/8) exp(−o(t)) ≥ √b ≥ 4^t candidatos
eventualmente. Por Ramsey elegir en ella t vértices homogéneos **en G**,
incluso si cambiaron todas las aristas internas del módulo en cuestión.
Marcar para borrar su único patrón P dentro de S. Los bits de Q no entran
en el patrón porque el bloque nuevo ya se eligió dentro de un único módulo.

**Ensamblaje.** Borrar al final la unión de las marcas cuesta ≤ 8ρr²t = o(rt),
en particular ≤ rt/8. Para cada par de bloques sobrevivientes, todo conflicto
habría tenido su extremo más antiguo en el patrón marcado al elegir el bloque
más nuevo. Por lo tanto el cruce es el bit de Q. Al menos 3r/4 bloques conservan
≥ ⌈t/2⌉ vértices. Elegir el tipo interno mayoritario deja J con ≥ 3r/8 módulos.
Recortar a ℓ = ⌈t/2⌉ vértices por bloque da grado interno común g ∈ {0,ℓ−1}.
Un regular de grado d en Q[J] aporta un regular de grado g+ℓd en G[W].
Esto prueba la primera desigualdad de (E). La segunda usa Ramsey en Q[J],
sin exigir que sobreviva ningún óptimo fijado de antemano en Q.

### 2.2 Probado · consecuencia para la distancia

Con W = V, E₁ da ln b ≥ δ ln n y N/B ≥ n^δ. Vale por tanto

    F(G) ≥ c′ δ ln n · min{δ ln n, ln(1/ρ)} = ω(ln n).

Lo mismo vale si sólo una unión W de tamaño ≥ αn cumple los dos límites de
tamaño modular para α > 0 fijo, pues 2h_W/N² ≤ 2h/(αn)². Incluso basta que
los módulos de W tengan mínimo n^δ y máximo o(n). Para K, δ, α fijos, en la
versión con tope n^{1−δ}, todo G con F(G) ≤ K ln n dista Ω_{K,δ,α}(n²)
de **cada** G′ así. De fallar la uniformidad se escogería una sucesión de
pares con h/n² → 0 y se aplicaría (E). Se puede tomar como G′ la mejor
aproximación por bits mayoritarios para esa partición, dejando los interiores
intactos. Por eso la conclusión obliga a muchos errores en los cruces.

**Decisión · seguir.** Para módulos grandes en masa lineal se obtuvo la lejanía.
Si b crece despacio y ρ baja despacio, ln b · ln r puede ser menor que ln n.
Falta precisar qué se puede exigir en esa escala y qué implica para #82.

## Ronda 3 · Qué excluye un contraejemplo y qué ya da la literatura

**Estado.** La [crítica de la coordinadora](CRUCE.md) no encontró fallas en E₁.
En §2.1 la desigualdad exacta es 4^t ≤ √b por el piso. Los argumentos de esta
ronda quedan como pruebas en papel de la autora, sin revisión independiente.

### 3.1 Antecedentes verificados · alcance de la novedad

- **Citado.** Narayanan, Sahasrabudhe y Tomon, [teorema 2.2 y definición inmediatamente
  anterior, p. 4](https://arxiv.org/pdf/1609.01705#page=4), atribuido allí a Bukh y
  Sudakov. Para C y η > 0 fijos, todo grafo C-Ramsey de orden u contiene un inducido
  L de orden l ≥ cu, con c = c(C,η) > 0, en el cual cada vértice tiene a lo sumo
  l^η excepciones a la separación de vecindades por ≥ cl posiciones. La distancia
  se mide **dentro de L**. Uso la formulación citada con η arbitrario.
- **Citado.** Habib, Mouatadid y Zou, [§3, definición 2, p. 5](https://www.cs.utoronto.ca/~lalla/files/ApproxMDHard.pdf#page=5).
  Un ε-módulo admite, para cada vértice exterior, a lo sumo ε vecinos o a lo sumo
  ε no vecinos dentro del módulo. Habib, Mouatadid, Sopena y Zou permiten dos umbrales
  en las [definiciones 5–6 y lema 2](https://arxiv.org/pdf/2101.08881#page=7).
  Son condiciones por vértice exterior. Aquí un presupuesto global de ediciones
  admite que se concentren todas las discrepancias en pocas filas.
- **Citado.** En la dirección robusta de Erdős–Hajnal, Fox, Nguyen, Scott y Seymour,
  [§1, resultados 1.6 y 1.7](https://arxiv.org/pdf/2307.00801#page=4), prueban la
  propiedad viral para grafos de hasta cuatro vértices y su conservación por
  sustitución. El supuesto controla copias inducidas de un patrón fijo. La conclusión
  da un conjunto de densidad muy baja o muy alta. En (E) la hipótesis mide cambios
  entre módulos y la conclusión es un regular exacto en G.
- **Citado.** Uso la descomposición modular de Gallai como en Habib y Paul,
  [teorema 2 y párrafo siguiente](https://arxiv.org/pdf/0912.1457#page=6).
  Cada nodo representa un módulo. Su cociente es vacío, completo o primo.
  Se pueden reemplazar los nodos de los dos primeros tipos por árboles binarios
  de uniones disjuntas o completas. Sus nuevos nodos siguen siendo módulos.

**Balance bibliográfico · parcial declarado.** La conclusión cualitativa de E₁
ya se deduce de la diversidad, incluso suponiendo sólo hom(G) ≤ K ln n.
No le atribuyo novedad. No encontré la fórmula (E) ni la cota (P) de §3.3
en las fuentes revisadas. Eso no prueba prioridad.

### 3.2 Probado con el teorema 2.2 citado · versión robusta cualitativa

**Eslabón 1.** Si F(G) ≤ K ln n, también hom(G) ≤ K ln n. Para cada α > 0 fijo
todo inducido de G de tamaño ≥ αn es C-Ramsey para una constante C fija y n
grande, porque su logaritmo es asintótico a ln n. Esto se usa también con α/2.

**Eslabón 2.** Fijar 0 < η < 1 y W de tamaño N ≥ αn. Sea G′ cualquier grafo
con h = o(n²) ediciones respecto de G. Dentro de W quitar los vértices incidentes
a más de λN ediciones, con λ = c²/16 y 0 < c ≤ 1 del teorema 2.2 para C y η.
Se quitan ≤ 2h/(λN) = o(N). Aplicar diversidad en G sobre el resto da L de
orden l ≥ cN/2. Cada fila sobre L cambia en ≤ λN posiciones. Para cualquier
módulo A de G′[W] con |A ∩ L| < cl/2 y x,y ∈ A ∩ L se tiene

    |N_{G[L]}(x) △ N_{G[L]}(y)| ≤ |A ∩ L| + 2λN ≤ 3cl/4 < cl.

Por tanto |A ∩ L| ≤ l^η+1. El mismo L sirve simultáneamente para todos los
módulos de ese G′[W]. Las cuantificaciones permiten elegir G′ y W antes de L.

**Eslabón 3 · E₁.** Si W es una unión de módulos de tamaños entre n^δ y o(n)
con tope uniforme, cada módulo toca < cl/2 vértices de L y hay ≤ N/n^δ módulos.
Tomar η < δ daría l ≤ (N/n^δ)(l^η+1) = o(N), imposible. Si sólo se cuentan
cambios cruzados, primero igualar en G′ los interiores de esos módulos a G.

**Eslabón 4 · cociente primo robusto.** Tomar W = V y buscar en el árbol
binarizado de G′ un nodo mínimo por inclusión con ≥ cl/2 hojas de L. Existe
por la raíz y no es hoja para n grande. Cada hijo tiene ≤ l^η+1 hojas de L
por el eslabón 2. El nodo tiene al menos

    (cl/2)/(l^η+1) = Ω_{K,η}(n^{1−η})

hijos. Como esta cantidad supera dos, el nodo es primo y pertenece al árbol
original. Tomando un representante por hijo, el cociente es inducido en G′.
Para todo δ > 0 fijo, elegir η < δ prueba que F(G) ≤ K ln n fuerza distancia
Ω_{K,δ}(n²) a la clase con todos los cocientes primos de orden ≤ n^{1−δ}.
La uniformidad se sigue por contradicción secuencial como en §2.2.

**Límite.** En G′ = G se hereda F chico en el cociente por ser inducido.
Para G′ editado no se probó F chico en su cociente. La cota sobre el orden
es necesaria para toda aproximación, no una transferencia de regularidad.

### 3.3 Probado en papel · cota con el ancho y la distancia por la vía de E₁

Sea p ≥ 2 una cota para el número de hijos de cada nodo primo de G′.
Suponer p = o(n), h = o(n²) y acordar ln(n²/h) = ∞ cuando h = 0. Entonces

    F(G) ≥ c₀ ln(n/p) · min{ln(n/p), ln(n²/h)}                         (P)

para una constante absoluta c₀ > 0 y n suficientemente grande en la sucesión.
Esta cuenta usa (E) y el árbol modular. No usa diversidad.

**Paso 1 · partición aproximada.** Poner R = (n/p)^{1/3} y T = n/R.
En el árbol binarizado de §3.1 llamar grandes a los nodos de ≥ T hojas.
Forman un árbol enraizado que contiene la raíz. Tiene ≤ n/T hojas por disjunción
de sus conjuntos de vértices y menos de n/T bifurcaciones, contando como tal
cualquier nodo con dos o más hijos grandes. El resto tiene un único hijo grande.
Cada vértice original pertenece a un único hijo chico de un nodo grande, por la
primera salida del árbol grande en su camino desde la raíz.

- En cada hoja o bifurcación del árbol grande, cada hijo chico forma una pieza
  separada de tamaño < T. Son ≤ 2pn/T piezas en total.
- En cada cadena maximal de nodos con un único hijo grande, recorrer de arriba
  abajo y agrupar los hijos chicos de cada nodo en una misma tanda. El peso
  de la tanda es la suma de sus tamaños. Si el peso es ≥ T, dejar cada hijo
  como pieza separada y cortar la cadena en ese nodo. Hay ≤ n/T cortes así
  porque sus masas laterales son disjuntas. Añaden ≤ pn/T piezas.
- En cada cadena restante agrupar tandas consecutivas hasta llegar a T, empezar
  otro tramo y conservar el último aunque quede corto. Cada tramo pesa < 2T.
  Hay O(n/T) tramos, pues los llenos usan ≥ T vértices disjuntos y queda a lo
  sumo un sobrante por cadena. Antes de cortar, contraer las cadenas deja un
  árbol de ≤ 2n/T nodos y a lo sumo una cadena por arista más la inicial.
  Cada corte aumenta en a lo sumo uno el número de cadenas.
- Dentro de cada tramo dividir los vértices laterales por el bit de su hijo
  chico hacia el único hijo grande del nodo donde se separan. Hay a lo sumo
  dos piezas no vacías por tramo. Todos los vértices de una misma pieza ven
  igual a cada vértice de fuera del tramo. En efecto, éste está fuera del
  módulo que encabeza el tramo, o pertenece al hijo grande que continúa por
  debajo de su último nodo. En el primer caso se usa la definición de módulo,
  en el segundo el bit elegido. La consecutividad del tramo agota los casos.

Así se obtienen O(pn/T) piezas de tamaño ≤ 2T. Entre piezas de orígenes
distintos el cruce es constante, aplicando la igualdad exterior en ambos
sentidos. Los hijos chicos separados ya eran módulos. Basta vaciar los cruces
entre las dos piezas de cada tramo para tener una partición modular de un
grafo G″. El costo es ≤ Σ_tramos |tramo|² ≤ 2Tn.

**Paso 2 · aplicar (E).** Descartar las piezas de tamaño < R cuesta
O(Rpn/T) = O(n/R) vértices, pues R³ = n/p. Su complemento W es una unión
de módulos de G″ con N ∼ n, b ≥ R y B ≤ 2T = o(N). La densidad de cambios
cruzados entre G y G″ allí satisface

    ρ ≤ 2(h+2Tn)/N² = O(h/n² + 1/R) = o(1).

Por tanto ln(N/B) ≥ ln R − O(1) y ln(1/ρ) ≥ min{ln(n²/h), ln R} − O(1).
Con ln R = ln(n/p)/3, (E) da (P). El recorte no presupone que el árbol
tenga altura acotada ni que sus hijos tengan masas comparables.

### 3.4 Consecuencias y límite hacia #82

**Probado, condicionado sólo a F(G) ≤ K ln n.** Quedan a distancia Ω(n²),
con constantes según los parámetros fijos, las siguientes familias.

1. **Cografos y ancho modular acotado.** Sólo hay uniones disjuntas y completas
   en un cografo. En general basta p acotado.
2. **Ancho modular ≤ n^{1−δ}, con δ > 0 fijo.** Por §3.2 o (P), esto incluye
   sustituciones iteradas de profundidad arbitraria con todas las plantillas
   de orden ≤ n^{1−δ} y hojas unitarias. En la prueba de (P) se puede usar
   directamente ese árbol de sustituciones. Se permiten uniones y uniones
   completas de aridad libre porque se binarizan. Si quedan interiores
   arbitrarios grandes sin descomponer hay que verificar §2.2 o controlar
   también su ancho. Un módulo gigante por sí solo no sirve.
3. **Particiones con masa repartida de §2.2**, incluso si el cociente o los
   interiores tienen ancho grande. El argumento se localiza también a todo
   inducido de orden u ≥ n^γ, para γ > 0 fijo, con distancia Ω(u²) en su
   escala y K reemplazado por K/γ, pues F no aumenta al restringir.

**Probado · lectura cuantitativa.** Con h = 0, (P) implica bajo F chico
ln(n/p) = O_K(√ln n) para el máximo orden primo, tomando al menos 2.
En efecto, cualquier subsucesión que viole la cota tiene n/p → ∞.
Así se recupera un cociente inducido de orden n exp(−O_K(√ln n)) o mayor.
Con h = o(n²), escribir L = ln(n/p), D = ln(n²/h). Si L → ∞, se obtiene
L min{L,D} = O_K(ln n). En particular L = o(ln n) por subsucesiones.
El [resultado exacto del 07/10](../../../documentos/equipo_2026-10-07/F2_primo_red_completo.md)
y el [mapa](../../../MAPA.md) distinguen la reducción a primos de las cotas
de tamaño. Esta nota no modifica sus etiquetas.

**Abierto · comparación con RAM y la vara.** La separación respecto de particiones
modulares controla una aproximación global por bits constantes. Es compatible
con la diversidad de filas de los grafos Ramsey. No se dedujo de ella (H2),
ni los sesgos de orden creciente de (H∞), ni los conteos condicionados de
patrones de longitud Θ(ln n) de la [barrera local](../../../documentos/objetivo_2026-11-13/OBJETIVO.md).
Que dos filas difieran en muchas coordenadas no estima cuántas filas realizan
cada patrón sobre un conjunto de columnas. Sigue faltando producir un regular
superlogarítmico en los grafos que quedan lejos de esas familias. #82 sigue abierto.

**Decisión · cortar.** E₀ equivale a #82. E₁ da una extracción cuantitativa
y (P) la extiende al árbol de sustituciones. La exclusión cualitativa también
sale de diversidad. No se afirma novedad bibliográfica ni cierre de #82.
