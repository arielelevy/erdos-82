# Erdős #82 · Qué atacar después de las olas 0–2

14/12/2026 · Ola 3 · Objetivo `c540774bdffb7e3a04fd420b` · Sesión `01a27719`.
Análisis en papel, una ronda. Sin ejecución ni revisión independiente de las propuestas.

**Abierto.** #82. Priorizaría el triángulo con signos libres para decidir una barrera
concreta de B y las sumas modulares para trabajar directamente sobre el primo diverso.
El primer camino puede cambiar el diagnóstico de un método. El segundo apunta a la
construcción de un regular y todavía deja dos condiciones de grado sin resolver.

**Condicional.** Para `erdos4` priorizaría la reproducción independiente de G en los
casos autorizados. No pediría aún `reverificar_qa`. El verificador de B sigue apuntando a
`erdos3` y depende de registros originales. Ningún camino necesita ocupar 80 núcleos.

## 1. Qué afirmación falta

**Probado en el repo, con revisión de un agente.** Uso [olas 0–2](../../../documentos/caminos_nuevos_2026-12-14.md),
[revisión de (P), §3.4](GATE_P.md) y [tanda 2 de MAPA](../../../MAPA.md).
Sea `w(H)` el máximo entre 2 y los órdenes de sus cocientes primos. Para un grafo X de
orden m y `0 < δ < 1`, defino

    dδ(X) = min{|E(X) △ E(H)| / m² : V(H)=V(X), w(H) ≤ m^(1−δ)}.

Se cuentan pares no ordenados. Si la clase es vacía, el mínimo vale infinito.
Todos los logaritmos son naturales salvo indicación. F es el máximo orden de un inducido regular.

- Para todo K positivo existen C y N tales que si `n ≥ N` y `F(G) ≤ K ln n`, hay un
  cociente primo Q de G, inducido eligiendo representantes, con
  `m = |Q| ≥ n exp(−C√ln n)` y `F(Q) ≤ F(G)`. F2 ya daba `m ≥ n^(1/5)`, suficiente para
  la reducción. La vía de F1 §4 conserva su etiqueta.
- Para todo K positivo y todo δ fijo en (0,1) existen ε positivo y N tales que
  `n ≥ N, F(G) ≤ K ln n ⇒ dδ(G) ≥ ε`. También en Q, aplicando de nuevo (P) con
  `2K` para n grande. La distancia en G por sí sola no se hereda al restringir.
- Precisión para la cabecera del mapa. Con `h=o(n²)` ediciones, en H editado se obtiene
  `w(H)=n^{1−o(1)}`. Si `L=ln(n/w(H))→∞` y `D=ln(n²/h)`, (P) da
  `L min(L,D)=O_K(ln n)`. La tasa `L=O_K(√ln n)` se deduce para `h=0` o con
  `D=Ω(√ln n)`. Si D crece más despacio esa tasa no se sigue de la desigualdad.
  Tampoco se puede trasladar automáticamente a G el cociente de H.

**Reducción exacta.** El siguiente blanco es **equivalente a #82**.

    Para toda sucesión de grafos primos Q_j de órdenes m_j → ∞ que satisfaga
      ∀δ∈(0,1) ∃ε>0 ∃j₀ ∀j≥j₀   dδ(Q_j) ≥ ε,
    se tiene
      ∀A>0 ∃j₁ ∀j≥j₁             F(Q_j) > A ln m_j.

#82 lo implica por restricción. Si falla #82 hay un solo K y órdenes arbitrariamente
grandes con `F(G) ≤ K ln n`. Los Q anteriores satisfacen toda la premisa y violan la
conclusión con `A=2K`. Basta **un** cociente grande por entrada. No se exige que
todos sean grandes ni un ε uniforme en δ.

**Reducción · filtro.** En `kG` (k fijo), `Ḡ`, `G ⊔ Ḡ` y `G ⊔ (G ∨ G)` las cotas
superiores de F son respectivamente `kF(G), F(G), 2F(G), 3F(G)`. Unión y unión completa
sólo agregan capas paralelas o serie. Complementar conserva módulos y distancia y
complementa los cocientes. Las cuatro operaciones preservan el núcleo primo salvo
copias y complemento. Tampoco alcanza un injerto pequeño como en [E₀](RAMA_E.md).
Por eso el blanco completo no cuenta como camino intermedio. En lo que sigue se
pide un certificado local adicional, una barrera de un método o una conclusión parcial.
No se presupone que alguno cubra todos los primos difíciles.

