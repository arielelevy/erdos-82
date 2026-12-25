# Plan de 10 iteraciones y 27 propuestas — 2026-08-07

**Qué es esto.** Revisión de todos los caminos recorridos (MAPA §1–§5, programa T1+T2,
dicotomía de gemelos, `teorema_pendiente`, `nota_reduccion_retencion`) y un plan hacia
adelante: **10 iteraciones ordenadas, una decisión
por iteración**, alimentadas por un catálogo de **26 propuestas** etiquetadas
`[núcleo]` / `[audaz]` / `[loca]`, cada una con su razón, su costo y su **criterio de
corte** (qué medición o resultado la mata, escrito antes de empezar — la lección de
`m=64`).

Etiquetas de estado: **Probado / Reducción / Abierto / Condicional**, como siempre.

---

## 0. Dos observaciones estructurales que reordenan el plan

### (O1) T1 no necesita el `2/3` para #82 — basta superlogarítmico

La Prop. 1′ de `teorema_pendiente` ya separa las dos fases (la iteración ingenua a spread
0 es **vacua** — el endgame va aparte): Fase 1 (spread → 1) deja orden `n^{1−1/p}`, con
pendiente medida `p ∈ [1.8, 5.2]`, siempre `> 1` con margen; Fase 2 es T1. La Prop. 1′
está escrita con el endgame **polinomial** (`γ = 2/3`). La observación es que la misma
composición funciona con un endgame mucho más débil: si T1-débil dice `F ≥ g(m)` en
spread ≤ 1 con **cualquier** `g = ω(log)` (por ejemplo `log^{1.01} m`), sale

```
f(n) ≥ g(n^{1−1/p}) = ω(log n)     — #82 resuelto.
```

Eso cambia el blanco: **la vara de T1 es `ω(log)`, no `m^{2/3}`**. A escala
`y = polylog(m)` la entropía `y·log(m/y)` aplasta al costo `(y/2)·log y` con margen
enorme, y el CLT local que hace falta es mucho más débil (menos condiciones simultáneas,
`y = polylog` en vez de `y = m^{2/3}`). El `2/3` queda para la optimalidad, no para
resolver el problema.

### (O2) El punto fijo de las ventanas (spread ≈ 2) es el motor natural de T2

La familia H quedó cerrada con razón: targets exactos chocan con paridad, targets con
ventana **no contraen a 0** — punto fijo en spread ≈ 2. Pero T2 **no pide llegar a 0**:
pide el paso de **halving** (spread a la mitad, retención `> 1/2`), y ahí la medición
adversarial de `nota_reduccion_retencion` §3bis es directamente favorable: retención
**0.70–0.75** contra umbral 0.5 y techo 0.841. Lo refutado adversarialmente es la
contracción **completa en un tiro** (a spread ≤ 1: retención 0.45–0.50) — que no es lo
que la Prop. 1′ necesita. Esto no reabre H (el objetivo de H era la regularidad; acá el
objetivo es el halving), y dice que T2 tiene **dos motores candidatos**: el pelado por
cores (0.749 medido contra óptimo 0.817) y la prescripción con ventana (punto fijo ≈ 2
medido).

### (O3) El enemigo es la familia por tipos — y ya está derrotado ahí

El recocido adversarial de retención **redescubrió por su cuenta** la familia por tipos de
Dyson–McKay (densidad ½, spread `m/2`, grados en escalera). Y el Teorema 3 de
`teorema_pendiente` (esbozo completo) + el paper dan `F = m^{1/2±o(1)}` para toda la
familia por tipos: **#82 vale para todas las construcciones extremales conocidas**. Luego
cualquier contraejemplo a `(BOOT′)`, a T1 o al halving tiene que ser **no-graphon** (lejos
en distancia de corte de todo `W` Lipschitz). El plan debe explotar esto en las dos
direcciones: buscar activamente al enemigo no-graphon (refutación barata) y usar
"no-graphon" como hipótesis estructural (la rama que falta).

---

## 1. Catálogo de 27 propuestas

### Frente T1 (el declarado en MAPA §5)

**P1 `[núcleo]` — Formalizar la vara baja: T1-débil + T2 ⟹ #82.**
Escribir la composición de (O1) como proposición con constantes explícitas, y el enunciado
mínimo de T1 que hace falta (`F ≥ log^{1+ε} m` en spread `≤ t₀`). Medio día. *Corte*: si
la composición pierde más de lo calculado (p.ej. T2 exige `r` dependiente de la escala),
anotarlo y volver a la versión polinomial.

