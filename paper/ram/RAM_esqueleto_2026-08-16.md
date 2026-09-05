# Contar subgrafos regulares con identidades de traza: un aparato no-Ramsey, y lo que deja para el problema de Erdős #82

**Esqueleto del manuscrito — 2026-08-16.** Escrito a mano sobre la cadena
post-reparaciones. **Cada enunciado lleva su etiqueta interna** (regla del repo: nada sale
con etiqueta superior a su estado). Plano: `RAM_simplificacion_v2_2026-08-16.md`.

> **Material incorporado 04/09 para la iteración:**
> [`iteracion_raices_2026-09-04.md`](../../documentos/iteracion_raices_2026-09-04.md).
> **Probado (álgebra y verificación local):** el paso de conteo con error
> `sum_T sqrt(e_T b_w(T))`, la inducción bajo `a(w)=Kw`, `c(w)=sqrt(Kw^2)`
> y el lema unimodal `sum C_p g/sum A_p g <= (1+sqrt(2))/2` para perfiles
> con `max g<=sum g/2`, propiedad preservada por ambos operadores.
> Pruebas completas y controles reproducibles en la nota.
> **Reducción / Abierto:** transporte de ese lema a las celdas con `J0` real.
> Sin gate independiente. No convierte T1/T2 en teoremas incondicionales.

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
piso de fluctuación** — y **la tercera estaba escrita *dentro del lema cuyo propósito era
reparar la segunda***. Las cuatro, con nombre (⚠ el emparejamiento importa y una versión
previa lo tenía corrido un lugar, contradiciendo a su propia lista):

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
- **piso diagonal**: el χ² de trazas tiene un piso **exactamente `(2^ℓ−1)/n`** que viene
  de los términos `u = u′` y que ninguna hipótesis sobre **pares** puede tocar — medido, es
  el **100 %** del valor. ⚠ Dos precisiones que la reparación necesita: el piso **no es
  constante en `L`** —fluctúa, y la fluctuación escala con la asimetría de densidad: medida
  a `m = 2048`, la desviación pasa de `4·10⁻⁵` en `q̄ = ½` a `1,4·10⁻³` en `q̄ = 0,544`,
  un factor `30×`—, y **su control no viene del input espectral** sino de Cauchy–Schwarz
  sobre la misma identidad: es determinista por `L`, sin stack, sin Markov. Eso es
  precisamente lo que la reparación gana, y atribuirlo al input espectral la debilita.

![Piso CLT](figuras/piso_clt.svg) ![Piso diagonal](figuras/piso_diagonal.svg)

*Figura 2: izquierda, las correlaciones de orden `s` son planas al nivel `m^{−1/2}` en vez
de decaer como `β^{s/2}` (trazos). Derecha, el término diagonal del χ² es el 100 % del
valor total, así que ninguna hipótesis sobre pares puede bajarlo.*

> **Regla operativa.** Antes de celebrar una cota apretada: separar la parte diagonal de la
> off-diagonal y preguntar cuál domina; y comparar la cota propuesta contra el piso de
> fluctuación del objeto.

![Objeto vs cota](figuras/no_expandir.svg)

*Figura 4: el mismo par de configuraciones, medido de dos maneras. La cota que se obtiene
expandiendo en la base de caracteres **crece** de `k=4` a `k=5`; el objeto que acota
**decrece** en el mismo tramo.*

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

⚠ **Y hay que decir cuál de las dos formas se usa, porque no son equivalentes.** En el
material interno conviven una forma **aditiva** (`hom ≥ banco + (½+δ)log₂m_i`) y una de
**máximo** (`hom ≥ max((½+δ)L_rem, B/2 + g·L_rem)`). La distinción no es de gusto: para
`hom` la aditiva vale cuando las dos partes son homogéneas del mismo color, pero **para `F`
no**, y el álgebra que las separa es de un renglón. Si `B` es completo en su color hacia
`R`, e `R` induce un regular de grado `d_R`, entonces la unión es regular sólo si

```
d_R + |B| = (|B| − 1) + |R|   ⟺   d_R = |R| − 1   ⟺   R es un clique
```

⟹ **pegar un banco a un regular cualquiera no da un regular**: sólo si el regular es un
clique. La forma aditiva es legítima para `hom`; para `F` en general hay que usar la de
`max`. El manuscrito usa la de `max` y debe decirlo explícitamente.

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