## 2. Cuatro primeros lemas y cortes previos

**Abierto.** Son propuestas, sin acreditar resultados nuevos. Los cortes se fijan acá
antes de cualquier ataque. Se toman como antecedentes [el cruce](CRUCE.md) y las
lluvias de [Astra](LLUVIA_astra.md) y [Claude](LLUVIA_claude.md).

### T · B asimétrico. ¿La barrera de las parejas necesita una clique grande?

**Abierto · primer lema.** Para todo entero `m≥5`, tomar `L=⌈log₂ m⌉`, `n=2mL`,
los bloques ordenados `+1,−1,…,+m,−m`, el corrimiento final y el índice prohibido
`v=+1` del primer bloque de [B₀, ataque 2](LLUVIA_astra.md). Conservar la diagonal +1,
la entrada −1 de cada +r a −r y las entradas externas −1. En el triángulo superior
entre rangos `r<s` del bloque j poner

    Δ[(r,a),(s,b)] = a b σ(j,r,s),     a,b ∈ {+1,−1},     σ(j,r,s) ∈ {+1,−1}.

Lo demás es cero. En G cada signo no nulo fuera de la diagonal prescribe arista
para +1 y ausencia para −1. Los pares sin signo en ambos sentidos quedan libres.
Es el [modelo de B, §3.2](../../../documentos/objetivo_2026-11-13/B/FILTRO_2.md)
con `B=J−I−A_G+Δ`. Sea M el máximo tamaño de I sin v con todas las sumas de fila
y columna de `Δ[I,I]` iguales a un mismo entero.

1. ¿Para **toda** elección de σ se conservan los márgenes nulos, `h=n²/(2L)+n` y `M=L`?
2. ¿Existe C absoluto tal que para cada m suficientemente grande **alguna** elección
   de σ y de pares libres da además `hom(G) ≤ C ln n`?

**Reducción · mecanismo a revisar.** Cada cuadro firmado de dos por dos tiene márgenes
nulos. Para la exclusión mirar sólo paridades. En un bloque con k elegidos, la suma
de fila más columna en cada elegido impone `e ≡ k+1 (mod 2)`, donde e indica si
también se eligió su pareja externa. Revisar el segundo lugar cuando k es impar
y ambos órdenes alternados cuando k es par. En particular hay que controlar el orden
que comienza en negativo, con el salto final de un rango. Para la segunda pregunta
probar primer momento en transversales de rangos, eligiendo signos y pares libres
independientes. Una pareja externa prescrita por vértice cuesta a lo sumo un
emparejamiento de restricciones.

**Condicional · alcance.** Rompería la esperanza de rescatar las parejas sólo por
`hom(G)=O(ln n)`. Cada cuadro entre rangos sigue siendo un emparejamiento en G.
Un bloque entero induce grado `m−1` y orden `2m` en una copia intacta. Por eso
este ensayo no refuta B₁, Q₀ ni TR. TR equivale a la implicación `Q₀ ⇒ #82`
y no prescribe una construcción. Sólo si se intenta vía estas dos copias hay que
controlar también rectángulos con lados distintos. Las cuatro operaciones no
proporcionan esta completación orientada.

**Abierto · refutación barata y corte.** Una instancia válida con `|I|>L` mata 1.
Una solución sólo módulo dos mata el argumento de paridad si no levanta a enteros.
Para negar 2 hace falta que el mínimo de `hom(G)/ln n` sea no acotado en una
subsucesión. Cortar al resolver ambas preguntas o en la tercera ronda.
Si sólo sale 1, registrar la extensión de B₀ sin afirmar nada sobre hom.

### P · Patrones de B₂ dentro del primo, sin exigir dos copias