**P2 `[núcleo]` — Medir la degeneración de retículo directamente.**
La reducción de §4octies dice: T1 ⟸ ausencia de degeneración más allá de la paridad. Eso
es medible: para los minimizadores certificados y para spread-1 aleatorio, calcular la
**Smith Normal Form** del mapa `1_S ↦ (deg_S(v))_v` (y de `A` misma), y el análogo del
RLCD/essential-LCD de Vershynin sobre las filas de `A`: buscar `θ ∉ {0, ½}·1` donde la
función característica del vector de grados sea grande. Si la única degeneración empírica
es el índice 2 de paridad, la conjetura inversa queda calibrada; si aparece otra, tenemos
en la mano al enemigo real de T1. Instrumento nuevo: `latice_degeneracion.py`. *Corte*:
no hay — es medición pura, informa en cualquier dirección.

**P3 `[núcleo]` — Lema B1 piloto en spread 1: anticoncentración condicional medida y luego probada.**
Antes de intentar la prueba, **medir** en grafos reales las probabilidades condicionales
`P(deg_S(v_j) = r | deg_S(v_1..j−1))` a lo largo de un orden de exposición, y el tamaño de
la "vecindad fresca" `|N(v_j) ∖ ∪_{i<j} N(v_i)|`. Si el condicional medido se sostiene en
`c/√y`, intentar la prueba con Halász escalar sobre las indicadoras no condicionadas. Es
el corazón del Caso B y la vía que evita el Littlewood–Offord vectorial (que no existe).
*Corte*: si la vecindad fresca colapsa antes de `j ≈ y` (dispersión insuficiente), la
inducción vértice a vértice está mal planteada y hay que condicionar por bloques.

**P4 `[audaz]` — Teorema piloto: T1 para strongly regular graphs / codegree casi constante.**
En un SRG los codegrees toman dos valores `{λ, μ}`: la matriz de covarianza
`(σ²−ρ)(I+J)` del modelo del determinante es **exacta**, no aproximada, y el CLT local se
puede intentar probar directo por función característica (los arcos mayores dominan porque
la estructura es homogénea). Sería la **primera instancia rigurosa de T1** en la subclase
más estructurada — y el caso que la intuición señalaba como enemigo. *Corte*: si ni en
SRGs sale el CLT local, el problema es más duro de lo diagnosticado y hay que volver a P2.

**P5 `[audaz]` — F de grafos aleatorios d-regulares: KSW fuera de `G(n,½)`.**
KSW prueban `F ≈ n^{2/3}` para `G(n,½)`. Para el modelo aleatorio **d-regular** (spread 0
exacto, el host más parecido a nuestra clase) no lo encontré citado. Adaptar KSW ahí es un
paper de gap de literatura, valida la maquinaria de conteo en un host sin independencia de
aristas (configuraciones/switchings), y es el ensayo general del Caso B. *Corte*: revisión
de literatura primero (medio día) — si ya existe, se cita y se aprende de la prueba.

**P6 `[audaz]` — El inverso de paridad en spread 1: la dicotomía aritmética completa, restringida.**
Conjetura precisa: *si `G` tiene spread ≤ 1 y la degeneración de retículo excede la de
paridad, entonces `G` tiene una clase de casi-gemelos de tamaño `ω(1)` calibrado* — y los
gemelos dan `F ≥ τ` por el Lema A1. Es exactamente la dicotomía RLCD de KSSS transportada
al vector de grados, pero **en la clase más chica donde T1 ya está medido**. Probarla en
spread 1 sería T1 completo para spread 1, el primer teorema superlogarítmico del programa.
*Corte*: si P2 encuentra degeneraciones sin gemelos, el enunciado es falso tal cual y hay
que ver qué estructura aparece.

**P7 `[loca]` — Exposición en dos rondas: `S = T ∪ R` con corrector.**
El factor autorreferencial `x_v` mató círculo, Chevalley–Warning y Fourier (el patrón de
§4sexies). Idea para esquivarlo: elegir primero un núcleo `T` (`|T| = y`), condicionar en
sus grados hacia `T` (eso es un producto limpio, sin autorreferencia), y usar un conjunto
corrector aleatorio chico `R` (`|R| = o(y)`) cuya aleatoriedad **repare** las
fluctuaciones: `deg_{T∪R}(v) = deg_T(v) + |N(v) ∩ R|`. La condición de regularidad sobre
`T∪R` se separa en "grados de T hacia T" (expuesto) + "correcciones de R" (fresco). Si las
fluctuaciones de la ronda 1 son `O(√y)` y `R` tiene `√y·polylog` vértices con grados
variados hacia `T`, un argumento tipo cubrimiento de targets puede cerrar. Es absorción,
pero **de conteo, no constructiva** (así que no choca con "los testigos son genéricos").
*Corte*: cuenta de parámetros en papel primero; si el corrector necesita `|R| = Ω(y)`, la
separación no gana nada.