> **Teorema 1.** Sea `δ < δ* = 0,0356`. ⚠ *(El rango con contenido es más chico que el
> nominal: para `δ ≤ g − ½ = 0,01929` la conclusión `(½+δ)log₂n` **no supera el piso
> incondicional** `g·log₂n`, así que el intervalo útil es `(0,01929, 0,0356)`, de ancho
> `0,0163` — menos de la mitad de `(0, δ*)`. Y en `δ = 0` la hipótesis (H1) es vacía:
> `ε₀(0) = 0` la vuelve `⟨z_u,z_u′⟩/n ≤ 1`, que vale siempre por Cauchy–Schwarz.)*
> Existe `n₀(δ)` tal que todo grafo `G` de orden
> `n ≥ n₀(δ)` **cuyo host tras el preprocesamiento (Definición 3.1 —
> cuatro pasos: normalización de grados, WLOG de densidad, ventana, re-centrado por
> pares) satisface las hipótesis de host (H1) y (H2)** cumple `F(G) ≥ (½+δ)·log₂ n`.
>
> **(H1) gap de gemelos.** Para todo par `u ≠ u′` fuera de `L`:
> `⟨z_u, z_{u′}⟩ / n ≤ 1 − 2ε₀`, **de un solo lado**, con `z` los centrados normalizados
> por columna sobre la población `V∖L` y `n = |V∖L|`. La hipótesis se instancia con
> `ε₀(δ) = (1 − 2^{−2δ/(½+δ)})/2` — en `δ*` da `0,04401`.
> **(H2) clase espectral.** `B_spec := λ_max(X̃)²/m ≤ m^{b₀}` con `b₀ = 0,20`, donde `X̃`
> es la matriz **re-centrada** del host preprocesado y `λ_max := max_i|λ_i|`.
> ⚠ Tres precisiones que el enunciado necesita y que una versión previa omitía: **(i)** la
> hipótesis es sobre `X̃`, no sobre la matriz de signos —sobre ésa es falsa en casi toda la
> clase, por un spike de rango uno `Θ((2q̄−1)²m)`—; **(ii)** `b₀` **no** es el `ε₀` del gap
> de gemelos: son dos constantes distintas que hasta el 16/08 compartían símbolo, y la
> banda de `b₀` es `(0,1424, 0,45)` porque la cadena pide `δ < b₀/4` con `δ` hasta `δ*` y
> el adversario de §4(a) debe quedar afuera; **(iii)** se pide **en cada escala** que la
> recursión visita, `(H2_i)`, porque **no es hereditaria** —verificado: `λ_max` queda casi
> invariante mientras `m` encoge, así que `B_spec` infla— pero **no necesita serlo**: el
> corte espectral la re-establece en cada escala sin borrar vértices, y lo que se paga es
> la absorción del subespacio removido (rank medido `1–14`, `O(log³m)` por el Lema F.1;
> ver `figuras/h2_escala.svg`),
> vía una cota de unión sobre las `O(log m)` escalas. *Etiqueta: **Probado módulo
> redacción** (16/08). Lo que lo cierra es que la recursión **no baja a escala chica**: el
> bancado consume sólo `σ = 0,0318` de `log₂n`, así que la escala terminal es `n^{0,968}`
> y `m_i^{−κ}` no se degrada. La condición se aprieta de `δ < κ` a `δ < (1−σ)κ = 0,0484`,
> que `δ*= 0,0356` cumple con margen `1,36×`; y aguanta hasta `σ = 0,288`, o sea **9,1×**
> el `σ` real.*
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

> **Teorema 2.** Sea `𝒞` la clase de grafos cuyo host preprocesado satisface (H2). Entonces
> `liminf_{n→∞} f_𝒞(n)/log₂ n ≥ g + Δ`, con **`Δ = 0,0031`** y `f_𝒞` el mínimo **sobre `𝒞`**,
> sin la hipótesis (H1).
>
> ⚠ **El cuantificador va adentro, no en la etiqueta.** `f(n)` es un mínimo sobre *todos*
> los grafos de orden `n`, y §2 ya dijo que hay hosts que violan (H2); enunciar
> `f(n) ≥ …` "condicional a (H2)" sería condicionar sobre un antecedente que el propio
> texto declara falso, y el enunciado quedaría vacío. Con `𝒞` explícita el teorema es
> verdadero y su alcance es visible: **no** es una cota para el problema de Erdős tal como
> se plantea, sino para la clase.
>
> *Etiqueta: **Condicional** a (H2), a la vara, y a los ítems abiertos del mecanismo
> estructural. ⚠ **La lista de esos ítems estaba desactualizada**: los dos que encabezaban
> —la cota exacta de both-sides y la reparación del peel acumulativo— **ya están cerrados**
> en la fuente (DIC-B4 probado con la cota corregida; DIC-B5(b) reparado pelando de forma
> acumulativa), y el tercero, el hueco de clase por escala, se cerró el 16/08 como
> **Reducción** vía `(H2_i)`. Lo que queda realmente abierto es otra cosa:*
>
> - *los **anti-gemelos** (`w̃ ≈ −1`): están **en clase**, tienen ventana perfecta y
>   `both → 0`, o sea que son **imbancables**. El arreglo —pedir el gap de **un solo
>   lado**— ya está incorporado en (H1), pero hay que escribirlo como parte del teorema y
>   no como una convención de la definición;*
> - *la hipótesis `|B_R − B_B| ≤ 2g·L_f` de DIC-B3.1 (margen medido `32×`) y el
>   encogimiento por `η`;*
> - *la nota de re-entrada, que sigue sin escribirse.*
>
> *Con la lista corregida la etiqueta sigue siendo estrictamente **más débil** que la del
> Teorema 1, y así debe presentarse — pero por las razones correctas.*

### 2.1 Las etiquetas de un vistazo

Cada pieza con su estado real. **Ninguna afirmación del paper puede llevar etiqueta
superior a la de su fila.**

