# Estado y plan - 25 de julio de 2026

## 1. Estado matematico

### Probado externamente

- Dyson-McKay: `N_{>=5}=17`, `N_{>=6}>=21`, `N_{>=7}>=30`.
- Por inversion: `f(16)=4`, `f(17)=...=f(20)=5` y `5<=f(n)<=6` para `21<=n<=29`.
- Dyson-McKay: `f(n)<=sqrt(163n/9)` para `n` suficientemente grande.
- Gallai: `M_2(G)>=n/2` para todo grafo.
- Ferber-Krivelevich: subgrafo inducido impar lineal y arquitectura de dicotomia.

### Probado en este ataque

- Criterio terminal: un conjunto q-modular de orden a lo sumo q induce un grafo regular.
- Corolario del cruce: `F(G)>=M_{q*}(G)` para `q*=min{q:M_q(G)<=q}`.
- Invariancia por complemento de `M_q`.
- Reduccion de modulo por multiplicidad en blow-ups.
- Lemas de absorcion bajo hipotesis privadas o de rango.
- Identidad del acarreo cuadratico y localizacion de la obstruccion mod 4.
- La perdida polilogaritmica por nivel seria suficiente para resolver #82.

### Evidencia computacional, no teoremas

- Los modelos de autorreferencia coinciden con fuerza bruta en 288/288 instancias pequenas.
- El modelo de `M_4` coincide con fuerza bruta en 112/112 instancias pequenas.
- En hosts `G(n,1/2)`, `|P|=8` fue factible 8/8 a razones 9 y 12. El barrido `|P|=10`
  seguia activo al cerrar este documento.
- En un casi-clique de orden 80 con `Delta(complemento)=12`, HiGHS declaro infactible la
  extension de un nucleo `P` fijado. Es un contraejemplo candidato hasta que CBC y Z3 cierren.
- Los valores de `F(G)` hallados por busqueda son propiedades de grafos concretos; no determinan
  por si solos `f(n)`.

## 2. Hueco exacto para Erdős #82

La rama de expansion dispone de un mecanismo con perdida polilogaritmica. El hueco conceptual
esta en la rama `|L|` chica de Ferber-Krivelevich: los clusters casi-gemelos deben contener un
subconjunto mod-4 grande.

El lema con un nucleo `P` arbitrario fijado de antemano es demasiado fuerte. El objetivo correcto
es una eleccion conjunta:

> **Lema objetivo (abierto).** Dentro de cada cluster casi-gemelo producido por FK, existen
> conjuntos disjuntos `P,R`, elegidos simultaneamente, tales que `G[P union R]` tiene todos los
> grados congruentes modulo 4 y `|P union R|>=|cluster|/polylog(n)`.

Probar este lema en el nivel `2->4`, con constantes uniformizables, es el siguiente paso de mayor
valor para la demostracion asintotica.

## 3. Plan principal

### Fase 1: congelar el teorema suficiente

El objetivo global es el siguiente enunciado, que es suficiente pero no se conoce que sea
equivalente a #82:

> **Ascenso diadico uniforme.** Existe una constante `A>0` tal que para todo grafo `G` de orden
> `n` y toda potencia de dos `q`,
> `M_{2q}(G) >= M_q(G)/(log n)^A`.

Escribir formalmente la implicacion antes de atacar el lema. Con `L=(log n)^A`, Gallai da
`M_2>=n/2` y la iteracion da `M_{2^k}>=n/(2L^{k-1})`. En el primer cruce diadico `q`, el nivel
anterior satisface `M_{q/2}>q/2`, luego `M_q>q/(2L)`. La cota iterada situa el cruce en
`q=n^{Theta(1/log log n)}` y por el criterio terminal
`F(G)>=n^{Theta(1/log log n)}/polylog(n)=omega(log n)`.

**Precision sobre monotonicidad.** No se debe afirmar que `M_q` decrece para modulos arbitrarios.
La inclusion segura es `M_q(G)>=M_{2q}(G)`, porque congruencia modulo `2q` implica congruencia
modulo `q`. Toda la prueba debe formularse sobre la escalera diadica `2,4,8,16,...` y usar el
primer cruce diadico.

### Fase 2: atacar solamente `2->4`

No intentar aun `q=8` ni MD completa. El objetivo intermedio es

`M_4(G) >= n/polylog(n)`.

Aplicar la dicotomia exacta de Ferber-Krivelevich y escribir por separado las dos ramas:

1. Rama `|L|` grande: completar la prueba con triples privados y verificar los invariantes que
   producen la perdida polilogaritmica.
2. Rama `|L|` chica: encontrar un subconjunto mod-4 grande en los clusters casi-gemelos.

Separar dos objetivos que no deben mezclarse:

> **Objetivo local.** Para cada cluster pertinente `C` de FK,
> `M_4(G[C]) >= |C|/polylog(n)`.

