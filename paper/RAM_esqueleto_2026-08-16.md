# Contar subgrafos regulares con identidades de traza: un aparato no-Ramsey, y lo que deja para el problema de Erdős #82

**Esqueleto del manuscrito — 2026-08-16.** Escrito a mano sobre la cadena
post-reparaciones. **Cada enunciado lleva su etiqueta interna** (regla del repo: nada sale
con etiqueta superior a su estado). Plano: `RAM_simplificacion_v2_2026-08-16.md`.

> **Encuadre.** El resultado se enuncia como `liminf f(n)/log₂n ≥ g + Δ`, donde `g` es la
> constante del piso de Ramsey vigente (hoy `0,51929`) y **`Δ = 0,0031`** es el aporte. Lo que se ofrece no es ese número
> sino **el aparato que lo produce** —que genera la ganancia sin usar Ramsey— y los
> **límites** de §4, que dicen exactamente hasta dónde llega esta
> arquitectura y por qué.

---

## 0. El problema, y dónde estamos parados

Erdős, Fajtlowicz y Staton preguntaron (c. 1980) por `f(n) = min{F(G) : |V(G)| = n}`,
donde `F(G)` es el mayor subconjunto de vértices que induce un subgrafo regular. Que
`f(n) = Ω(log n)` es inmediato: todo clique y todo independiente es regular, así que
`F(G) ≥ hom(G)` y Ramsey da el resto. Las cotas inferiores que conocemos para `f` pasan
todas por `F ≥ hom`. La conjetura pide `f(n)/log n → ∞`, y sigue abierta.

Este trabajo pregunta **cuánto se puede ganar por encima del piso de Ramsey usando que
`F` cuenta objetos mucho más abundantes que cliques**, y produce un aparato de conteo por
trazas que creemos de interés independiente.

**La dependencia de Ramsey.** El resultado está encajado entre dos cotas
de Ramsey: el **piso** que heredamos (`R(k,k) ≤ 3,7992^{k+o(k)}`, Gupta–Ndiaye–Norin–Wei
2024, que da `0,5193·log₂n`) y el **techo** de nuestra propia ganancia, que resulta ser
una envolvente de Ramsey **off-diagonal** en `λ ∈ [2,3]` — concretamente, mejorar nuestro
`δ*` exige mejorar `R(k, 2,56k) ≤ 7,106^k` en toda una banda, no en un punto. Lo que **no**
es de Ramsey es el mecanismo que genera el `+δ`: ahí está el aporte.

---

## 1. Los mecanismos, como aportes en sí mismos

Esta sección está escrita para que sea legible **sin leer el resto del paper**. Cada
mecanismo se enuncia solo, con su alcance y sus límites conocidos.

### 1.1 Una identidad de Parseval para trazas (LM1)

Sea `G` un grafo, `L` un conjunto de vértices, y para `v ∈ L` sea `z_v(u)` la indicadora
de adyacencia centrada y normalizada por la densidad empírica de la columna `v` **sobre
la población que se promedia**. Para `S ⊆ L` escribimos `T_S(f) = Σ_u f(u)Π_{v∈S}z_v(u)`.

> **Identidad.** `Σ_{S⊆L} T_S(f)² = Σ_τ (Σ_{u ∈ celda τ} f(u))² / p_τ`,
> donde `τ` recorre las `2^{|L|}` **trazas** (patrones de adyacencia hacia `L`), la celda
> `τ` es el conjunto de vértices con esa traza, y `p_τ` su probabilidad de producto.

La prueba es de dos líneas y descansa en una cancelación exacta: si dos vértices difieren
en la coordenada `v`, el factor `1 + z_v(1)z_v(0)` se **anula idénticamente**. La identidad
convierte una **energía de Fourier** (izquierda) en un **estadístico χ² de
equidistribución** (derecha), y es exacta, no asintótica.

**Por qué puede servir fuera de acá.** Es una traducción entre dos lenguajes que suelen
usarse por separado: sesgos/caracteres y conteo por celdas. Sus corolarios inmediatos en
este trabajo son media docena de lemas que antes se probaban por separado. Sospechamos
que cualquier problema donde se cuenten configuraciones clasificándolas por su patrón de
adyacencia a un conjunto testigo puede usarla.