| pieza | rol | etiqueta | evidencia / reserva |
|---|---|---|---|
| Parseval para trazas (§1.1) | la identidad central | **Probado** | exacto en racionales; `≤ 6·10⁻¹⁴` a `m = 4096` |
| Lema M — transferencia de momentos (§1.5) | subsume la recurrencia | **Probado** | exacto |
| Disyunción de coordenadas (§1.3) | separa admisibilidad de desviación | **Probado** | exacto |
| Ley de conservación (§3.6) | la única prueba larga | **Probado** | doble conteo, sin residuos |
| Puente `Q(L∪F)` (§3.5) | usa la identidad nivel por nivel | **Probado** | `2·10⁻¹⁵`, 6 configuraciones · ⚠ *falta escribirlo como lema* |
| Corte espectral ⟹ (H2) (§3.3 i) | entrega la clase | **Probado** | por construcción · ⚠ *cuesta `δ < b₀/4`* |
| Núcleo analítico (§3.6) | el cociente condicionado | **Reducción validada** | control separa `6–10×` · ⚠ *exponente de `O(m^{−k₁/2})` sin fijar* |
| `(H2_i)` por escala (§2) | (H2) en cada escala | **Reducción** | re-establecida por el corte · ⚠ *falta uniformidad en la escala* |
| Estimador de perfil (§3.3 ii) | re-centrado sin oráculo | **Medido** | `75,8 → 3,99`; estimado = oráculo |
| **La vara** (§3.7) | cancelación en régimen | **Medido** | 5/5, margen certificado `2,8 %`, control discrimina |
| (H1) gap de gemelos | hipótesis de host | **Hipótesis** | hay hosts que la violan |
| (H2) clase espectral | hipótesis de host | **Hipótesis** | independiente de (H1) |
| Anti-gemelos | imbancables por el banco | **Abierto** | arreglo propuesto: gap de un solo lado |
| `\|B_R − B_B\| ≤ 2g·L_f` (DIC-B3.1) | hipótesis de composición | **Abierto** | margen medido `32×` |

**Cómo leer la tabla.** Las cuatro primeras filas son el aparato y están cerradas; lo que
sostiene los números del enunciado *por encima* del piso de Ramsey depende de las filas
**Medido**, **Hipótesis** y **Abierto** — y la más cargada de todas es **la vara**, porque
es la única *Medido* de la que dependen los dos teoremas a la vez.

**Por qué `liminf` y no un `sup` alcanzado.** El `Δ` sale de optimizar `δ′(δ)`, que es
**estrictamente creciente** en `δ` sobre `[0, δ*)`: no hay máximo interior. Y `δ*` es a su
vez un supremo sobre el parámetro `γ` del layer-cake, tampoco alcanzado. **Doble supremo
no alcanzado** ⟹ el enunciado correcto es un `liminf`, y para cada `δ` fijo hay un `n₀(δ)`
que **no es uniforme en `δ`**.

**Qué NO responde.** Dyson y McKay plantean dos preguntas: **Q1**, si `f(n)/log n → ∞`,
y **Q2**, si `f(n) − t(n) → ∞`, donde `t(n) = max{k : n ≥ R(k,k)}` se define con el
`R(k,k)` **verdadero**. El Teorema 2 mejora la constante frente al mejor *upper bound*
conocido para `R(k,k)`, no frente a `R(k,k)` mismo; **no toca Q2**, y no debe presentarse
como un avance hacia ella. Sobre Q1 tampoco: mover una constante no cambia el orden.

**Cómo se relaciona con el Teorema 1.** El Teorema 1 pide (H1); el Teorema 2 no. La
diferencia la hace el mecanismo estructural: si el host cumple (H1), corre el Teorema 1; si
no, el par que la viola se explota por §1.7 y se recursa en un host menor. En las escalas
donde corre el Teorema 1, (H1) vale por construcción. **(H2) NO se elimina por esta vía y
queda en los dos teoremas.**

⚠ **No es un "exactamente", y una versión previa lo escribía así.** El sii no vale en
ninguna de las dos direcciones. Hacia un lado: (H1) es un **máximo** —basta un par para
romperla— mientras que el lema del banco pide **masa**, de modo que en el caso más común
(pocos gemelos, `|V_tw| ≤ m/log²m`) la violación se resuelve **borrando en una sola
pasada**, sin disparar el banco y conservando el gap con `ε₀(1−o(1))`. Hacia el otro: la
rama por ventana de DIC-B5(a) se dispara **sin referencia a (H1)**. Lo correcto es decir
que el mecanismo **cubre** los casos en que (H1) falla con masa, no que se active
exactamente ahí.

El intercambio **cuesta**: `Δ = 0,0031` contra el `δ* = 0,0356` del Teorema 1. Formalmente,
el mecanismo sólo aporta cuando `δ > g − ½ = 0,01929` — que es el umbral **derivable** en
una línea (`δ′(δ) = g − ½` exactamente ahí, y por debajo la fracción bancada sale del
dominio del modelo). ⚠ *En versiones previas circuló un umbral `0,0273` sin derivación;
no lo usamos.*

> **Observación (sobre cómo leer el número).** `g + Δ = 0,5224` con el `B` vigente, y hay
> tres maneras de presentarlo mal.
>
> **(i) El excedente es `Δ = 0,0031`**, no la diferencia contra el techo. Comparar `δ*`
> con `δ′` escritos como `0,0356` contra `0,0031` sugiere un factor `11,5×` que no existe:
> ambos se miden **sobre el piso**, y ahí es `½+δ*−g = 0,01631` contra `Δ = 0,0031`, o sea
> **`5,26×`** (equivalentemente `δ*/δ′ = 1,59×`). Es la comparación que §4(d) hace bien y
> que §2 hacía mal.
>
> **(ii) La ventana de supervivencia de T2 es chica y hay que decirla.** Si Ramsey diagonal
> mejora, `g` sube y nuestro enunciado sube con él —esa es la ventaja de escribirlo como
> `g + Δ`—, pero **deja de aportar** en cuanto `g` sola alcance `0,5224`, es decir cuando
> `B ≤ 2^{1/0,5224} = 3,7692`: una mejora de **`0,79 %`** sobre el `3,7992` vigente.
> El último salto histórico (CGMS → GNNW) fue de **`4,8 %`**, seis veces más grande.
> ⚠ El `8,2 %` que circulaba es la ventana de **T1** (que descansa en `δ*`), no la de T2.
>
> **(iii) Escrito como `0,5224` a secas, el enunciado no sobrevive** a que mejore Ramsey;
> escrito como `g + Δ`, sí — con la reserva de (ii).