> **Objetivo de ensamblaje.** Los clusters útiles cubren masa suficiente y sus soluciones locales
> pueden combinarse perdiendo a lo sumo un factor polilogaritmico.

El ensamblaje debe verificar, no asumir, la masa total cubierta y las aristas entre clusters. Si
no hay aristas cruzadas, las soluciones locales pueden unirse una vez igualado su residuo comun;
seleccionar uno de los cuatro residuos cuesta como maximo un factor 4. Una salida local siempre
de residuo cero evitaria incluso esa perdida.

Para cada cluster casi-clique `C`, pasar al grafo de defectos `H=complemento(G[C])`. Para todo
`S` incluido en `C` y todo `v` en `S`,

`deg_{G[S]}(v)=|S|-1-deg_{H[S]}(v)`.

El termino `|S|-1` es comun, luego `G[S]` es 4-modular si y solo si `H[S]` es 4-modular. La
pregunta local se convierte en entender la estructura adicional que FK impone sobre `H`, mas
alla de una cota de grado maximo. Un matching, un ciclo o un grafo disperso pueden tener rango
lineal; por tanto `casi-clique` no implica por si solo `rango bajo`.

### Fase 3: seleccion conjunta en la rama casi-gemela

1. Completar la verificacion independiente HiGHS/CBC/Z3 del contraejemplo candidato con `P`
   fijado. Si se confirma, registrar matriz, semilla y hash como resultado negativo.
2. Abandonar como objetivo el lema "todo `P` se extiende". Reemplazarlo por seleccion conjunta
   de `P` y `R`, incorporando todas las hipotesis del cluster FK y no solo el grado maximo del
   complemento.
3. Buscar la hipotesis estructural minima que elimina los contraejemplos. Cada formulacion debe
   sobrevivir busqueda adversarial antes de intentar su demostracion.

El CSP exacto usa variables `x_v` en `{0,1}` y un residuo comun `c`:

`x_v=1  =>  sum_{u en N_H(v)} x_u = c (mod 4)`.

El objetivo adicional es `sum_v x_v >= m/polylog(n)`. No es un sistema fijo de ecuaciones para
todos los vertices: el soporte de `x` decide cuales restricciones estan activas. Al descomponer el
grado como `L_v(x)+2Q_v(x)`, el factor de activacion `x_v` conserva la autorreferencia y puede
elevar el grado algebraico; no debe desaparecer en la formulacion teorica.

Hay una tension real: fijar `P` conserva un sistema cuadratico pero la extension universal parece
demasiado fuerte; elegir todo el soporte simultaneamente evita ese requisito pero la activacion
puede producir terminos cubicos. Una formulacion intermedia plausible es contar pares `(P,R)` o
probar que una proporcion positiva de nucleos pertenecientes a una familia estructurada admite
absorcion.

### Fase 4: dicotomia rango-estructura

Escribir las condiciones mod 4 como

`deg_U(v) mod 4 = L_v(x) + 2 Q_v(x)`.

Separar dos casos:

1. **Rango cuadratico alto.** Usar Fourier/sumas de Gauss para contar selecciones conjuntas que
   satisfacen las congruencias. El conteo debe controlar tambien el peso de `x`, para garantizar
   un conjunto de orden al menos `m/polylog(n)` y no solamente una solucion no vacia.
2. **Rango cuadratico bajo.** Probar un teorema inverso: una combinacion de rango bajo de los
   `Q_v` debe forzar dependencia entre vecindarios, clases grandes de casi-gemelos o un cociente
   donde la reduccion por multiplicidad y Gallai sean aplicables.

La meta es una alternativa demostrable:

`anticoncentracion de alto rango` **o** `estructura casi-gemela explotable`.

Esta dicotomia es por ahora una arquitectura, no un lema. Sus dos riesgos principales son:

- El rango alto debe garantizar una solucion **grande**, no solamente una solucion no vacia.
  Conviene estudiar un conteo con peso, por ejemplo un generador que registre `|x|`.
- El rango bajo de una combinacion de formas cuadraticas no implica automaticamente clases de
  gemelos. Hace falta un teorema inverso que convierta rango bajo en pocos patrones vecinales,
  un cociente controlable o multiplicidades aprovechables.

La negacion de la hipotesis de alto rango requiere cuidado. Si el argumento de Gauss pide rango
alto para toda combinacion no vacia `Q_T=sum_{v en T}Q_v`, su negacion solo afirma que existe un
`T` con rango bajo. Ese certificado puede aparecer por cancelacion sin comprimir toda la familia.
El objeto a estudiar para ese `T` tiene forma aproximada `A^T D_T A` sobre `F_2`, con correccion
diagonal; sus entradas cuentan modulo 2 vecinos comunes dentro de `T`. Un objetivo inverso mas
plausible es: rango bajo para un `T` combinatoriamente relevante implica pocos perfiles de
incidencia respecto de `T` despues de eliminar una fraccion controlada.