**Su límite, medido.** Reemplazar por esta identidad el argumento espectral de Schur
(`λ_max`) **pierde un factor `√m`**: la identidad captura identidades y energías `ℓ²`,
nunca formas cuadráticas dirigidas.

### 1.2 El principio de no expandir

Éste es el hallazgo metodológico central, y aparece tres veces en el trabajo con la misma
firma. Sea `ω` un indicador y `X` un observable, y supongamos que se quiere acotar
`E[ω·X]/(E[ω]E[X]) − 1`. La ruta natural es expandir `ω = Σ_T λ_T φ_T` en una base de
caracteres y acotar término a término. **Esa ruta puede dar una cota que crece cuando el
objeto decrece.**

Lo medimos: en nuestro caso la cota expandida **crece un factor 7,4–8,5 al pasar de `k=4`
a `k=5`** (cuatro hosts sanos), mientras el objeto real **decrece** en el mismo salto —
entre `4,4×` y `11,8×` según el host, y hasta tres órdenes de magnitud en un caso. La razón es estructural: la
expansión destruye o bien una **independencia por coordenadas disjuntas**, o bien una
**identidad exacta**, y la suma de valores absolutos no puede recuperarlas.

> **Regla operativa.** Antes de expandir, preguntarse qué estructura tiene el objeto
> entero. Si `ω` y `X` dependen de familias disjuntas de coordenadas, el cociente se trata
> directo. Si hay una identidad exacta, se usa. Expandir es el último recurso, no el
> primero.

**Y su corolario cuantitativo**: cuando comparamos la cota estándar de los coeficientes
(`|λ_T| ≤ ρ^{|T|}`) contra los coeficientes reales, la cota **pierde entre 27× y 255×**.

### 1.3 Matar una suma sobre patrones condicionando (Lema D + condicionamiento)

Si `ω` es función **sólo** de un patrón `π` que vive en coordenadas disjuntas de las de
`X`, entonces
```
|Cov(ω, X)| ≤ 2 · max_π | E[X | π] − E[X] | ,
```
y **la suma sobre los `2^{|π|}` patrones desaparece**: queda un máximo, y `ω` no vuelve a
aparecer. En un modelo producto la desviación condicional es **exactamente cero**; en un
host fijo es una correlación entre dos bloques disjuntos, que se acota con el input
espectral. La dependencia en el tamaño del patrón pasa de **exponencial a polinomial**.

### 1.4 Los pisos de fluctuación (la lección negativa más útil)

**Cuatro veces** en este trabajo una cota resultó **insatisfacible por estar debajo de un
piso de fluctuación** — y la cuarta estaba escrita *dentro del lema cuyo propósito era
reparar la tercera*. Las cuatro, con nombre:

1. una hipótesis por-instancia sobre correlaciones de orden `s`, que suponía decaimiento
   `β^{s/2}` donde el **piso CLT es plano en el orden**;
2. un "apretón" del conteo global, por debajo del piso **diagonal** del χ² de trazas;
3. la reparación de ese apretón, que **volvió a introducir** la hipótesis de (1) en otra
   notación;
4. la exención que eximía al núcleo analítico de todo esto, que suponía decaimiento donde
   la medición da piso.

Los dos pisos que encontramos:

- **piso CLT**: las correlaciones centradas de orden `s` no decaen como `β^{s/2}`; son
  **planas** en el orden, al nivel `m^{−1/2}`. Verificado en cuatro escalas.
- **piso diagonal**: el χ² de trazas tiene un piso `2^{ℓ}/n` que viene de los términos
  `u = u′` y que ninguna hipótesis sobre **pares** puede tocar — medido, es el **100 %**
  del valor.

> **Regla operativa.** Antes de celebrar una cota apretada: separar la parte diagonal de la
> off-diagonal y preguntar cuál domina; y comparar la cota propuesta contra el piso de
> fluctuación del objeto.

### 1.5 Transferencia de momentos sin reemplazo (Lema M)