> ⚠ **El `n₀` es astronómico, y tiene DOS generadores independientes.** No lo domina el
> ensamble (`2^45`) como decía una versión previa de este esqueleto. Los dos que sí pesan,
> y que hay que declarar juntos porque son del mismo orden:
>
> ```
> layer-cake     log₂n₀ ≳ (w₃/δ)·log log n            2,5·10⁴  a  3,1·10⁶   según γ
> (P2) = AKS     log₂n₀ ≳ log₂(1/γ(ε,½))              1,2·10⁴  a  5,9·10⁴   según ε
>                = 144·ln2/ε² · log₂(6/ε)             (ε = 0,20 / 0,14 / 0,10)
> ```
>
> ⟹ `log₂ n₀ ≳ max` de los dos, o sea `n₀` del orden de `2^{10⁴}`–`2^{10⁶}`. **El segundo
> no figuraba**: la extracción casi-regular de AKS entrega `γ` constante, pero su constante
> es `γ(ε,p) = ½(ε/6)^{144ln(1/p)/ε²}`, que a `ε = 0,14` y `p = ½` ya cuesta `2,8·10⁴`
> bits — del mismo orden que el layer-cake. Y la elección de `ε` **no es libre**: mueve el
> umbral por un factor `4,8×` entre `0,20` y `0,10`.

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

Todo el lado **probabilístico** descansa en un solo parámetro — pero el resultado tiene
**dos** hipótesis de host, y la otra, (H1), es combinatoria y vive en §3.4. La frase "un
solo parámetro" se refiere a esta rama, no al teorema.

⚠ **Esta subsección se lee después de §3.3, y el orden importa.** La matriz sobre la que
se enuncia todo es la **re-centrada por pares** que produce el preprocesamiento, `X̃`, no
la matriz de signos cruda del host. Sobre la cruda el parámetro **no es** `O(1)`: si el
host tiene densidad `q̄` con `|2q̄−1|` constante, la matriz de signos tiene un spike de
rango uno y

```
B_spec(signos) = Θ((2q̄−1)²·m)   →  ∞
```

*(medido: `q̄ = ½` da `3,90 → 3,97` plano en `m = 256..2048`; `q̄ = 0,570` da
`6,76 → 41,98` contra la predicción `(2q̄−1)²m = 40,1`).* Como la Definición 3.1 admite
una **ventana de densidad constante**, enunciar (H2) sobre la matriz de signos la haría
**falsa en casi toda la clase**. El re-centrado por pares es exactamente lo que mata el
spike —medido, `B` vuelve a `3,98` sobre el mismo host donde la cruda da `5,7`—, y por eso
es un paso del preprocesamiento y no una comodidad.

Con `X̃` re-centrada, y escribiendo `λ_max := max_i |λ_i|` (el valor absoluto es necesario:
la cadena usa `Σλ⁴ ≤ λ_max²·Σλ²`), la desigualdad de energía es

```
Σ_{u≠v} ⟨x̃_u, x̃_v⟩²  =  tr(X̃⁴) − Σ_u ‖x̃_u‖⁴  ≤  λ_max(X̃)²·m²
```

⚠ **El sustraendo es `Σ_u‖x̃_u‖⁴`, no `m³`.** Sólo coinciden si todas las filas tienen la
misma norma, que es precisamente lo que el re-centrado destruye: sobre `X̃` las normas
varían y usar `m³` da un error relativo medido de `2,4 %` — y **ni siquiera sobre la matriz
de signos vale `m³`**, porque con diagonal nula `‖x_u‖² = m−1` y el sustraendo exacto es
`m(m−1)²` (el error, `m(m²−(m−1)²) = m(2m−1)`, se verifica al dígito).

![El spike de B_spec](figuras/spike_bspec.svg)

*Figura 1: sobre la matriz de signos, `B_spec` sigue la predicción `(2q̄−1)²m` en cuanto la
densidad se aparta de `½`; la estrella marca el mismo host tras re-centrar por pares.*

Llamamos `B_spec := λ_max(X̃)²/m`. **Etiqueta: Probado** (Frobenius más
`Σλ⁴ ≤ λ_max²Σλ²`). Su papel es el de un presupuesto: cuántos pares de vértices pueden
estar fuertemente correlacionados, y cuán fuerte.

### 3.3 Preparación del host

*(Etiqueta: **Probado** para (P1)–(P3) —son extracción, complementación y una dicotomía de
conteo—; **Medido** para (P4), el re-centrado por pares, cuyo efecto sobre la energía está
verificado en los regímenes que se reportan pero no tiene teorema que lo garantice
siempre. Es la razón por la que (H2) figura como hipótesis y no como consecuencia.)*