**Abierto · primer lema.** Fijar `0<γ<1`. En cualquier primo Q de orden m tomar
`N≥m^γ` pares disjuntos, todos aristas o todos no aristas. Entre dos pares mirar
el cuadro de adyacencia de dos por dos. Sea D el grafo de cuadros que **no** son
emparejamientos perfectos. Sea H su subgrafo de cuadros que no tienen las cuatro
sumas de fila y columna iguales. Poner `ρ=max(1/N,2|E(D)|/N²)`.
Para todo entero `2≤b≤N/8` suponer

    ∀U⊆[N] con |U|≥N/8,   α(H[U]) ≥ b.

¿Existen c positivo y N₀ absolutos tales que para toda instancia con `N≥N₀`
hay una unión regular de al menos `c ln b / (ρ ln(e/ρ))` pares completos?

**Reducción · utilidad.** El régimen que agrega algo es
`ln b ≫ ρ ln(e/ρ) ln N` (cociente tendiendo a infinito), en particular b polinomial
y `ρ→0`. Bajo F chico obligaría a encontrar una parte lineal con poca independencia
en H o a descartar esa densidad de conflictos. Los cuadros de H pueden romper la
simetría entre las puntas. A diferencia de B₂, ni siquiera se exige que las dos
capas iniciales induzcan el mismo grafo. Ninguna de las cuatro operaciones garantiza
una familia así dentro del primo. El complemento intercambia cuadros vacíos y llenos.

**Condicional · herramienta.** Reutilizar [B₂ §3](RAMA_B2_refutacion.md) y
[F₀ §1](RAMA_F.md). Tras el filtro de grado en D y de patrón corto, extraer
los b independientes de H **antes** del palomar, mientras quedan N/8 candidatos.
Presupuestar `r≈1/(64ρ)` bloques y `t≈ln b/(8 ln(e/ρ))` pares por bloque, con
piso mínimo 1. En la clase común quedan tres colores de grado 0, 1 o 2.
Borrar el patrón común hacia atrás. Entre bloques queda grado 1 por par y dentro
hay que uniformar color y tamaño. La independencia global de H sola no habilita
el paso en cada residuo.

**Abierto · refutación barata y corte.** Probar primero D concentrado en cliques
con H vacío y luego el triángulo de B₀, donde cada bloque es clique de H y
`α(H)≤L`. Este último controla la necesidad de la hipótesis, no la contradice.
Refuta el lema una sucesión admisible con máximo de pares regulares
`o(ln b/(ρ ln(e/ρ)))`. Cortar si se necesita simetría global, exigir ya un regular
grande en el cociente o perder toda ganancia en el régimen indicado. No abrir una
búsqueda de parejas en todo primo sin una fuente de existencia.

### V · Cuántas filas pueden tener muchos vecinos cercanos

**Abierto · primer lema.** Para toda sucesión de grafos X de orden m y parámetros
`b→∞` entero, `0<θ<α≤1`, con `αm/b→∞` y `θ/α→0`, sea

    B(x) = {y : |N_X(x) △ N_X(y)| ≤ θm}.

Si al menos `αm` centros tienen `|B(x)|≥b`, ¿vale eventualmente, con c absoluto,

    F(X) ≥ c ln b · min{ln(αm/b), ln(α/θ)} ?

**Reducción · utilidad.** En un primo con `F≤K ln m`, tomar `u=ln m`,
`b=⌈exp(u^(2/3))⌉`, `α=exp(−√u)`, `θ=exp(−2√u)`. El producto es de orden
`u^(7/6)`. Quedarían menos de `αm` centros excepcionales **en todo X**, con
umbral subpolinomial de vecinos cercanos. La distancia se mide en X. Al quitar
centros no se garantiza la separación en el inducido restante.

**Condicional · herramienta y filtro.** [GATE_P §3.1](GATE_P.md) registra
Bukh–Sudakov, lema 2.2 y observación, y NST, teorema 2.2. Para parámetros fijos dan
separación lineal en un inducido lineal de un grafo Ramsey. No autorizan hacer
tender el exponente de excepciones a cero manteniendo la constante. Aquí se
sacrifica radio y se cuenta la masa mala con parámetros móviles mediante
[E₁ §2](RAMA_E.md) y la cuenta de discrepancias de [A₁](RAMA_A1.md).
Ensayar centros maximales a distancia mayor que `2θm`, reservar sus bolas disjuntas
y asignar los demás centros a distancia a lo sumo `2θm`. Partir en grupos de
tamaño entre b y 2b. Falta justificar el costo total de convertir cada cruce en
un bit, normalizado por la masa retenida al cuadrado. El lema es finito en sus
parámetros y no promete nada cuando las bolas son chicas. Copias en cantidad fija
no dan por sí solas b filas cercanas.