`|E_S[Π_{v∈S} w_v] − w̄^s| ≤ 2s²M^s/n` para `S` uniforme de tamaño `s`. Subsume la
recurrencia de tres términos de Krawtchouk que usábamos antes, con **mejor constante** y
**sin su condición lateral**, en una prueba de tres líneas.

### 1.6 Re-centrado por pares con perfil estimado (identificabilidad)

Un host con perfil de densidad tiene energía espectral alta y sale de la clase donde el
aparato funciona. Mostramos que **re-centrar por pares con el perfil estimado del propio
host** —sin oráculo— baja la energía **19×** hasta el nivel de un grafo aleatorio, no
degrada entre `m = 1024` y `m = 2048`, y **cuesta cero** en la cota final (no borra vértices). El estimado
iguala al oráculo: el perfil es identificable desde los grados.

### 1.7 Dos mecanismos de la parte estructural

**Both-sides.** Para un par de vértices con vecindades casi iguales, **los dos lados
comunes son grandes simultáneamente**: el acuerdo se parte exacto en "ambos adyacentes" y
"ambos no adyacentes", y la ventana de grados acota el complemento. Permite explotar un par
casi-gemelo sin elegir color de antemano.

**Composición off-diagonal.** Un conjunto bicolor completo hacia el resto compone con la
región de Ramsey dando `(B_R + B_B)/2 + g·L`: se eligen los dos índices de Ramsey de modo
que las dos ramas se igualen. ⚠ **Requiere `|B_R − B_B| ≤ 2g·L`** — sin esa hipótesis el
reparto muy asimétrico no alcanza el valor (con `B_B = 0` el óptimo es `2gL`, no `3gL`).
En nuestro uso el margen es 32×. Esto convierte un supuesto de contabilidad en un lema.

### 1.8 Método: computar el techo antes de invertir

Dos veces evitamos meses de trabajo computando primero **el techo de una ruta** —el mejor
resultado que podría dar si todo saliera bien— y comparándolo con lo necesario. Una ruta
quedó descartada así, y otra se rescató al descubrir que su techo estaba mal calculado.
Junto con esto: **fijar los criterios de corte antes de medir**, y **correr todo criterio
nuevo primero sobre un caso ya probado** — de siete criterios que fallaron, todos
resultaron defectos de calibración que la teoría explicaba, y cuatro **confirmaron** la
prueba que testeaban.

---

## 2. Resultados

Sea `g := 1/log₂ B` la constante que da el piso de Ramsey vigente, con
`R(k,k) ≤ B^{k+o(k)}`. Hoy `B = 3,7992…` (Gupta–Ndiaye–Norin–Wei 2024) y `g = 0,51929…`.
Enunciamos los resultados **en términos de `g`**, porque el aporte es el excedente y no
el valor absoluto: si `B` mejora, el piso sube y el excedente es lo que sobrevive.

> **Teorema 1.** Sea `δ < δ* = 0,0356`. Existe `n₀(δ)` tal que todo grafo `G` de orden
> `n ≥ n₀(δ)` **cuyo host tras el preprocesamiento (Definición 3.1 —
> cuatro pasos: normalización de grados, WLOG de densidad, ventana, re-centrado por
> pares) satisface las hipótesis de host (H1) y (H2)** cumple `F(G) ≥ (½+δ)·log₂ n`.
>
> **(H1) gap de gemelos.** Para todo par `u ≠ u′` fuera de `L`:
> `⟨z_u, z_{u′}⟩ / n ≤ 1 − 2ε₀`, **de un solo lado**, con `z` los centrados normalizados
> por columna sobre la población `V∖L` y `n = |V∖L|`. La hipótesis se instancia con
> `ε₀(δ) = (1 − 2^{−2δ/(½+δ)})/2` — en `δ*` da `0,04401`.
> **(H2) clase espectral.** `B_spec := λ_max(X)²/m ≤ m^{ε₀'}` tras el preprocesamiento.
>
> ⚠ **Son DOS hipótesis de host, no una.** Hay hosts que cumplen (H1) con holgura (gap
> medido `0,38–0,42` contra el `0,044` exigido), están normalizados, **y violan (H2)** —
> el adversario de §4(a) es uno. Las dos son independientes y ninguna implica la otra.
>
> *Etiqueta: **Condicional** a (H1), (H2) y a la vara de cancelación (**Medido**, no
> Probado). Lo medido, en las tres familias sobre la curva operativa (`k = 3..7`):
> `Σ^{1/k} = 1,62–1,88` en los dos hosts sanos contra una vara de `1,947` — **5/5 en
> ambos**, con un margen **certificado** de **2,8 %** en el peor punto (criterio S2, la
> cota superior conservadora; la estimación puntual da 3,6 %, pero a `k = 7` se apoya en
> celdas que no se resolvieron, así que el número que se cita es el de S2); y el control
> adversarial
> **supera** la vara (`1,9554`), así que el criterio no se cumple por vacuidad.
> ⚠ `Σ^{1/k}` **crece con `k`** (pendiente `+0,044`), pero **la vara crece más rápido**
> (`+0,055`): el margen relativo no se cierra. **Hay que citar las dos cosas juntas** —
> con la vara leída como constante, la extrapolación ingenua da un cruce en `k ≈ 9` que
> no ocurre.*