El aparato no corre sobre un grafo arbitrario sino sobre su **host preprocesado**
(Definición 3.1), que se obtiene en cuatro pasos: normalización de grados —una sola vez,
con costo constante absorbido en el `o(log n)`—; complementación si hace falta para tener
densidad `≥ ½`; una ventana de grados que se mantiene con una dicotomía barata (si una
fracción `≥ 1/log²m` de vértices cae fuera, la rama estructural cierra esa escala; si no,
se borran, acumulando y cortando); y un **re-centrado por pares** con el perfil estimado
del propio host.

Ese último paso merece un comentario, porque es donde el aparato se gana el derecho a
existir: un host con perfil de densidad tiene energía espectral alta y **queda fuera** del
régimen donde todo lo anterior funciona.

⚠ **Y acá hay que separar dos objetos que el borrador confundía, porque tienen el mismo
rol y etiquetas distintas.**

**(i) El corte espectral** `Π_{λ² ≥ m^{1+b₀}}`. Remueve el subespacio de arriba, y el
residual satisface (H2) **por construcción** — es tautológico, no hay nada que medir.
**Etiqueta: Probado.** ⚠ Pero **no cuesta cero**, y decir que sí es el error: lo removido
hay que absorberlo. Sus autovectores *spread* entran en banda; los *localizados* viven en
`≤ m^{1−κ}` coordenadas y un `L` típico los toca con probabilidad `≤ ℓ·m^{−κ}`, así que se
absorben con el presupuesto `m^{−δ}` de `L`-típicos **siempre que `δ < κ = b₀/4`**. De ahí
sale la banda de `b₀`, y ése es el costo real: no bits, sino una restricción sobre `δ` y
una hipótesis de tipicidad.

**(ii) El estimador de perfil.** Re-centra por pares usando el perfil **estimado de los
grados**, sin oráculo. Medimos que baja la energía de `75,8` a `3,99` —el nivel de un
grafo aleatorio—, que el estimado **iguala al oráculo**, y que no degrada al doblar `m`.
Éste sí **no borra vértices y no cuesta bits**. **Etiqueta: Medido.**

⚠ **Medir no es probar, y los dos no son intercambiables.** El corte *prueba* (H2) pero
cobra en la banda de `δ`; el estimador *no la garantiza* —no hay teorema que diga que
siempre la restablece— pero no cobra nada. Por eso (H2) figura como **hipótesis** del
Teorema 1 y no como consecuencia del preprocesamiento: la versión que la entregaría gratis
es la medida, no la probada.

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
lee las externas. Son familias disjuntas, así que **bajo la esperanza sobre el modelo** el
cociente es exactamente 1.

⚠ **La exactitud es sobre `E[·]`, no sobre el promedio en un host fijo**, y la diferencia
es medible: en `gnp` —que es host producto— el error relativo del acople da
`0,095 / 0,043 / 0,0022 / 0,0047`, no `0`. Lo que hay en un host fijo es una correlación
entre dos bloques disjuntos, de orden acotado por el tamaño de la configuración y no por el
número de coordenadas, que el input de §3.2 controla; **el paso de `E[·]` a `Avg` es parte
de lo que hay que escribir**, no una identidad heredada.

⚠ **Y queda un término con reserva declarada.** El enunciado carga un `O(m^{−k₁/2})` cuyo
exponente **no está fijado**: la pendiente cruda medida es `−5,4` contra el `−1,5` que la
forma nominal predice. Es el único ítem del núcleo con reserva abierta y no se puede
omitir del enunciado. **Etiqueta: Reducción validada** módulo esos dos puntos; el control
adversarial separa por `6–10×`.

### 3.7 La vara de cancelación — la única pieza *Medido* de la cadena

Es el único ingrediente **no probado** del que dependen los dos teoremas, así que va en el
cuerpo y no en una etiqueta al pie. Hay **dos preguntas distintas** sobre ella —*¿se cumple
donde medimos?* y *¿se sigue cumpliendo cuando `k → ∞`?*— y conviene no mezclarlas, porque
la evidencia es de naturaleza distinta y **ninguna de las dos respuestas reemplaza a la
otra**.

#### (a) La vara no es un número fijo: depende de `δ`

La condición es `Σ^{1/k} ≤ 2^{1−δ/c}` con `c = ½+δ`, así que a mayor `δ` es **más
exigente**:

```
δ = 0,0202  →  1,94689        δ′ = 0,0224 (T2)  →  1,94143
                              δ* = 0,0356 (T1)  →  1,90995
```

Citar *"la vara `1,947`"* sin decir de qué `δ` es **sobreestima el margen de T1 por `3,5×`**.

#### (b) ¿Se cumple donde medimos? — sí, `5/5`, con márgenes chicos en `Σ`

```
                k=3     k=4     k=5     k=6     k=7
gnp            1,625   1,700   1,811   1,655   1,869     5/5 CUMPLE
spread         1,651   1,724   1,827   1,680   1,880     5/5 CUMPLE
twin (control) 1,8575  1,9554  1,9054  1,9351   —        ⚠ SUPERA en k = 4,5,6
```

**El control discrimina**: el host adversarial supera la vara en `k = 4,5,6` mientras los
sanos quedan en `1,62–1,88`, así que el criterio no se cumple por vacuidad. *(En `k=3` el
control da `1,8575` y no la supera; el enunciado lleva el rango de `k`.)*

Con el `1,895` de S2 —la cota superior conservadora, resuelta `5/5`, que cubre las dos
clases de peso sin resolver a `k=7`—:

```
                  en unidades de Σ    en unidades de δ
T1 (δ* = 0,0356)          0,79 %              1,18×
T2 (δ′ = 0,0224)          2,45 %              1,88×
```

`Σ` entra por un **logaritmo**, así que un margen chico en `Σ` es uno grande en `δ`, que es
lo que el teorema pide. **`0,79 %` suena fatal y `1,18×` suena cómodo, y ninguna sola es
fiel: se dan las dos.**

#### (c) ¿Y cuando `k → ∞`? — el objeto está localizado, y ahí hay un orden de magnitud

Ésta es **otra** pregunta, y su respuesta **no mejora los márgenes de (b)**: los explica.

**Primero, el objeto.** `Σ = Σ_w C(k,w)·√Λ_w`, y pedir `√Λ_w ≤ ε^{k−w}` da, por el binomio,
`Σ_w C(k,w)ε^{k−w} = (1+ε)^k` **idénticamente** ⟹ la condición es **exactamente
`ε ≤ VARA−1`**, independiente de `k`. Y como `Λ_w ≤ 1` está probado, los pesos **extremos
se regalan**: fijar `Λ_w = 1` para `w ≤ 0,1k` y `w ≥ 0,9k` no mueve `ε_max`.

⟹ **sólo hay que controlar la franja media.** Ahí, con la DFT de la transferencia extendida
a `w ≥ 2` y validada contra enumeración exacta:

```
zona                     k=12     k=16     k=24     k=80
w = 1   (regalable)                        0,862    0,945    ← cruza la vara en k≈40
w = k/2 (la que importa) 0,0873   0,0886   0,0864     —      ← contra un umbral de 0,910
```

**La patología `ϱ_eff → 1` existe, pero vive en los pesos que la prueba no necesita
acotar.** En la franja media la tasa es `≈ 0,087` y **plana** al duplicar `k`.

⚠ **Tres reservas, y van con el dato**: la DFT es un **modelo** con discrepancia acotada
respecto del exacto; el rango numéricamente limpio es `k = 12..24` —a `k ≥ 32` en doble
precisión el `ratio` cae bajo el epsilon de la máquina y **no se lee**, y `k = 24` se
confirmó en `BigFloat`—; y la medición es sobre el **host puro**, no sobre la curva
operativa con perfil.

**Y una corrección que este análisis obliga**: la serie de `Σ^{1/k}` *reportada* crece
(`+0,044`), lo que sugería un cruce en `k ≈ 8`. **Esa pendiente es un artefacto**: se
calcula sobre los valores con el reemplazo `Λ:=1`, y las celdas sin resolver caen
exactamente en los dos puntos que la producen. Sobre las estimaciones puntuales la
pendiente es **negativa** (`−0,013` en ambos hosts sanos).

#### (d) Cómo leer las dos juntas

```
(b) responde   "¿se cumple a los k que medimos?"   → sí, 5/5, margen 0,79 % (T1) en Σ
(c) responde   "¿se rompe al crecer k?"            → no en la franja que importa;
                                                     la alarma vive en pesos regalables
```

**No son la misma evidencia y no se suman.** El margen de (b) es el que el enunciado usa, y
sigue siendo ajustado para T1; lo que (c) aporta es que **el motivo para temer que empeore
asintóticamente no está donde parecía**. Resolver las celdas `noresu` de `k = 5,7` es lo que
movería (b) —de `0,79 %` a un proyectado `10,8 %`—, y es cómputo, no idea.

**Etiqueta: Medido.** En el caso puro está **probado exacto hasta `k = 8`**; sobre la curva
operativa es Medido, y así figura en el enunciado de los dos teoremas.

### 3.8 Dónde se agota el margen

La última pieza combina el conteo con la rama estructural, y es donde entra Ramsey
off-diagonal. El resultado es el `δ*` de los teoremas, y no es una cota puntual sino una
**envolvente** sobre una banda de razones entre los dos índices de Ramsey. **Etiqueta:
cuenta verificada por cinco vías independientes**, con grillas que no mueven el valor.

⚠ **El layer-cake va en el cuerpo, no en el apéndice.** `δ*` se calcula con su parámetro
`γ`, y es además uno de los dos generadores del `n₀` (§2). Mandarlo entero al apéndice deja
el número principal sin su derivación.

### 3.9 Qué queda en el apéndice, y por qué

Esta sección presenta el esqueleto lógico, no la cadena completa. Lo que **no** aparece
arriba y sí tiene que estar en el paper, con el criterio de por qué puede ir atrás:

```
R′(i) y R′(ii)          las dos ramas del recuento; mecánicas dado §3.4      apéndice
el árbol A.1            estructura la tipicidad condicional; sin ideas       apéndice
                        nuevas, pero es donde vive el presupuesto m^{−δ}
                        que §3.3(i) consume  ⟹  referencia cruzada obligatoria
Paley–Zygmund           el segundo momento del conteo; estándar              apéndice
(RATIO-EQ) dim-1        el caso base del cociente; una cuenta                apéndice
layer-cake              ⚠ NO — deriva δ* y genera el n₀                      CUERPO
la vara                 ⚠ NO — es el único Medido load-bearing (§3.7)        CUERPO
```