**Abierto · refutación barata y corte.** Atacar con bolas que comparten casi todos
los vecinos, una celda gigante y los emparejamientos invertidos de A₀. Un fallo
del empaquetado no refuta la desigualdad. La refuta un cociente F sobre el producto
que tienda a cero. Cortar tras obtener la desigualdad o si sólo sobreviven exponentes
fijos en un inducido lineal. No presentar como mejora de NST en el mismo radio.

### R · Sumas de vecindades con cardinalidad fija en el primo diverso

**Abierto · primer lema.** Para cada C positivo, ¿existen `c,A>0` y `m₀` tales
que todo grafo X de orden `m≥m₀` con `hom(X)≤C ln m` contiene un inducido Y de
orden `l≥cm` con la siguiente propiedad? Para cada primo `3≤p≤√ln l`, poner
`k=⌊c ln l/ln p⌋`, `t=⌈A p² k ln p⌉`. Al menos una fracción `1−l^(−1/4)`
de las k-tuplas ordenadas distintas `S=(x₁,…,x_k)` de Y cumple

    ∀z∈𝔽_p^k ∃T⊆Y∖S, |T|=t,   |N_Y(x_i)∩T| ≡ z_i (mod p) para todo i.

Se identifica S con su conjunto al restarlo. La fracción se pide por p.
El primer control es `p=3`. En el primo de §1 la hipótesis sobre hom es necesaria
bajo F chico. El lema también tendría contenido en grafos Ramsey con F grande.

**Condicional · herramienta.** Usar la diversidad **dentro** de Y de Bukh–Sudakov
en la forma de NST con exponente fijo, por ejemplo 1/4. Exponer las filas de S
en orden. Hay a lo sumo `p^k` combinaciones afines de las anteriores contando
el término constante en el paso más largo. Una bola estrecha en torno a cada
combinación sólo puede capturar pocas filas binarias por diversidad. El blanco
intermedio es que toda combinación lineal no trivial quede lejos de cada constante,
incluso al excluir S. Intentar entonces inversión de Fourier para t columnas
uniformes, con contracción `1−Ω_C(1/p²)` por carácter. Comparar el error de
repetición `O(t²/l)` con la masa por objetivo `p^(−k)` antes de extraer un conjunto.
No se supone independencia de aristas del grafo.

**Reducción · alcance.** Con `z_i=d−deg_S(x_i)` se corregirían los grados de S
módulo p. Falta pasar a igualdad entera y controlar los grados del lado T.
El lema no exige que T sea regular ni promete extender todo S, a diferencia de
una regla puntual vulnerable al injerto. No da la barrera de orden creciente
de [ZS](../../../documentos/objetivo_2026-11-13/C/INFORME.md) por resuelta.
La escala k sigue siendo a lo sumo logarítmica.

**Abierto · refutación barata y corte.** Buscar primero dependencias afines módulo
3 en matrices de filas separadas. Un carácter constante en las columnas exteriores
excluye residuos para ese S y t. Una sola tupla excepcional no alcanza. Para
refutar el lema hay que exceder la fracción permitida en **todo** Y elegible para
constantes arbitrarias y órdenes no acotados. Cortar en tres rondas si sólo se
obtiene rango, cardinalidad variable o un único residuo. Registrar aparte el caso
de primo fijo si no hay uniformidad.

## 3. Ranking para tres rondas

**Condicional.** Probabilidad cualitativa de modificar el diagnóstico del mapa,
incluido descartar un método. Tiempos de análisis estimados para una sesión,
sin ejecución ni revisión independiente. Cada fila incluye el corte y la evidencia
que falta. Los tiempos no son mediciones.