> **Teorema 2.** `liminf_{n→∞} f(n)/log₂ n ≥ g + Δ`, con **`Δ = 0,0031`**, sin la
> hipótesis (H1).
>
> *Etiqueta: **Condicional** a (H2), a la vara, **y a tres ítems abiertos del mecanismo
> estructural**: la cota exacta de both-sides, la reparación del peel acumulativo, y el
> hueco de clase por escala. El propio checklist interno registra T2 como **no cerrado en
> mecanismo**; esta etiqueta es estrictamente **más débil** que la del Teorema 1 y así
> debe presentarse.*

**Por qué `liminf` y no un `sup` alcanzado.** El `Δ` sale de optimizar `δ′(δ)`, que es
**estrictamente creciente** en `δ` sobre `[0, δ*)`: no hay máximo interior. Y `δ*` es a su
vez un supremo sobre el parámetro `γ` del layer-cake, tampoco alcanzado. **Doble supremo
no alcanzado** ⟹ el enunciado correcto es un `liminf`, y para cada `δ` fijo hay un `n₀(δ)`
que **no es uniforme en `δ`**.

**Cómo se relaciona con el Teorema 1.** El Teorema 1 pide (H1); el Teorema 2 no. La
diferencia la hace el mecanismo estructural, que **se dispara exactamente cuando (H1)
falla**: si el host la cumple, corre el Teorema 1; si no, el par que la viola se explota
por §1.7 y se recursa en un host menor. En las escalas donde corre el Teorema 1, (H1) vale
por construcción. **(H2) NO se elimina por esta vía y queda en los dos teoremas.**

El intercambio **cuesta**: `Δ = 0,0031` contra el `δ* = 0,0356` del Teorema 1. Formalmente,
el mecanismo sólo aporta cuando `δ > g − ½ = 0,01929` — que es el umbral **derivable** en
una línea (`δ′(δ) = g − ½` exactamente ahí, y por debajo la fracción bancada sale del
dominio del modelo). ⚠ *En versiones previas circuló un umbral `0,0273` sin derivación;
no lo usamos.*

> **Observación (sobre cómo leer el número).** `g + Δ = 0,5224` con el `B` vigente. No
> corresponde presentarlo como "`0,5224` contra `0,5193`" sin decir que **el excedente es
> `Δ = 0,0031` y que el mecanismo se anula si `B` baja ~4 %**. Escrito como `g + Δ`, el
> enunciado sobrevive a que mejore Ramsey; escrito como `0,5224`, no.

> ⚠ **El `n₀` es astronómico, y más de lo que declaramos antes.** No lo domina el ensamble
> (`2^45`) como decía una versión previa de este esqueleto: lo domina el layer-cake, vía
> `log₂ n₀ ≳ (w₃/δ)·log log n`. Con los `(γ, δ*, w₃)` de la fuente,
> **`log₂ n₀` va de `2,5·10⁴` a `3,1·10⁶`** según `γ` — o sea `n₀` del orden de
> `2^{10⁴}`–`2^{10⁶}`. Hay que declararlo así.

---

## 3. El aparato