**P8 `[loca]` — Cadena a número de aristas fijo: de KSSS a la regularidad por switchings.**
KSSS controlan `e(G[U])` (escalar). Regularidad = `e(G[S])` correcto **y** varianza de
grados 0. Idea: en la "fibra" `{S : |S| = y, e(G[S]) = ry/2}` (no vacía por KSSS-tipo),
definir switches `S → S − u + v` que preservan `e` y estudiar `Var(deg_S)` como funcional
sobre la fibra: si **no tiene mínimos locales estrictos por encima de 0** (verificable
computacionalmente en `m ≤ 30`), la existencia del cero sale por un argumento de descenso
+ conteo de la fibra, no por construcción. *Corte*: si la verificación computacional
encuentra mínimos locales > 0 frecuentes, muerta.

### Frente T2

**P9 `[núcleo]` — T2 formal: la dicotomía de la varianza de pérdida.**
El único enunciado a acotar (programa §2): la varianza de `|N(v)∖B|` sobre una banda de
grados `B`. Plan: (i) si la varianza es chica, el pelado retiene `> 1/2` — probarlo
(concentración + conteo de aristas hacia afuera); (ii) si es grande, las vecindades de
vértices de grado parecido están lejos en Hamming — que es la **hipótesis del Caso B de
T1**. Un solo eje para los dos teoremas. *Corte*: si aparece una familia con varianza
grande y sin dispersión utilizable (correlaciones estructuradas), el eje único se parte.

**P10 `[audaz]` — El motor alternativo de T2: el halving por ventana.**
(O2): formalizar **sólo el paso de halving** (no la regularidad): "todo grafo tiene
inducido de tamaño `≥ r·m` con spread `≤ spread(G)/2 + O(1)`", vía discrepancia unilateral
≤ 1 (el mecanismo medido en (H″)) o vía la correlación grado–pérdida (mecanismo (i) de
`teorema_pendiente` §2, con `p = 2` exacto en tipos). Respaldo adversarial directo:
halving con retención 0.70–0.75 medida contra umbral 0.5. No reabre H: H quería llegar a
0; esto usa el paso que sí contrae. ⚠ No confundir con la contracción en un tiro, que
está **refutada** (0.45–0.50). *Corte*: si la retención por paso cae debajo de 1/2 al
**iterar** (las mediciones adversariales fueron a un paso), no compone.

**P11 `[núcleo]` — La curva de compromiso `c_t` en spread 2–5, adversarial y certificada.**
La pregunta cuantitativa de §4bis sigue sin respuesta: ¿cómo degrada la constante
`F/m^{2/3} ≈ 1.4` al crecer `t`? Medirla con minimización adversarial y `F` **exacto
certificado** en `m ≤ 40`, mínimo sobre `d`, spread `t ∈ {2,3,4,5}`. Decide la forma
cuantitativa de T1 (¿`c(t)·m^{2/3}` con `c(t) ~ t^{−β}`?) y cuánto pierde la composición
con T2. Instrumentos existentes (`cstar_search.py --spread t`, `exact_F_cpsat.py`), correr
en la VM, nunca interactivo. *Corte*: no hay — medición que informa en cualquier
dirección. ⚠ Regla de `m=64`: sólo puntos certificados o con presupuesto real.

### Frente (BOOT′) / constante de Dyson–McKay

**P12 `[núcleo]` — Cerrar el teorema `f(n) ≤ 3.96√n`: certificar el peor perfil.**
Es la abierta #4 del inventario ("la más segura y publicable") y está a **una pieza**:
discretización + Lipschitz del peor-μ, computer-assisted (`nota_DM_constante_lema22`).
Doble pago: (a) paper autónomo — mejora la mejor cota superior conocida de `f`; (b) **baja
la vara de (BOOT′)** de 4.26 a ~3.97, porque la forma suficiente usa la mejor cota
superior conocida. *Corte*: si la certificación revela que el 3.96 era artefacto del QP no
convexo, publicar la técnica del LP de transporte igual (la cota uniforme sobre H vale).