| Orden y pregunta | Viabilidad y tiempo | Motivo y corte | Qué falta ejecutar o documentar |
|---|---|---|---|
| 1 · T. ¿Puede quedar `M=L` con `hom(G)=O(ln n)`? | Alta, 1–2 rondas, 30–60 min | La paridad no ve σ y los cuadros liberan signos. Cortar con testigo contrario o al separar definitivamente hom de M. | Argumento de paridad y primer momento. Sólo si hay duda, control nuevo de §4.2. |
| 2 · P. ¿Alcanza independencia local de H para recuperar el factor de B₂? | Alta, 1–2 rondas, 40–75 min | La selección se hace con masa lineal antes del palomar. Cortar si exige simetría global o pierde la ganancia. | Cerrar constantes, redondeos y recorte simultáneo. Ningún programa pendiente. |
| 3 · R. ¿Se realizan todos los residuos con tamaño fijo para casi toda tupla? | Media, 2–3 rondas, 60–120 min | Entra al núcleo diverso sin pedir parejas. El error debe ser menor que la masa de un residuo. Cortar si queda sólo rango o tamaño variable. | Cota por carácter y control uniforme de repeticiones. Ningún programa pendiente. |
| 4 · V. ¿Cuánto puede pesar la cola de bolas grandes a radio decreciente? | Alta para el cálculo, media-baja para cambiar el mapa, 1–2 rondas, 30–60 min | E₁ ya contiene buena parte del mecanismo. Cortar si no mejora el régimen de parámetros fijos. | Justificar cobertura y costo cruzado para α decreciente. Ningún programa pendiente. |

## 4. Qué vale la pena hacer en `erdos4`

### 4.1 Lista de comprobaciones de QA · PENDIENTE-VM

**Medido** siempre refiere a registros anteriores. **Condicional** identifica
estimaciones y requisitos para una eventual migración. No consulté la VM ni
comprobé que tenga las dependencias o los archivos. Rutas de programas relativas a
[`codigo/objetivo_2026-11-13/`](../../../codigo/objetivo_2026-11-13/).
La regla de no medir F ni h₁ a `m≤64` excluye nuevas curvas y mediciones.
Los recálculos históricos que sí evalúan F se describen sólo para decisión de la
coordinadora. Si la restricción se mantiene para ellos, dejar B y el programa
completo de G pendientes. C se puede comprobar por separado sin medir F.

1. **G · reproducción independiente.** [`G/gate_g.py`](../../../codigo/objetivo_2026-11-13/G/gate_g.py)
   usa biblioteca estándar y `int.bit_count` (Python ≥3.10). **Condicional.** El
   archivo matemático sirve tal cual en Linux. Su cabecera conserva el destino anterior.
   El modo liviano revisa cuatro cuentas de A4, W5, W6 y el host de C, el testigo
   `p=19, ±{2,4,5}` (grado 3, máscara 11114, máximo 8), el vector de los 14 borrados
   de un grafo (14,6) y mínimos circulantes en 5, 7, 11 y 13. El control de 33.867
   sólo suma cantidades de grafos. `--pesado` incluye todo lo anterior y agrega los
   mínimos circulantes en 17 y 19, ambos esperados en 8. Acumula diferencias y sale
   con código 1 si hubo alguna. No prueba el teorema A, los mínimos generales en
   13 y 14 ni los circulantes en 23, 29 y 31.
   **Medido.** [QA-2](../../factory/0708e800e074-ola-4-qa-2.md) registró 36 controles
   correctos en segundos, en local, excepción sin acreditar. **Condicional.** Estimo
   segundos para el liviano y 0,5–3 min en un núcleo para el ampliado. A lo sumo
   `256·2^16 + 512·2^18` subconjuntos adicionales antes de la parada temprana.
   `G/test_gate_g.py` y la configuración de G sólo ejercitan auxiliares.