El criterio es uniforme: va al apéndice lo que es **mecánico dado lo de arriba**, y se
queda en el cuerpo lo que **produce un número del enunciado** o lo que **carga una etiqueta
inferior a Probado**.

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
salen de la misma función. ⚠ **No se mueven en direcciones opuestas** —una versión previa
decía eso y se contradice con la medición—: **las dos pendientes son positivas**
(`d(vara)/dη ≈ 0,0202–0,0212`, creciente; `d(δ*)/dη = 0,0121`, constante). Lo que pasa es
que **el piso sube `1,7×` más rápido que el techo**: es una carrera que se pierde despacio,
no una divergencia. La ventana de supervivencia de **T1** frente a mejoras en la constante
diagonal es de `8,2 %`; la de **T2** es de `0,79 %` (§2, Observación (ii)); y el último
salto histórico (CGMS → GNNW) fue de `4,8 %` — **más grande que las dos**.

**(a) Incremento de densidad.** ⚠ *Una versión previa titulaba este entierro
"…y regularidad débil". Es un error y hay que quitarlo por dos razones: la fuente enumera
exactamente cuatro herramientas capeadas por este adversario —DRC, incremento de densidad,
K–S–T y clustering Hamming— y **regularidad débil no está entre ellas**; y además
**nosotros usamos Frieze–Kannan** del lado positivo, con presupuesto propio
(`γ_FK < 7,6·10⁻³`). No se puede enterrar una herramienta que la cadena emplea.*

Hay un adversario explícito
—partición en `m^C` clases, cada una alineada a un patrón propio, con el desacuerdo
colocado adversarialmente— sobre el que **ningún mecanismo de extracción de un patrón
supera `m^{1−C}`**. ⚠ **Alcance exacto**: esto vale **en general**, no dentro de nuestra
clase espectral — de hecho ese adversario tiene energía `Ω(m^{0,45})` y **nuestra propia
hipótesis lo excluye**. Eso no cierra la ruta dentro de la clase; lo que da es un **chequeo
de consistencia entre dos ramas del argumento**: la construcción que bloquea la extracción
es exactamente el objeto que la cota espectral prohíbe.

**(b) Cosechar cancelación de signos en las colas.** Un lema de mismo signo muestra que,
**en los niveles pares y dentro de su región de validez**, los términos malos entran todos
con el mismo signo: ahí no hay cancelación que explotar.

⚠ **Enunciado exacto de lo que está probado, que es menos de lo que se venía escribiendo.**
La fuente da una sola cosa: para `ℓ` **par**, `sign(r_ℓ(Δ)) = +` en cuanto
`t^ℓ > 2ℓ²/(m−ℓ)`, verificado exacto (**0/64 negativos** en la zona dominada). De ahí
**no** se sigue nada sobre niveles impares, ni fuera de esa condición de validez, y el
repo **no tiene** una tabla de coeficientes por nivel que lo extienda. Un borrador previo
de este párrafo afirmaba una cuantificación por nivel *"del gate"* que no existe en
ninguna nota: queda retirada.

⟹ el entierro es **parcial y hay que enunciarlo así**: la cancelación de signos está
descartada **en los niveles pares y bajo `t^ℓ > 2ℓ²/(m−ℓ)`**. Los niveles impares y el
régimen fuera de la condición **quedan Abiertos** — no bloquean, porque la cadena no los
usa, pero tampoco se pueden presentar como enterrados.

**(c) Pivotes iterados con incremento.** El argumento es de **inclusión**: esos
movimientos ya están dentro de la maquinaria que define la envolvente, de modo que su
techo es esa misma envolvente. ⚠ **Es el más débil de los cuatro**: descansa en una
lectura de la prueba de referencia, no en un cálculo propio. Enunciarlo como lo que es —
una razón para no invertir ahí, no un teorema.

**(d) Quitar *una* de las hipótesis de host por la vía estructural.** ⚠ **No es un
entierro**, y el título tiene que decir *una*: la vía elimina **(H1)**, el gap de gemelos,
y es la que produce el Teorema 2 — pero **(H2) sigue en pie en los dos teoremas**, y §2 lo
dice explícitamente. Con esa corrección: la vía **funciona para (H1)** pero **no conserva
`δ`**. El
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
probabilidades por vértice. La prioridad del lado inferior es de **Bollobás**, que probó
`N_{≥k} ≥ k^{2−o(1)}` y `f(n,1) ≤ c(ε)·n^{1/2+ε}` — AKS lo describen como una mejora leve
de esa estimación previa, y hay que citarlo así. El régimen superior está, entonces, en
`n^{1/2+o(1)}`: muy lejos del `log n` donde viven las cotas inferiores.

**Cotas inferiores.** La ruta habitual pasa por `F ≥ hom`: todo clique y todo independiente
induce un subgrafo regular, así que cualquier mejora de Ramsey diagonal se traduce
mecánicamente en una mejora de `f`. ⚠ **Pero no es la única ruta conocida, y una versión
previa de esta sección afirmaba que sí.** Prömel y Rödl (JCTA 88 (1999) 379–384) prueban
que `hom(G) ≤ c₁log n` implica que `G` es `c₂(c₁)log n`-**universal**: contiene *todos* los
grafos de ese orden como inducidos, en particular ciclos, que son regulares no triviales.
Eso da una cota inferior para `F` en la rama C-Ramsey **sin pasar por `F ≥ hom`**.