Esta sección explica cómo se encadenan las piezas. La idea de conjunto es simple de
enunciar: **queremos contar cuántos subconjuntos de vértices inducen un subgrafo regular,
y para eso los clasificamos por su patrón de adyacencia hacia un conjunto testigo.** Todo
lo demás es controlar que esa clasificación se comporte como uno espera.

### 3.1 Preliminares exactos

Fijado un conjunto testigo `L` y una población `U` sobre la que promediamos, cada vértice
`u ∈ U` tiene una **traza**: el patrón de adyacencias hacia `L`, un vector de `{0,1}^{|L|}`.
Las trazas parten `U` en `2^{|L|}` celdas. Si el host fuera aleatorio, la celda `τ`
tendría `|U|·p_τ` vértices; la pregunta de fondo es cuánto se desvía de eso.

El instrumento central (§1.1) traduce esa desviación a un lenguaje distinto. Definiendo
`z_v(u)` como la indicadora de adyacencia centrada y normalizada por la densidad empírica
de la columna `v` **sobre `U`**, y `T_S(f) = Σ_u f(u)·Π_{v∈S} z_v(u)`:

```
Σ_{S⊆L} T_S(f)²  =  Σ_τ (Σ_{u ∈ celda τ} f(u))² / p_τ .
```

La prueba es una cancelación: si `u` y `u′` difieren en la coordenada `v`, el factor
`1 + z_v(u)·z_v(u′)` se anula **idénticamente**, y sólo sobreviven los pares con la misma
traza. **Etiqueta: Probado exacto** (verificado a `1e−14`, y a `1e−13` a escala 4096).

⚠ **La cancelación exige que `q_v` sea la misma para todos los `u` de la población.** Es
una condición real, no un detalle: con un centrado que dependa del par `(u,v)` el residuo
es `O(1)` y **ninguna versión del lado derecho salva la identidad**. Por eso el
preprocesamiento (§3.3) y la definición del estadístico operan a niveles distintos.

A esta identidad se le suman tres piezas cortas: una **transferencia** que convierte
promedios de productos sobre subconjuntos en potencias del promedio simple, con error
`O(s²M^s/n)` (**Probado exacto en racionales**); una **disyunción de coordenadas** (§1.3)
que dice qué aristas lee cada objeto; y **Markov** en su forma de masa típica, que es lo
que produce el cuantificador *"todos salvo una fracción `m^{−δ}`"* con el que trabaja toda
la recursión.

### 3.2 El input de host

Todo el lado probabilístico descansa en **un solo parámetro**. Escribiendo `X` para la
matriz de signos del host, la desigualdad de energía

```
Σ_{u≠v} ⟨x_u, x_v⟩²  =  tr(X⁴) − m³  ≤  λ_max(X)²·m²
```

acota la cantidad total de correlación entre pares de filas por el mayor autovalor.
Llamamos `B_spec := λ_max²/m`. **Etiqueta: Probado** (Frobenius más
`Σλ⁴ ≤ λ_max²Σλ²`). Su papel es el de un presupuesto: cuántos pares de vértices pueden
estar fuertemente correlacionados, y cuán fuerte.

### 3.3 Preparación del host

El aparato no corre sobre un grafo arbitrario sino sobre su **host preprocesado**
(Definición 3.1), que se obtiene en cuatro pasos: normalización de grados —una sola vez,
con costo constante absorbido en el `o(log n)`—; complementación si hace falta para tener
densidad `≥ ½`; una ventana de grados que se mantiene con una dicotomía barata (si una
fracción `≥ 1/log²m` de vértices cae fuera, la rama estructural cierra esa escala; si no,
se borran, acumulando y cortando); y un **re-centrado por pares** con el perfil estimado
del propio host.

Ese último paso merece un comentario, porque es donde el aparato se gana el derecho a
existir: un host con perfil de densidad tiene energía espectral alta y **queda fuera** del
régimen donde todo lo anterior funciona. Medimos que re-centrar por pares —usando el
perfil **estimado de los grados**, sin oráculo— baja la energía de `75,8` a `3,99`, el
nivel de un grafo aleatorio, sin degradar al doblar `m` y **sin costo** en la cota final,
porque no borra vértices.