2. **QA de la ola 2 · transporte y datos.** **Medido.** [QA de B](../../factory/0708e800e074-ola-2-qa.md)
   registró 36.179 ms incluyendo Azure, 1,779 s para los siete métodos Python.
   El [intento con la VM parada](../../factory/0708e800e074-ola-2-qa-vm-off.log)
   devolvió `OperationNotAllowed`. **Condicional.** Reservaría 1–2 min con el
   entorno listo. No alcanza con `reverificar_qa` tal cual.
   - `B/prepare_qa.mjs` sólo restaura la referencia versionada. El caso de
     `B/pruebas-agenticas.json` llama a `B/verify_vm.mjs`, con suscripción, grupo y
     nombre `erdos3` fijos. Límites de 260 y 280 s respectivamente para transporte
     y caso. Verifica cuatro fuentes por SHA-256, la huella final y `B_Q0_EXIT=0`.
   - `B/verify.sh` presupone fuentes y `results/` en
     `/home/azureuser/objetivo_2026-11-13/B`, entorno `/home/azureuser/venv`,
     g++ con C++20, nauty-geng y OR-Tools. Compila en temporal y enlaza los resultados.
     `q0_enum.cpp --self-test` sí compara 33.867 grafos contra un oráculo.
     `test_q0.py` incluye 51 grafos frente a CP-SAT, 1.098 entradas del doble,
     controles de familias, umbrales y estados. `summarize.py` reaudita registros
     y **reescribe** tablas y entregables a través del enlace. Usar copia de trabajo.
   - Se necesitan `estimate.json`, `regular/summary.json` y los registros originales
     `circulants/p*-mask*.json`. El [informe B §3](../../../documentos/objetivo_2026-11-13/B/INFORME.md)
     los ubica en `erdos3`. El archivo versionado `evidencia.json.gz` es el producto
     final. No contiene todas las trazas crudas. La huella incorpora tiempos,
     versiones, ruta resuelta y resumen criptográfico de esas trazas. Una corrida
     nueva puede coincidir matemáticamente y diferir en bytes. Primero verificar
     disponibilidad de originales, entorno y destino. Si faltan, hace falta diseñar
     una comparación matemática nueva, sin dar por reproducida la huella histórica
     ni sustituir la referencia para que pase.

3. **B · cobertura del censo.** **Medido.** [Informe y tablas](../../../documentos/objetivo_2026-11-13/B/TABLAS.md)
   y [registro del QA](../../factory/0708e800e074-ola-2-qa-final.log).
   En `erdos3` las fases del censo juntas tardaron **9 min 58 s**, sin preparación,
   descarga ni revisión. No hay desglose de pared por familia en esos registros.
   **Condicional.** Reservaría 10–20 min en un entorno comparable ya preparado,
   con los límites originales de 12 tuberías de dos procesos o 24 trabajadores.
   No extrapolar linealmente a 80 núcleos.
   - `B/run_census.sh` presupone ruta, entorno y binario ya compilado. Muestrea
     24 de 2.400 particiones. `estimate.py` habilita (14,6) sólo si el tiempo
     proyectado con margen 1,5 queda por debajo de tres horas. **Medido.**
     [Muestra](../../../documentos/objetivo_2026-11-13/B/estimacion.json) de
     201.664 grafos, proyección 246,16 s, con margen 369,24 s. No son tiempos
     observados de la celda completa. Si se omite, no aceptar el censo de 14.
   - `B/census.py regular` usa nauty-geng por grado hasta complemento, sin exigir
     conexión. `q0_enum.cpp` recorre subconjuntos en orden decreciente para todos
     los borrados. Controlar 44 celdas, 25.546.000 grafos directos, 50.724.122
     por complemento y 21.609.301 en (14,6). Para `q(13)=q(14)=5` hacen falta
     testigos y exclusión de valores inferiores en todas las celdas respectivas.
     En (13,6) y (14,6) hay 400 y 30 minimizadores por grado, respectivamente.
   - `B/census.py circulants` reduce por multiplicadores, complemento y traslación
     del vértice borrado. Para los 11 primos de 2 a 31 hay 1.854 representantes.
     CP-SAT decide cardinalidad **al menos** k, un trabajador y 30 s por decisión.
     Exigir cobertura, testigo y `INFEASIBLE` en F+1 salvo techo de cardinalidad.
     `UNKNOWN` deja intervalo. El control de primer cruce estricto requiere los
     primos anteriores a 19 además de `8<9` en 19. En 23, 29 y 31 se esperan
     10, 11 y 12. Distinguir `q_circ(13)=6` de `q(13)=5`.
   - **Condicional.** No alcanza lanzar el conductor tal cual. Reutiliza resultados
     por huella, puede omitir la celda opcional y termina con `export_evidence.py`
     (registro compacto `evidence.json.gz`). El entregable `DELIVERABLE.json.gz`
     lo genera `summarize.py`, que verifica por combinaciones los extremos de
     las 44 celdas y comprueba testigos y estados registrados, sin repetir las
     exclusiones de todos los casos. Para recalcular, usar resultados separados,
     comprobar cobertura y comparar invariantes. Repetir el instrumento del autor
     mide reproducibilidad. Falta un instrumento independiente para validar todo
     el censo fuera de la cobertura de G.