**P13 `[núcleo]` — Ataque adversarial a (BOOT′) en la clase estrecha.**
(BOOT′) pide `F ≥ 4.26√m` para **todo** grafo `(1+ε)`-casi-regular. Nadie intentó
refutarla en serio: recocido/FunSearch (fitness exacto por ILP, la regla de memoria)
minimizando `F` sobre la clase estrecha en `m = 48–96`, con certificación en los
candidatos finales. Si aparece un grafo estrecho con `F/m^{2/3} ≪ 1.25`, la ruta muere
temprano y barato; si resiste búsqueda adversarial con presupuesto real, la confianza sube
de "serie plana" a "resistió al adversario". *Corte*: el diseño debe evitar la trampa de
`m=64` — cotas inferiores débiles NO cuentan como refutación ni como confirmación.

**P14 `[audaz]` — La cirugía de ensanchamiento: el transfer `H → H′` de §4.**
La estrategia anotada en MAPA §4 y nunca implementada: dado `H` casi-regular, construir
`H′` del mismo orden con `F(H′) ≤ F(H)/α` **ensanchando la ventana de grados** (swaps de
aristas dirigidos). Primero computacional: aplicar la cirugía a hosts estrechos concretos
y medir si `F` cae con factor consistente. Si el factor medido es estable, ahí está la
forma del argumento (la familia DM ya muestra `A(1+ε) → A(1.894)` dentro de su modelo).
*Corte*: si la cirugía no baja `F` de forma consistente (factor errático o ≈ 1), el
transfer no es la forma correcta de (H_α).

**P15 `[loca]` — Construcción desde los IIS: gadgets de obstrucción.**
La lectura de IIS (Rama 7, hecha) encontró obstrucción **localizada** (16 vértices cargan
los núcleos en `m=32`) pero estadísticamente invisible. Profundizar la lectura quedó con
retornos decrecientes — pero **usarla constructivamente** no se intentó: extraer el patrón
de 16 vértices como gadget, pegarlo (suma disjunta + puentes ralos) y medir `F` del
compuesto. Si los gadgets componen, es una vía a construcciones que bajen de `3.96√n`.
*Corte*: un día de pegado y medición; si `F` del compuesto crece (los puentes crean
regulares nuevos), muerta.

### Frente algebraico / espectral

**P16 `[núcleo]` — Rama 1 como SDP/Lasserre (abierta #3, sin explorar).**
`min_{|S|=s} Var(deg_S)` es un cuártico en 0/1 — polinomial de grado 4, tratable por
jerarquía de Lasserre nivel 2 en `m ≤ 30`. Dos productos: (a) si el SDP da cota inferior
> 0 para `s ≫ m^{2/3}` en hosts aleatorios, hay un **certificado dual SOS** — la
obstrucción en forma algebraica legible, que es lo que ninguna rama logró; (b) comparar el
óptimo SDP contra el exacto dice si la relajación "ve" la escala `m^{2/3}`. *Corte*: si
Lasserre-2 da 0 para todo `s` (relajación ciega), subir un nivel una sola vez y cerrar.

**P17 `[audaz]` — Rama 9: censo de puntos KKT y el gap fraccionario→entero.**
La abierta #2. Todo quedó localizado en redondear un autovector local no negativo a 0/1.
Nunca se midió el objeto: enumerar (con homotopías desde muchos arranques, no la del flujo
espectral que ya se cerró) los puntos KKT del programa cuadrático estándar en los
minimizadores certificados; medir soporte, uniformidad de `x`, y la distancia del soporte
KKT al mejor regular entero. Si los soportes KKT grandes están **cerca** de conjuntos
regulares (a pocas ediciones), el redondeo es un problema de discrepancia local; si están
lejos, la Rama 9 pierde su promesa. *Corte*: explícito en la medición.

**P18 `[loca]` — Nullstellensatz combinatorio sobre `Q` en la rebanada.**
La pregunta abierta de Rama 2 ("¿hay un anillo donde el conteo cierre?") tiene una
variante no explorada: en vez de Chevalley–Warning, el **Combinatorial Nullstellensatz**
sobre el polinomio único `Q(x)` (grado 4) restringido a la rebanada `Σx = s`. Buscar
computacionalmente, en `m` chico, certificados de pertenencia al ideal
`⟨Q, Σx − s, x_i² − x_i⟩` que fuercen ceros — si el certificado tiene estructura estable
en `m`, hay un candidato a identidad. *Corte*: presupuesto un día de Gröbner en `m ≤ 12`;
si los certificados explotan en grado, muerta.

**P19 `[loca]` — Star complements: la maquinaria espectral que quedó sin probar.**
Rama 6 cerró el entrelazado, pero anotó que la teoría real para "inducido con autovector
prescripto" es **star sets / star complements** (un regular de grado `r` y orden `y` mete
al entero `r` en el espectro con estructura). Medio día: multiplicidades de autovalores
enteros en los minimizadores certificados, y si algún star complement es casi-regular.
*Corte*: si las multiplicidades son todas 1 (genérico), cerrarla como la Rama 6.