**Cuánto puede dar esa ruta: nunca más que su propio umbral de activación.** No hace falta
conocer `c₂(c₁)` para acotarla, y el argumento es de dos renglones. Ser
`c₂log n`-universal significa contener **todo** grafo de orden `N = c₂log n` como inducido,
y el grafo completo `K_N` es uno de ellos; luego `ω(G) ≥ N` y por lo tanto
`hom(G) ≥ c₂log n`. Junto con la hipótesis de la rama, `hom(G) ≤ c₁log n`, queda

```
c₂(c₁) ≤ c₁     para todo c₁, sin excepción
```

⟹ la ruta certifica `F ≥ c₂log n`, y `c₂log n ≤ c₁log n` es **exactamente el umbral que
define la rama**. Aplicada con `c₁ = g + Δ`, no puede producir nada por encima de `g + Δ`.
Para mejorar haría falta la **igualdad** `c₂(c₁) = c₁`, que por el mismo argumento exige
que `G` sea universal precisamente al tamaño de su propio número de homogeneidad — y la
constante de Prömel–Rödl está muy por debajo. **Etiqueta: entierro con prueba**, y la
prueba no depende de ninguna constante de la literatura.

⚠ **Sobre la constante.** El abstract de Gupta–Ndiaye–Norin–Wei enuncia
`R(k,k) ≤ 3,8^{k+o(k)}`. El valor más fino `3,7992` **no aparece en su paper**: sale de
nuestra propia lectura de su Lema 11. Con `3,8` el piso es `g = 0,519211`; con `3,7992`,
`0,519293`. La diferencia, `8,2·10⁻⁵`, es el **2,6 % de nuestro `Δ`**: no cambia el signo
del resultado, pero la atribución tiene que ser exacta o un referee la marca.

**Grafos aleatorios.** Krivelevich, Sudakov y Wormald muestran que en `G(n,½)` el mayor
inducido regular tiene tamaño `n^{2/3+o(1)}`, usando independencia de aristas y
concentración binomial. ⚠ La afirmación de que *"no hay un teorema del tipo jumbled implica
`F` grande"* es **falsa** por el mismo Prömel–Rödl del párrafo anterior. Lo que sí es cierto
—y es lo que fuerza nuestro camino— es que ese teorema vive en la rama C-Ramsey y da una
constante que nadie ha comparado con `g + Δ`.

**Normalización.** El teorema de extracción casi-regular de Alon–Krivelevich–Sudakov es el
paso (P1) de nuestra Definición 3.1. ⚠ **Su constante depende de la densidad**: el enunciado
(Teorema 1.2) pide `densidad ≥ p` y entrega `0,5(ε/6)^{144ln(1/p)/ε²}·n`; la versión general
sin densidad (Teorema 1.3) da sólo `n^{ε²/(250ln(1/ε))}`, que es insuficiente para nosotros.
Por eso (P1) debe ir **después** de la complementación que garantiza densidad `≥ ½`, no
antes. Y el costo hay que declararlo: con `p = ½` y `ε = 0,14`, `log₂(1/γ) ≈ 2,8·10⁴` —
**del mismo orden que el `n₀` que §2 atribuye al layer-cake**, o sea que (P1) es un segundo
generador del umbral y debe figurar como tal.

**Trabajo concurrente.** Ramos, Barros Hulak y de Queiroz (arXiv:2604.23882, abril 2026)
atacan el mismo problema con un formalismo de **clases de traza**. Un trabajo con ese título
y esa fecha tiene que estar citado en un paper que se llama *"con identidades de traza"*, y
corresponde decir explícitamente qué se solapa y qué no. Nuestro propio companion
type-based (arXiv:2608.08169) también va citado.

**Herramientas que no se aplican.** Catalogamos y descartamos con razón explícita
**dieciséis** técnicas, en **cinco categorías** —las que piden densidad, $H$-libertad o
pseudoaleatoriedad; las que piden estructura algebraica o model-teórica; las que apuntan al
régimen correcto pero no a la estructura; las candidatas nuevas de este trabajo; y las que
miden la dimensión equivocada— —contenedores, pseudoaleatoriedad rala, métodos aditivos, entropía,
graphons, entre otras—. ⚠ El número no es una impresión: la lista está enumerada, una
subsección por técnica, y va **completa al apéndice** con la razón de cada una. Citarla es
obligatorio: un "más de una docena" sin lista es exactamente el tipo de afirmación que un
referee no puede verificar. ⚠ **La razón común que dábamos era falsa**: decíamos que la construcción extremal
es heterogénea en su perfil de probabilidades *"y no en sus grados"*, y AKS §3.1 usa
`p_i = 1/4 + i/(2n)`, de modo que **los grados esperados varían por un factor 3**. Dyson y
McKay describen ambos resultados como *"proved using a heterogeneous random graph"*. La
razón correcta es más específica y hay que darla técnica por técnica, no en bloque.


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
  [x] el n₀                                                 ✔ CORREGIDO — DOS generadores
                                                             del mismo orden: layer-cake y
                                                             (P2)=AKS (log₂n₀ ~ 10⁴–10⁶),
                                                             NO el ensamble (2^45 era falso)
FALTA ESCRIBIR (lo grueso ya está; queda pasar a LaTeX):
  [x] §3 técnica en prosa                                   ✔ HECHO
  [x] §5 trabajo relacionado                                ✔ HECHO
  [ ] las referencias con sus citas formales
  [ ] las demostraciones completas de §3.1 y §3.6
ANTES DE ENVIAR: checklist enunciado-por-enunciado contra el estado + pasada adversarial.
```