⚠ **Pero medir no es probar.** El re-centrado **apunta** a la hipótesis (H2) y no la
garantiza: no tenemos un teorema que diga que siempre la restablece. Por eso (H2) figura
como hipótesis del Teorema 1 y no como consecuencia del preprocesamiento.

### 3.4 El conteo global

Aplicando §3.1 con `f ≡ 1` se obtiene el estadístico `Q(L)` que mide la desviación de las
celdas respecto de lo esperado. **Su estructura tiene dos partes que se comportan de
manera opuesta**, y separarlas es lo que hace funcionar el argumento:

- una parte **diagonal** (los términos `u = u′`), que vale `2^{|L|}/|U|` y es
  **irreducible**: no hay hipótesis sobre pares de vértices que la toque, porque no
  involucra pares;
- una parte **off-diagonal**, que es donde vive la hipótesis (H1) y la única que fluctúa.

La primera es determinista dado el host, salvo un error que el input de §3.2 controla. La
segunda se acota con la hipótesis de gemelos y se convierte en el cuantificador de la
recursión por Markov. **Etiqueta: corolario de §3.1**, y ésa es la simplificación: no es
un lema propio.

⚠ (H1) se usa **de un solo lado**. Los pares fuertemente **anti**-correlacionados existen,
están dentro del régimen y no son explotables por el mecanismo estructural; pero para el
estadístico normalizado el factor correspondiente es no negativo, de modo que el producto
no se descontrola por abajo y alcanza con acotar de un lado.

### 3.5 La identidad que conecta las dos mitades

La energía de sesgos que aparece en la recursión y el estadístico `Q` de trazas **son el
mismo objeto**, coeficiente a coeficiente. No es una analogía ni una cota en ambas
direcciones: es un renombre, y se verifica a `1e−15`.

Esa identidad se usa nivel por nivel en la recursión, y para eso hace falta un **puente**:
una descomposición exacta de `Q` sobre un conjunto ampliado en términos de las celdas del
conjunto anterior. Es un corolario de §3.1 y se verifica exacto (`2e−15` en seis
configuraciones). **Sin él**, el enunciado por nivel se degrada por un factor `m^{0,09}` —
que el presupuesto tolera, pero deja el resultado más débil de lo enunciado.

### 3.6 El núcleo analítico

Queda **una** prueba larga irreducible: una ley de conservación que relaciona los grados
internos de una configuración con los parámetros de la ventana, y que se demuestra por un
doble conteo exacto, sin residuos ni exclusiones. **Etiqueta: Probado exacto.**

El resto del núcleo, que en versiones anteriores eran dos pruebas largas más, colapsa en
un solo paso gracias a §1.2–§1.3. El objeto es siempre el mismo cociente: **el promedio de
una desviación condicionado a que la configuración sea admisible, contra el promedio sin
condicionar**. La admisibilidad lee las aristas internas de la configuración; la desviación
lee las externas. Son familias disjuntas, así que en un modelo producto el cociente es
exactamente 1, y en un host fijo la diferencia es una correlación entre dos bloques
disjuntos —de orden acotado por el tamaño de la configuración, no por el número de
coordenadas— que el input de §3.2 controla. **Etiqueta: Reducción validada**; el control
adversarial separa por `6–10×`.

### 3.7 Dónde se agota el margen

La última pieza combina el conteo con la rama estructural, y es donde entra Ramsey
off-diagonal. El resultado es el `δ*` de los teoremas, y no es una cota puntual sino una
**envolvente** sobre una banda de razones entre los dos índices de Ramsey. **Etiqueta:
cuenta verificada por cinco vías independientes**, con grillas que no mueven el valor.

---

## 4. Los límites de la arquitectura: qué muestra cada obstrucción

Cuatro obstrucciones, cada una con **lo que realmente muestra** — que en dos casos es
menos de lo que la versión anterior de esta sección afirmaba.