### Frente lateral publicable (independiente de #82)

**P20 `[audaz]` — `M₃` worst-case lineal: la pregunta pública de Zach Hunter.**
Hunter planteó públicamente (19/09/2025) que "α(n) mod 3 debería ser lineal" — exactamente
el `M₃` worst-case del proyecto. La ruta modular está cerrada **para #82** (techo
`ρ ≈ 1`), pero la subpregunta tiene valor autónomo, es un blanco público abierto, y el
proyecto tiene toda la maquinaria (`M_q`, Gallai, FK, la escalera). Un resultado `M₃ =
Ω(n)` es citable y visible en la comunidad exacta que mira #82. *Corte*: una semana de
reloj; si el caso mod 3 exige la anticoncentración que no tenemos, es que era #82
disfrazado — soltarla.

**P21 `[loca]` — `f(n) ≥ (½+ε)·log₂ n`: mover la constante trivial tras 70 años.**
La cota inferior de `f` sigue siendo la de Ramsey. Los conjuntos regulares son MUCHO más
que cliques e independientes (matchings inducidos, `C₅`s, bipartitos regulares...): en la
recursión de Ramsey se descarta en cada paso la mitad que no se usa — intentar rescatar
`ε·log n` vértices usando un solo tipo extra de regular (p.ej. matching inducido:
1-regular) + el Lema A1/A2 en la escala log. Cualquier `ε > 0` sería la primera mejora en
70 años y daría visibilidad enorme al programa. *Corte*: tres días de reloj; el enemigo
es que el minimizador es Ramsey y ahí `max(ω,α)` ya come todo — si el rescate se satura en
el piso (como los testigos de `C*`), soltarla.

**P22 `[audaz]` — "Casi todo grafo Ramsey": T1 típico vía el conteo de KSSS.**
La reducción limpia dice: el minimizador es C-Ramsey. Kwan–Sudakov y KSSS tienen conteo y
anticoncentración para grafos Ramsey **típicos**. Objetivo intermedio publicable: *casi
todo* grafo C-Ramsey tiene `F ≥ n^{2/3−ε}` (KSW lo da para `G(n,½)`; extender a la medida
sobre Ramsey vía sus lemas de cuasialeatoriedad). No resuelve #82 (necesita TODOS) pero
aísla exactamente qué propiedad de los atípicos falta, y es un teorema en sí. *Corte*: si
la extensión es transcripción mecánica de KSW, mejor — es publicación rápida; si exige el
CLT vectorial completo, es T1 y se pliega a P3–P6.

**P23 `[audaz]` — Graphon-T1: extender el Teorema B / Teorema 3 más allá de los tipos.**
El paper y el Teorema 3 de `teorema_pendiente` prueban la cota inferior **dentro de la
familia por tipos** (aristas independientes dado el tipo). La maquinaria de `(*)`
(determinante de codegrees) es general. Extender la cota inferior a *cualquier* sucesión
densa casi-regular (sin asumir el modelo de tipos, sólo convergencia a `W` regular) daría
"T1 denso" — el puente natural entre el paper y T1, reutilizando la prueba más fresca del
proyecto. Y por (O3) es exactamente el borde donde vive el enemigo. *Corte*: identificar
primero qué usa la prueba de la independencia condicional entre tipos; si es esencial, el
salto es T1 entero y se pliega a P3. Prerequisito barato: terminar el segundo momento
inhomogéneo del Teorema 3 (anotado como "técnica estándar, pendiente de constantes").

**P24 `[loca]` — Supermultiplicatividad: `F` bajo productos de grafos.**
Medir `F(G⊗H)`, `F(G□H)`, `F(G×H)` contra `F(G)·F(H)` en grafos chicos (el lexicográfico
ya se sabe: blow-ups). Si algún producto es supermultiplicativo, hay amplificación de
constantes por potencias de tensor — un (BOOT) puramente combinatorio sin AKS. Un día de
cómputo. *Corte*: si ninguno supermultiplica en `m ≤ 12`, muerta y anotada.

