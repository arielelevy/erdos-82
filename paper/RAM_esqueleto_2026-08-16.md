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
> ambos**, con un margen de **3,6 %** en el peor punto; y el control adversarial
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

## 3. El aparato (secciones técnicas)

**§3.1 Preliminares exactos.** LM1 (§1.1) · Lema M (§1.5) · Lema D (§1.3) · Markov
masa-típico. *Todos **Probados exactos**, con verificación numérica a precisión de máquina.*

**§3.2 El input de host.** Una desigualdad de energía (`Σ_{u≠v}⟨x_u,x_v⟩² ≤ λ_max²m²`)
define el único parámetro de host del que depende todo el lado probabilístico. *Probado.*

**§3.3 Preparación — la Definición 3.1.** Los cuatro pasos del preprocesamiento:
normalización de grados (una vez, costo  absorbido en el ), WLOG de
densidad por complementación, ventana de grados (dicotomía barata con borrado acumulativo),
y re-centrado por pares con perfil estimado (costo **cero** bits). ⚠ **El paso 4 apunta a
(H2) pero no la garantiza**: la restablece en los regímenes medidos, sin teorema que lo
asegure — por eso (H2) es hipótesis y no consecuencia. *Probado + Medido; la definición
unifica cinco lecturas distintas que circulaban en las notas internas.*

**§3.4 El conteo global.** El χ² de trazas tiene un piso diagonal irreducible; lo que
fluctúa es sólo la parte off-diagonal, y ahí sí actúa la hipótesis de gemelos —**de un
solo lado**, porque los pares anti-gemelos existen, están en la clase y no son
explotables. *Corolario de §3.1.*

**§3.5 La identidad `ε₂ ≡ Q` y el árbol.** La energía de sesgos **es** el χ² de trazas,
coeficiente a coeficiente. Un puente exacto permite usarla nivel por nivel en la recursión.
*Probado exacto.*

**§3.6 El núcleo analítico — una sola prueba larga.** La ley de conservación de la
ventana (doble conteo exacto) es la única pieza irreducible. El paso de correlación y el
ensamble en base sesgada **son el mismo objeto**: sin expandir, los dos son el cociente
`Avg[w*X] / (Avg[w] * Avg[X])`, y el Lema D lo mata (§1.2–§1.3). La identidad del ensamble
—la masa de ventana se cancela algebraicamente— se conserva como identidad exacta.
*Etiquetas: la ley de conservación **Probado exacto**; el cociente **Reducción validada**
(el control discrimina 6–10x). ⚠ La ruta vieja expandía en una base y partía el objeto en
numerador y denominador; esa maquinaria — y los objetos que sólo vivían dentro de ella —
desaparece.*

**§3.7 La conjunta y `δ*`.** Aquí entra Ramsey off-diagonal, y aquí se agota el margen.
*Cuenta verificada por cinco vías independientes.*

**§3.8 Apéndice A — la parte estructural (Teorema 2).** Both-sides, composición
off-diagonal, y una dicotomía de ventana con peel acumulativo.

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
  [ ] la vara: spread y twin con celdas resueltas           (corriendo)
  [ ] el exponente de la fluctuación de muestreo            (reserva medible)
  [ ] el m₀ del ensamble (≥ 2^45, domina el n₀)             (declararlo en el enunciado)
ANTES DE ENVIAR: checklist enunciado-por-enunciado contra el estado + pasada adversarial.
```
