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
- En hosts `G(n,1/2)`, `|P|=8` y `|P|=10` fueron factibles 8/8 a razones 9 y 12.
- En un casi-clique sintetico de orden 80 con `Delta(complemento)=12`, HiGHS declaro infactible
  la extension de un nucleo `P` fijado. Es un contraejemplo candidato hasta que CBC y Z3 cierren,
  pero esta fuera del regimen de los nucleos FK extraido abajo.
- Los valores de `F(G)` hallados por busqueda son propiedades de grafos concretos; no determinan
  por si solos `f(n)`.

## 2. Hueco exacto para Erdős #82

La extraccion de FK localiza nucleos densos, pero una reduccion exacta de dilucion muestra que no
son un subproblema mas facil. Para cualquier grafo `J`, el complemento de 21 copias de `J` mas un
aislado es un unico nucleo FK valido: tiene centro universal, cap `10/171`, `L=0` y su `M_4` es
`21M_4(J)+O(1)`. Por tanto el lema local FK equivale, salvo constantes y polilogaritmos, al
objetivo general

`M_4(G) >= n/polylog(n)`.

Basta probarlo para grafos conexos sin perdida: si un grafo es desconectado, su complemento es
conexo y tiene el mismo `M_4`. La construccion de 21 copias ya produce un grafo `H` conexo, asi que
conectividad sola no elimina la dilucion. El hueco exacto ya no es geometrico; es convertir el
certificado dual de fallo de absorcion (un corte de paridad de trazas) en un testigo modular grande.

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

La dicotomia FK sigue explicando mecanismos, pero no reduce la dificultad asintotica:

1. Rama `|L|` grande: completar la prueba con triples privados y verificar los invariantes que
   producen la perdida polilogaritmica.
2. Rama `|L|` chica: la dilucion de 21 copias contiene el problema general completo.

Separar dos objetivos que no deben mezclarse:

> **Objetivo local.** Para cada nucleo `R_i` de FK,
> `M_4(G[R_i]) >= |R_i|/polylog(n)`.

> **Objetivo de ensamblaje.** Los nucleos utiles tienen masa total suficiente y sus soluciones
> locales pueden combinarse perdiendo a lo sumo un factor constante.

La extraccion de la fuente primaria verifica este ensamblaje. FK produce bloques `U_i` disjuntos
y anticompletos que cubren `V_2`, con `|V_2|>=n/14` y `|U_i|<=39|R_i|/20`. Por tanto los nucleos
`R_i` son anticompletos y suman al menos `10n/273`. Las soluciones locales pueden unirse una vez
igualado su residuo; seleccionar uno de los cuatro residuos cuesta como maximo un factor 4. Una
salida local siempre de residuo cero evitaria esa perdida.

Para cada nucleo `R_i`, pasar al grafo de defectos `H=complemento(G[R_i])`. Para todo `S` incluido
en `R_i` y todo `v` en `S`,

`deg_{G[S]}(v)=|S|-1-deg_{H[S]}(v)`.

El termino `|S|-1` es comun, luego `G[S]` es 4-modular si y solo si `H[S]` es 4-modular. La
fuente primaria da que `H` tiene un vertice aislado y
`Delta(H)<(10/171)(|R_i|-1)`. No da pocos patrones vecinales. Un matching, un ciclo o un grafo
disperso pueden tener rango lineal; por tanto grado maximo pequeno no implica rango bajo.

### Fase 3: seleccion conjunta y trazas

1. La auditoria CBC del contraejemplo con `P` fijado fue detenida despues de casi dos dias: el
   ejemplo esta fuera del regimen FK y solo prueba un lema de extension mas fuerte que ya no es el
   blanco.
2. Abandonar como objetivo "todo `P` se extiende". Elegir soporte y conjunto borrado
   simultaneamente; en formulacion de borrado, los vertices absorbentes no sobreviven y no generan
   una self-layer.
3. Usar el certificado exacto de RHdQ: para un nucleo fijo, o las trazas disponibles generan
   `F_2^P/<1>` y corrigen el siguiente bit, o existe un conjunto par `Y` que intersecta toda traza
   disponible con paridad par pero detecta el defecto objetivo.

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
   `Q_v` debe forzar dependencia entre vecindarios, clases grandes de perfiles repetidos o un cociente
   donde la reduccion por multiplicidad y Gallai sean aplicables.

La meta es una alternativa demostrable:

`anticoncentracion de alto rango` **o** `estructura de rango bajo explotable`.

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
2. Buscar contraejemplos sin timeout en familias con centro universal y cap `10s/171`.
3. Verificar toda infactibilidad decisiva con dos formulaciones independientes.
4. Formular el lema solo despues de que sobreviva la busqueda minimizante.
5. Intentar la prueba teorica recien entonces.

### Fase 6: uniformidad

Una vez cerrado `2->4`, reemplazar `Z_4` por `Z_{2q}`, identificar el siguiente bit del grado y
verificar que las perdidas no crezcan exponencialmente con `q`. La teoria de suma cero puede ser
parte del mecanismo, pero no resuelve por si sola la autorreferencia inducida.

### Decision operativa

Concentrar el esfuerzo teorico en una sola pregunta:

> En un grafo conexo, ¿puede convertirse todo corte de paridad que obstruye la absorcion por
> trazas en un testigo 4-modular de orden `n/polylog(n)`?

Pausar como lineas principales el aumento de muestras aleatorias, la busqueda de la constante
optima de MD, el ascenso a `q=8` y la extension de nucleos `P` arbitrarios.

La busqueda `N_{>=7}>=31` queda como proyecto computacional secundario: puede producir un
resultado publicable, pero no debe desplazar el ataque a la cota inferior asintotica.

### Extraccion FK completada, barrera de dilucion y proxima accion unica

La extraccion linea por linea esta en `documentos/extraccion_lema_2_5_FK.md`. El resultado corrige
la geometria operativa anterior:

1. Los bloques `U_i`, no los nucleos, cubren `V_2`; son disjuntos y anticompletos, pero no son
   familias sinteticas de casi-cliques.
2. Cada `U_i` contiene un nucleo `R_i` con centro universal y
   `Delta(complemento(G[R_i]))<(10/171)(|R_i|-1)`.
3. Los nucleos son anticompletos y su masa total es al menos `10n/273`.
4. Las cercanias de vecindarios usadas por FK son globales; no acotan el numero de patrones.
5. La prueba publicada fija `beta=1/20`; no permite `beta(n)->0` sin una reparametrizacion nueva.
6. La rama de baja degeneracion del complemento se cierra por coloreo: o queda un core lineal de
   grado minimo polilogaritmico, o hay un independiente de orden `n/polylog(n)`.
7. La dilucion con 21 copias demuestra que incluso el core restante equivale al problema `M_4`
   general; las desigualdades globales FK tampoco fuerzan expansion de trazas.

El certificado dual de RHdQ no induce por si solo una descomposicion: con un nucleo de cuatro
vertices y solo dos excepciones, la cola restante puede inducir un grafo arbitrario. La proxima
accion unica es el **lema conjunto de borrado total**: partir del conjunto todo-par de Gallai y
elegir simultaneamente el soporte final `P` y toda su cola `T`. Como se borra `T` completo, no hay
self-layer; el objetivo exacto es anular `[2b_A|_P-rho_T]` en `(Z/4Z)^P/<1>` con
`|P|>=n/polylog(n)`.

La enumeracion exhaustiva de todos los hosts todo-par hasta orden 7 descarto dos restricciones
auxiliares: exigir un corte Gallai adicional puede dejar cero soportes no vacios, y exigir cola
completamente emparejada por trazas puede reducir el mejor soporte a uno. El numero total de
soluciones tampoco aparece exponencial en el peor caso pequeno.

La apertura actual es una identidad de Fourier ponderada para el soporte conjunto. Su termino
principal es `(1+z/4)^n` y las variables fuera del soporte del caracter se factorizan. Si la suma
normalizada de errores es menor que `1/2`, para `z=1` se fuerza una salida de tamano
`rho n` para todo `rho<0.058616`. El siguiente ataque es una dicotomia entre error Fourier pequeno
y un caracter grande que produzca estructura combinatoria util. La magnitud normalizada exacta es
`5^{-|T|}(sqrt(17)/5)^{k_1+k_3}(3/5)^{k_2}`. El lema inverso suficiente pide convertir cualquier
caracter con magnitud al menos `1/[2(4^n-1)]` en un soporte `n/polylog(n)`.

El barrido `fk_core_m4.py` termino sin errores. Para `s=40,60,80`, las razones verificadas fueron
respectivamente `(0.800,0.750,0.700)`, `(0.600,0.600,0.667)` y
`(0.525,0.600,0.575)`. Todos son incumbentes bajo timeout (`optimal=False`), no optimos.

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