**P27 `[audaz]` — La caza del enemigo no-graphon.**
Por (O3), todo contraejemplo a `(BOOT′)`/T1/halving es no-graphon. Dos direcciones:
(a) **refutación barata**: sembrar los recocidos adversariales (P13, P11) lejos de los
perfiles por tipos — arrancar de los gadgets de IIS (P15), de grafos de Paley/algebraicos,
de construcciones de Ramsey explícitas (Frankl–Wilson) — y medir si `F` baja de la banda;
(b) **hipótesis estructural**: enunciar "no-graphon" cuantitativamente (distancia de corte
`≥ η` a todo `W` Lipschitz-`L`) y preguntar qué da eso: por el lema de regularidad débil,
distancia de corte grande a Lipschitz significa que el grafo tiene estructura de corte
**fina** (muchas partes con densidades que saltan) — ¿y eso empuja hacia dispersión de
filas (Caso B) o hacia gemelos (Caso A)? Si cualquiera de las dos, la dicotomía se cierra
por arriba. *Corte*: (a) es medición, sin corte; (b) tres días de reloj sobre el enunciado.

### Infraestructura y difusión

**P25 `[núcleo]` — Difusión: arXiv + foro + carta.**
(a) Subir el paper `√(2e)` a arXiv (el paquete está listo, commit `0b23161`). (b) Postear
en erdosproblems.com/82 la reducción T1 ⟸ RLCD con la fórmula del determinante y la tabla
de sd 0.160 — es exactamente el tipo de reducción que la comunidad de KSSS puede levantar.
(c) Considerar mail directo a Sah/Sawhney/Kwan con la reducción (ellos SON la tecnología
RLCD). ⚠ Regla del proyecto: b y c pasan por resumen y aprobación previa de Ariel, siempre.

**P26 `[barato]` — Repesca de `m=64`: certificar los `F ≥ 20`.**
`--ilp-time 600+` en la VM sobre los puntos densos `cert=False`. Convierte el piso 1.250
en valor exacto y cierra la serie con la misma calidad en todos los puntos. Corre en
background con la disciplina de siempre (logs, PID, blob).

---

## 1bis. Estado de ejecución (actualizado 2026-08-08)

- **I1 hecha** (arXiv verificado y listo para envío manual; certificación `m=64` corrida y
  recortada a pedido: el punto 1 dio `F 20 → 24`, ratio 1.5 — el piso 1.25 era artefacto).
- **I2 hecha** (`vara_baja_T1_2026-08-07.md`).
- **I3 hecha** (`nota_latice_degeneracion_2026-08-07.md`: sin degeneración rala).
- **I5 en curso y adelantada**: piso de B1 medido en `m = 20…32` (plano, salto de paridad
  donde corresponde; `m=36` en la VM). **P7 promovida y desarrollada**: dos rondas
  validada exacta (`m=20` 4/4, `m=24` 2/2), cadena teórica en
  `B1_debil_cadena_2026-08-08.md` + `sublema_i_energia_2026-08-08.md` +
  `ensamblaje_v2_2026-08-08.md`. **v3 del mismo día: E3 quedó ELIMINADO** (el barrido de
  ventana lo hace innecesario, Lema E3′; y los tamaños de clase cierran con dicotomía A2,
  Lema F). Queda **UN solo abierto: (EQ)/inverso `s ≥ 2`** (energía medida genérica en
  8/8 hosts, target en el centro de la distribución).
- **I4 pendiente** (curva `c_t`, spread 2–5, VM) — próxima corrida de VM natural.
- I6 (T2 formal) sube de prioridad: con T1-débil casi armado, T2 pasa a ser el eslabón
  más exigente de #82.

## 1ter. Revisión integral 2026-08-08 (noche) — qué queda y qué se descartó

Tras la noche del 2026-08-08 (refutación de S2 y del eslabón A1, cadena W1→G1→R1→Mod-2→Ψ,
W1-q, N2 formal, B(G) de T2). Estado de las 27 propuestas:

**Hechas** (6): P1 (vara baja ✔), P2 (retículo medido, sin degeneración rala ✔),
P7 (dos rondas → arquitectura de (EQ) ✔), P25a (arXiv enviado ✔), P26 (repesca corriendo,
casi completa), + N1/N2/N4 del plan de ideas.