**El techo es una envolvente, no una cota puntual.** El `δ*` queda determinado por `h(λ)`
sobre toda la banda `λ ∈ [2,3]`, con el mínimo **plano**: mejorar la cota de Ramsey en un
solo `λ` no compra nada (`λ = 2,5` está a `0,01 %` del binding), y para ganar `1 %` hay que
mejorar `h(λ)` un `2,6 %` **en toda la banda**. Esto **endurece** el cierre respecto de la
lectura ingenua "el resultado cuelga de una cota de Ramsey".

**Y el progreso en Ramsey diagonal juega en contra.** El piso heredado y nuestro techo
salen de la misma función y se mueven en direcciones opuestas: medimos que **el piso sube
`1,7×` más rápido que `δ*`**. La ventana de supervivencia frente a mejoras en la constante
diagonal es de **`8,2 %`**; el último salto histórico (CGMS → GNNW) fue de `4,8 %`.

**(a) Incremento de densidad y regularidad débil.** Hay un adversario explícito
—partición en `m^C` clases, cada una alineada a un patrón propio, con el desacuerdo
colocado adversarialmente— sobre el que **ningún mecanismo de extracción de un patrón
supera `m^{1−C}`**. ⚠ **Alcance exacto**: esto vale **en general**, no dentro de nuestra
clase espectral — de hecho ese adversario tiene energía `Ω(m^{0,45})` y **nuestra propia
hipótesis lo excluye**. Eso no cierra la ruta dentro de la clase; lo que da es un **chequeo
de consistencia entre dos ramas del argumento**: la construcción que bloquea la extracción
es exactamente el objeto que la cota espectral prohíbe.

**(b) Cosechar cancelación de signos en las colas.** Un lema de mismo signo muestra que,
**en los niveles pares y dentro de su región de validez**, los términos malos entran todos
con el mismo signo: ahí no hay cancelación que explotar. ⚠ **El régimen es más chico de lo
que parecía** (cuantificado en el gate, con Krawtchouk exacto en racionales):
**(i)** en niveles **impares** con sesgo negativo los coeficientes **sí alternan**
(, , , , con los pares positivos)
⟹ **ahí sí hay cancelación disponible**, y el enunciado no la excluye;
**(ii)** la condición de validez  sólo cubre los primeros niveles:
 a ,  a ,  a  — contra los ,  y
 que la curva pide. ⟹ **el lema cubre el tramo bajo, no todos los niveles.**
Enunciarlo con esas dos restricciones, o probar la positividad en la región verdadera.

**(c) Pivotes iterados con incremento.** El argumento es de **inclusión**: esos
movimientos ya están dentro de la maquinaria que define la envolvente, de modo que su
techo es esa misma envolvente. ⚠ **Es el más débil de los cuatro**: descansa en una
lectura de la prueba de referencia, no en un cálculo propio. Enunciarlo como lo que es —
una razón para no invertir ahí, no un teorema.

**(d) Quitar la hipótesis de host por la vía estructural.** ⚠ **No es un entierro**: la
vía **funciona** — es la que produce el Teorema 2 — pero **no conserva `δ`**. El
intercambio cuesta, y lo que queda tras pagarlo es `δ′ = 0,0224` contra `δ* = 0,0356`.
Es decir: *no se puede eliminar la hipótesis conservando la constante*, y esa es la razón
por la que los dos teoremas tienen valores distintos.

**La pregunta que queda viva.** El aparato mide cocientes entre el conteo de subgrafos
regulares en una subclase y en el caso general. Si una **ganancia multiplicativa constante
uniforme** sobre una subclase razonable pudiera iterarse, cualquier `α > 1` compondría
hasta `n^{Ω(1)}`. No lo logramos, pero el aparato de §1 calcula exactamente ese cociente, y
las obstrucciones de arriba dicen dónde **no** buscarlo.

## 5. Trabajo relacionado

**Cotas superiores.** La construcción de Alon, Krivelevich y Sudakov da grafos con
`F = O(√n log^{3/4} n)`, y Dyson y McKay la mejoran a `(√(2e)+o(1))·√n` con un modelo de
probabilidades por vértice. El régimen superior está, entonces, en `n^{1/2+o(1)}`: muy
lejos del `log n` donde viven las cotas inferiores, y esa distancia es la que hace difícil
el problema.