Para rango alto, la salida correcta es un conteo positivo en una rebanada de Hamming
`|x|=r`, idealmente `r` cercano a `m/2` o al menos `m/polylog(n)`. Las herramientas candidatas
son Fourier sobre la rebanada, polinomios de Krawtchouk, comparacion Bernoulli-hipergeometrica o
un segundo momento de soluciones de peso fijo.

Antes de usar esa maquinaria, intentar una ruta mas simple: si el argumento produce al menos
`2^{m-O(k)}` soluciones y todos los vectores de peso menor que `rho*m` suman a lo sumo
`2^{H(rho)m}`, entonces la desigualdad `m-O(k)>H(rho)m` obliga a que exista una solucion de peso
al menos `rho*m`. Fourier en una rebanada queda como segunda opcion si el conteo total no basta.

Para rango bajo, no exigir inmediatamente gemelos exactos. Una salida inversa suficiente seria:
despues de eliminar una fraccion controlada quedan pocos patrones de vecindarios, dimension baja
del espacio generado por las filas, neighborhood diversity acotada, un cociente pequeno o un
blow-up aproximado. A partir de ahi, la cadena deseada es
`cociente -> Gallai -> multiplicidad -> absorcion de defectos`.

### Fase 5: protocolo computacional para cada lema

1. Comparar el modelo con fuerza bruta en tamanos pequenos.
2. Buscar contraejemplos sin timeout en familias aleatorias, por bloques y casi-cliques.
3. Verificar toda infactibilidad decisiva con dos formulaciones independientes.
4. Formular el lema solo despues de que sobreviva la busqueda minimizante.
5. Intentar la prueba teorica recien entonces.

### Fase 6: uniformidad

Una vez cerrado `2->4`, reemplazar `Z_4` por `Z_{2q}`, identificar el siguiente bit del grado y
verificar que las perdidas no crezcan exponencialmente con `q`. La teoria de suma cero puede ser
parte del mecanismo, pero no resuelve por si sola la autorreferencia inducida.

### Decision operativa

Concentrar el esfuerzo teorico en una sola pregunta:

> ¿Puede probarse `M_4(G)>=n/polylog(n)` mediante una dicotomia entre rango cuadratico alto y
> estructura casi-gemela?

Pausar como lineas principales el aumento de muestras aleatorias, la busqueda de la constante
optima de MD, el ascenso a `q=8` y la extension de nucleos `P` arbitrarios.

La busqueda `N_{>=7}>=31` queda como proyecto computacional secundario: puede producir un
resultado publicable, pero no debe desplazar el ataque a la cota inferior asintotica.

### Proxima accion unica

Extraer linea por linea las hipotesis, construcciones intermedias y salida exacta del Lema 2.5 de
Ferber-Krivelevich. A partir de esa estructura completa, formular el lema minimo `2->4` necesario
para sus clusters. No iniciar otra busqueda teorica hasta saber exactamente que entrega FK y que
conclusion de rango-estructura bastaria para cerrar esa rama.

La extraccion debe producir una tabla con: tamano de cluster, fraccion cubierta, aristas entre
clusters, grado interno minimo, diferencia simetrica de vecindarios, si esas vecindades son
internas o globales, numero de patrones, conjuntos excepcionales, residuo producido, dependencia
en `beta` y posibilidad de tomar `beta=beta(n)`. El resultado de esa lectura decide la ruta:

1. **Pocos tipos vecinales:** usar cociente, Gallai, multiplicidad y absorcion.
2. **Defectos dispersos de rango alto:** usar muchas soluciones y extraer una grande por entropia
   o por Fourier de peso fijo.
3. **Defectos arbitrarios de grado pequeno:** la ruta rango-estructura pierde fuerza; reconsiderar
   la rama mediante anticoncentracion global, regularizacion aleatoria o una descomposicion distinta.

## 4. Objetivo computacional independiente

Buscar un grafo en `R_{>=7}(30)` mejoraria `N_{>=7}>=30` a `N_{>=7}>=31`. Se descargo la muestra
publica de un millon de grafos de orden 29 y se implemento un extensor por generacion incremental
de cortes. El prototipo coincide 28/28 con fuerza bruta en instancias pequenas, pero necesita
mas optimizacion antes de recorrer la muestra completa. Este objetivo es publicable si tiene
exito, pero no sustituye el ataque a la cota inferior asintotica.

## 5. Reglas de evidencia

- `F(G)=k` para un grafo concreto solo implica `f(n)<=k`.
- Un incumbent verificado bajo timeout es una cota/testigo, no un optimo.
- `prob.status=Optimal` de PuLP no basta: exigir `prob.sol_status=LpSolutionOptimal`.
- Toda infactibilidad decisiva debe reproducirse con una formulacion independiente.
- Todo proceso largo se ejecuta desacoplado, con log, checkpoint y PID.