**Absorbidas — viven dentro de algo más grande** (6):
- **P3** (B1 piloto) → el núcleo R2/(EQ): el CLT condicional ES la capa mod-q (Teorema Ψ).
- **P6** (inverso de paridad ⟹ gemelos) → **(H_w)/XOR-módulos**. ⚠ La forma original
  quedó **refutada** por el contraejemplo del 08-08 (degeneración con `F = 10`
  certificado, sin gemelos plenos): la conclusión correcta es *casi-módulo*, no
  *gemelos-A1*. El objeto correcto ya tiene teoría (R1) y jerarquía ((H_w)).
- **P8** (cadena a `e` fijo por switchings) → el flujo de switching de (RAM) (misma idea,
  mejor potencial).
- **P9 + P10** (T2 formal / halving) → la **dicotomía contraer-o-contar** + `B(G)`:
  medido que los hosts duros son codegree-balanceados ⟹ la rama "contraer" (P9/P10/N9)
  **baja de prioridad** — sólo paga en hosts estructurados, que ya caen por A1/N5.
- **P21** (`f ≥ (½+ε)log₂n` rescatando la recursión de Ramsey) → **es la campaña (RAM)**
  entera, por otra vía (swaps/switching). La "loca" de hace dos días es el programa actual.
- **N7** (modular ⟹ no-degeneración) → el motor Gauss-rango de R2 (es su encarnación).

**Muertas / obsoletas** (2, nuevas):
- **P12 / I7** (certificar `f ≤ 3.96√n` vía Lema 2.3 de DM): **obsoleta** — nuestro
  Teorema A da `f ≤ 2.3316√n ≪ 3.96√n`, la supersede como paper y como vara de (BOOT′)
  (que ya bajó a 2.34 por la recalibración del 08-08). No invertir.
- **P14** (cirugía de ensanchamiento `H → H′`): **muerta por N1 §3c** — el costo de la
  ventana ya está probado dentro de tipos (`A_ε = √(2e/ε)`); el transfer no hace falta.

**Vivas — el frente central** (en orden): ensamblaje M2-min (cocientes ventana-1) ·
(H_w) como hipótesis o rama · M1 (con las bandas del flujo) · banda rala ·
"`B_spec` chico ⟹ `(*)` sin degeneración" (T2) · pasada formal del 4º acceso a (EQ).

**Vivas — cola de cómputo [VM/CL]** (cuando terminen las repescas): N10/P15 (duales →
gadgets) · N3/P27a (caza no-graphon; ataca (H-typ) y la barrera `√(2e)` a la vez) ·
P11/I4 (curva `c_t`) · P13 (adversarial a (BOOT′), ahora con vara 2.34) · N9 (bajada:
sólo como control de la rama contraer).

**Vivas — laterales publicables** (elegir UNA cuando el frente central respire):
**P4** (T1 para SRGs — ⬆ *subió*: codegrees bi-valuados = el caso más limpio para la
maquinaria Ψ/W1 recién construida) · P22 (casi-todo-Ramsey vía KSSS) · P23 (graphon-T1) ·
P5 (KSW d-regular) · P20 (M₃ de Hunter).

**Las locas, revisadas con la lente del 2026-08-08** (¿aporta o diverge?):
- **P27b (no-graphon como hipótesis estructural): ⬆ DEJÓ DE SER LOCA — aporta directo.**
  La arquitectura de R2 dice: frecuencias malas ⟺ **casi-módulos**, y los step-graphons
  (blow-ups) son exactamente los hosts con módulos. "No-graphon cuantitativo" (distancia
  de corte a los `W` escalonados) es el candidato natural a formalizar **"sin
  casi-módulos"** — o sea, la hipótesis que le falta a (H_w). Se promueve al frente
  central como la vía de formalización de (H_w).
- **P24 (productos supermultiplicativos): en cola [CL], barata.** Si algún producto
  supermultiplica, compone con el Teorema N2 recién formalizado (un (BOOT) sin AKS).
  Un día de cómputo detrás de N3/N10. No diverge: es un experimento cerrado con corte.
- **P15 (gadgets de IIS): en cola [CL]**, mismo slot que N3 (siembra de la caza
  no-graphon). No diverge pero no salta la cola.
- **P18 (Nullstellensatz/Gröbner): diverge hoy.** El entendimiento algebraico del
  problema se movió a sumas de Gauss/rango sobre F₂ (R1, W1-q); el ángulo de pertenencia
  al ideal es ortogonal y la autorreferencia ya mató tres rutas de esa familia. Queda con
  reloj capado para un día muerto.
- **P19 (star complements): diverge hoy.** `B_spec` mide el espectro de `A²` centrada,
  no la estructura de autovectores de `A` que P19 necesita. Reloj capado.