4. **C · host 12-regular.** **Medido.** [Recibo original](../../../documentos/objetivo_2026-11-13/C/verificacion.json)
   de `erdos3`, 0,045 s para los dos cálculos. **Condicional.** Menos de un segundo
   de cálculo esperable, más transporte. `C/construct.py` crea W5, W6 y el grafo.
   `C/audit.py` lee el JSON sin importar el constructor. Controla balance, parejas,
   caracteres, grados, `P=2K₅`, elegibilidad y extensiones. Exigir orden 26,
   156 aristas, todos los grados 12, cero parejas que extienden P con cruce 1
   y 31 caracteres constantes no triviales, todos de peso par.
   `C/remote_run.py` encadena ambos con límite de 60 s por proceso y reúne
   testigo, procedencia y huellas. Los tres sirven en la VM preparada.
   `C/verify_vm.mjs` fija `erdos3` en el destino y en la validación del nombre.
   `C/verify_artifact.mjs` sólo verifica integridad histórica, incluido el transporte.
   Ninguno de esos dos tal cual acredita una corrida nueva en `erdos4`.
   G reconstruye desde el texto. Al cotejar, G invierte las cadenas de A antes de
   convertirlas a enteros y el constructor usa `{0,3,29,30}`. Importa la convención
   de coordenadas si se exige igualdad literal del grafo ordenado. Comparar las
   propiedades declaradas y, para identidad literal, el testigo original con su
   propio constructor. El alcance sigue siendo `s=2`.

### 4.2 Lista de cómputo nuevo · propuesta sin ejecutar

1. **Condicional · T, sólo si queda duda sobre la alternancia.** Falta un verificador
   de paridad independiente. Para `L=3,4,5,6` y `m=5,…,10` ensayar el soporte cíclico
   de T con el mismo v. Son 24 instancias si se desacopla L de m. Identificar por
   separado las que cumplen `L=⌈log₂ m⌉`. Una variable binaria por índice y una
   paridad común. Pedir `v∉I`, `|I|≥L+1` y, para cada índice elegido, que las dos
   sumas restringidas al soporte elegido coincidan con esa paridad. Control positivo
   con un +2 por bloque. No se calcula F ni h₁.
   - **Corte negativo.** Un I verificado en una instancia del enunciado descarta
     la exclusión sólo por paridad. Intentar levantarlo con signos σ y una suma
     entera común. Sólo un levantamiento válido contradice T. Fuera de la relación
     entre L y m sólo se cuestiona la variante ampliada.
   - **Sostén limitado.** Inviabilidad certificada para ambos residuos confirma la
     exclusión para ese soporte y todos sus signos. No acredita el asintótico ni
     la cota de hom. Ausencia de certificado, tiempo agotado o control positivo
     fallido dejan el caso sin decidir.
   - **Presupuesto.** Hasta 15 min de pared, cuatro núcleos, un minuto por
     instancia de paridad y el remanente para levantar el primer testigo. Guardar
     soporte, parámetros, estados, certificado o I, signos si los hay y recuento
     independiente de sumas. Si la paridad se resuelve en papel, omitir la corrida.
2. **Abierto · P, R y V.** Cero horas propuestas. En P falta una garantía para
   todo residuo lineal, en R una cota sobre la fracción de tuplas y en V un
   control uniforme de masa. Un ejemplo favorable o una curva plana no decide
   esos cuantificadores. No hay programa pendiente para esos tres caminos.

**Abierto · decisión para coordinación.** Mantener separados el reconocimiento de los
testigos por G, la portabilidad del QA y la reproducción del censo. Ninguno reemplaza
a los otros. No se ejecutó código ni se cambió ninguna etiqueta.