**Cotas inferiores.** Las que conocemos pasan por `F ≥ hom`: todo clique y todo
independiente induce un subgrafo regular, así que cualquier mejora de Ramsey diagonal se
traduce mecánicamente en una mejora de `f`. La cota vigente usa `R(k,k) ≤ 3,7992^{k+o(k)}`
(Gupta–Ndiaye–Norin–Wei), que da `0,5193·log₂n`. **Nuestro aporte es el excedente sobre
esa constante, y el mecanismo que lo produce no es Ramsey** — aunque, como discutimos en
§4, el resultado sigue encajado entre dos cotas de Ramsey.

**Grafos aleatorios.** Krivelevich, Sudakov y Wormald muestran que en `G(n,½)` el mayor
inducido regular tiene tamaño `n^{2/3+o(1)}`. Ese resultado usa independencia de aristas y
concentración binomial, y **no se transfiere** a grafos pseudoaleatorios: no hay un teorema
del tipo "jumbled implica `F` grande". Esa ausencia es la que fuerza el camino largo que
recorremos acá.

**Normalización.** El teorema de extracción casi-regular de Alon–Krivelevich–Sudakov es lo
que nos permite trabajar sobre hosts con grados controlados sin perder generalidad, y es el
paso (P1) de nuestra Definición 3.1.

**Herramientas que no se aplican.** Catalogamos y descartamos con razón explícita más de
una docena de técnicas estándar sobre este problema —contenedores, pseudoaleatoriedad rala,
métodos aditivos, entropía, graphons, entre otras—. La razón común es que la construcción
extremal es **estructuralmente heterogénea** en su perfil de probabilidades, no en sus
grados, y las técnicas mencionadas piden homogeneidad de un tipo u otro.


---

## Checklist de salida

```
BLOQUEA:
  [x] revalidar el paso central con la admisibilidad real   ✔ HECHO (discrimina 6–10×)
  [x] órdenes superiores en la cota condicional             ✔ HECHO por TELESCOPIO arista
                                                             por arista (no expandir: el
                                                             mismo principio de §1.2)
  [x] bookkeeping del peel acumulativo                      ✔ HECHO (deg ≥ q⁺−O(ε) y K
                                                             Lipschitz)
  [x] fijar ε₀ en UN lugar y la tabla de notación           ✔ NOTACION_2026-08-16.md
                                                             (ε₀ ∈ [0,0440, 0,068], y las
                                                             4 colisiones de nombre)
RESUELTOS en la 4a pasada (por DESAPARICION, no por reparacion):
  [x] la reparacion del ensamble          ✔ NO HAY QUE ESCRIBIRLA: sin expandir, el
                                            ensamble y E.2 son el MISMO objeto
  [x] si el ensamble es "prueba larga"    ✔ NO lo es — queda UNA sola (S1.1)
  [x] propagar la etiqueta a RAM_cierre   ✔ hecho
NO BLOQUEA:
  [x] la vara: spread y twin                                ✔ HECHO — 5/5 en ambos hosts
                                                             sanos (k=3..7), twin supera la
                                                             vara, margen CERTIFICADO 2,8 %
                                                             (S2; el puntual 3,6 % no está
                                                             certificado a k=7)
  [ ] resolver las celdas noresu de k=5 y k=7               ⚠ NO son "3 de 9": en k=7 son
      en gnp y spread                                        dos clases de peso ENTERAS
                                                             (w=2, w=3). Sin eso no se
                                                             escribe "celdas resueltas"
                                                             salvo k<=4.
  [ ] el exponente de la fluctuación de muestreo            (reserva medible)
  [x] el n₀                                                 ✔ CORREGIDO — lo domina el
                                                             layer-cake (log₂n₀ ~ 10⁴–10⁶),
                                                             NO el ensamble (2^45 era falso)
FALTA ESCRIBIR (lo grueso ya está; queda pasar a LaTeX):
  [x] §3 técnica en prosa                                   ✔ HECHO
  [x] §5 trabajo relacionado                                ✔ HECHO
  [ ] las referencias con sus citas formales
  [ ] las demostraciones completas de §3.1 y §3.6
ANTES DE ENVIAR: checklist enunciado-por-enunciado contra el estado + pasada adversarial.
```