- **P16/P17 (Lasserre / censo KKT): seguros de vida, sin cambios.** Son los únicos
  mecanismos independientes del conteo (P17 = Rama 9, evade el Teorema 5.1); se activan
  sólo si el frente central se atasca.

**Difusión pendiente**: P25b/c (foro + carta a Sah/Sawhney/Kwan) — esperan el número de
arXiv del lunes; siempre con resumen y aprobación previa.

## 2. El plan: 10 iteraciones, una decisión por iteración

Cada iteración es un bloque de trabajo con **un** objetivo y su criterio de corte escrito
antes de empezar. El orden respeta: primero lo que reordena el resto (I1–I2), después las
mediciones que deciden enunciados (I3–I4), después los teoremas (I5–I7), después la
exploración con presupuesto capado (I8–I10).

| # | Iteración | Propuestas | Entregable | Corte |
|---|---|---|---|---|
| **I1** | **Despacho** | P25a, P26 | Paper en arXiv; certificación `m=64` corriendo en VM (background) | — |
| **I2** | **La vara baja** | P1 | Documento corto: composición T1-débil + T2 ⟹ #82, con constantes; el enunciado mínimo de T1 | si la composición pierde, volver a la versión polinomial y anotar |
| **I3** | **Medir el retículo** | P2 | `latice_degeneracion.py`: SNF + búsqueda de caracteres grandes en minimizadores y spread-1; veredicto: ¿la paridad es la única degeneración? | medición pura, sin corte |
| **I4** | **La curva `c_t`** | P11 (+P13 y P27a en cola de VM) | `c_t` para `t = 2..5`, certificado, mínimo sobre `d`; recocido adversarial de (BOOT′) encolado, sembrado también con semillas no-graphon | sólo puntos certificados o con presupuesto real |
| **I5** | **Caso B piloto** | P3, con P4 de plan B | Lema B1 medido; intento de prueba en spread 1 con Halász; si traba, T1 para SRGs | si la vecindad fresca colapsa, replantear por bloques |
| **I6** | **T2 formal** | P9, con P10 de motor B | La dicotomía de varianza de pérdida enunciada y probada en una clase; o el paso de contracción por ventana | si retención < 1/2 al iterar, no compone |
| **I7** | **DM teorema** | P12 | Certificación del peor perfil: `f(n) ≤ 3.96√n` como teorema computer-assisted; borrador de nota | si el 3.96 era artefacto, publicar el LP de transporte igual |
| **I8** | **Algebraica** | P16 + P17 | Lasserre-2 sobre `Var(deg_S)` con lectura de duales SOS; censo KKT y medición del gap de redondeo | los cortes de cada P |
| **I9** | **Lateral publicable** | UNO de P5 / P20 / P22 / P23, elegido con lo aprendido en I3–I6 | Un resultado autónomo citable en marcha | una semana de reloj por candidato |
| **I10** | **Las locas, con reloj** | P7, P8, P18, P21, P24, P27b (P15, P19 si sobra) | Un día de reloj cada una (P27b: tres), veredicto escrito y archivado en MAPA | el reloj ES el corte |

**Regla transversal**: las cerradas no se reabren (las 11 + la familia H). Toda propuesta
de arriba que roza territorio cerrado (P10, P18, P19) ataca un objetivo **distinto** del
que motivó el cierre, y lo dice explícitamente.

**Dependencias y sinergias**:
- I2 (vara baja) puede degradar el peso de I5: si `ω(log)` basta, el piloto de B1 se
  intenta primero a escala `y = polylog`, que es más fácil.
- I7 (DM 3.96) baja la vara numérica de P13/P14 (el adversarial y la cirugía).
- I3 decide el enunciado exacto de P6 (el inverso de paridad) antes de invertir en probarlo.
- P9 y P3 comparten el eje (dispersión de Hamming ⟹ Caso B): un avance en uno alimenta al otro.

## 3. Qué NO está en el plan, y por qué

- Relanzar `spread1_scaling --ns 96,128`: prohibido en CLAUDE.md — cotas débiles a `m`
  grande fabrican decaimiento.
- Profundizar la lectura de IIS (más allá del uso constructivo P15): retornos decrecientes
  medidos.
- `N_{≥7} ≥ 31`: cerrado por conteo (necesita ≫10⁸ testigos).
- Cualquier variante de prescripción de grados **como ruta a regularidad**: familia H
  cerrada. (P10 usa la maquinaria para contracción, no para regularidad.)
- `F/√m` como métrica: estructuralmente imposible a `m ≤ 113`.
