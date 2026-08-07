# Borrador del lema de medio-núcleo: enunciados, reducción y estado de cada pieza

> ⚠⚠ **CORRECCIÓN MAYOR 2026-08-07 (leer antes que todo): (H″) a tamaño `m/2 − O(1)` es
> FALSA a escala — primer momento del caso juguete.** En `G(m,1/2)`,
> `E[#conjuntos (H″) de tamaño m/2] = 2^m·Θ(1/√m)^{m/2}`: colapso superexponencial con
> cruce `E ≈ 1` en `m* ≈ 150–200` (con ventana; verificado numéricamente: `m=36` da
> probabilidad por vértice `≈ 0.27` y `E ≈ 0.5` — el umbral exacto). **Todas las
> mediciones del proyecto (`m ≤ 44`) están DEBAJO del colapso**: la criticalidad en 1/2
> es un fenómeno de tamaño finito. Cohere con las refutaciones de `⌊m/2⌋` en `m=32,36`
> y con la serie `F ≈ 1.4·m^{2/3}` de spread-1: es el mismo colapso.
>
> **El objeto corregido (vigente):** la prescripción PROPORCIONAL
> `deg_S(v) ∈ {⌊βd_v⌋, ⌈βd_v⌉}` con `β = |S|/m`. **Primer momento, cuenta correcta**
> (la de (H″) contaba mal: con `β` acompañando al tamaño, el objetivo cae en el centro
> de `deg_S(v) ~ Bin(d_v, β)`, cuyo ancho es `√(βd_v)` — no `√m`):
>
> ```
> E[#S de tamaño s] ≈ C(m,s)·Θ(1/√(βd))^s = exp[ s·log(m/s) + s − (s/2)·log s + O(s) ],
> β = s/m,  βd ≈ s/2 en el régimen denso
> ```
>
> positivo mientras `log(m/s) + 1 > (log s)/2`, o sea **hasta `s ≈ m^{2/3}`** — y ése es
> **exactamente el balance que produce el `n^{2/3}` de Krivelevich–Sudakov–Wormald** para
> regulares inducidos en `G(n,½)`: entropía de elegir el conjunto contra costo de acertar
> los grados. (H‴) es la generalización de KSW a **grados prescriptos proporcionales**,
> con el mismo exponente por la misma razón, y coincide con la serie medida del proyecto
> (`F ≈ 1.4·m^{2/3}` en spread 1) y con la dualidad de la Rama 8.
>
> Enunciado a probar:
>
> **(H‴)** Todo grafo de orden `m` tiene `S` con `|S| ≥ c·m^{2/3}` y
> `deg_S(v) ∈ {⌊βd_v⌋, ⌈βd_v⌉}`, `β = |S|/m`, para todo `v ∈ S`.
>
> Sigue superlogarítmico (⟹ primera cota `ω(log)` para clases naturales vía la
> escalera), y con el primer momento A FAVOR. El resto de esta nota (arquitectura de dos
> fases, mediciones) se relee con (H‴): la fase A ahora apunta a `m^{2/3}`, no a `m/2`;
> las mediciones de criticalidad/estante/distancia siguen siendo válidas COMO datos de
> régimen finito y como guía del mecanismo.

**Fecha: 2026-08-06.** Objetivo: demostrar (H′). Estrategia de dos fases (discrepancia +
absorción), elegida por dos mediciones de hoy: el mecanismo es **unilateral puro** (chequeo de
dualidad: la fracción balanceada del complemento es indistinguible del azar, 0.11–0.50 contra
referencia ~0.3, `dualidad_check.py`) y el target del centro tiene **holgura de ventana** (la
rotación de targets queda plana hasta ventana 1 y colapsa recién en ventana 0).
Etiquetas: **Probado / Medido / Abierto**.

## ⚠ CORRECCIÓN MAYOR (misma tarde): el piso clavado es FALSO; el enunciado correcto es con redondeo libre

La versión con target `⌊d_v/2⌋` exacto quedó **refutada con certificado**: una instancia de
`G(36,1/2)` (semilla 82, muestra 1, grados en `[13,25]`) tiene `max|S| = 0` — ni un solo
conjunto no vacío — probado óptimo por Gurobi y reproducido con 600 s. El culpable es el
redondeo: en vértices de grado impar el piso fuerza `(d−1)/2` y la identidad
`2e(S) = Σ_{v∈S} t_v` impone paridad global; a `m` chico (≤ 32) siempre hubo escapatoria,
a `m = 36` apareció la primera instancia sin ninguna.

**El enunciado corregido, y su test en la instancia refutadora:**

> **(H″)** Todo grafo de orden `m` tiene `S` con `|S| ≥ m/2 − O(1)` y
> `|2·deg_S(v) − d_v| ≤ 1` para todo `v ∈ S`
> (equivalentemente `deg_S(v) ∈ {⌊d_v/2⌋, ⌈d_v/2⌉}`, redondeo libre por vértice).

En la instancia que certificó 0 para el piso, (H″) da `|S| = 20 > 18 = m/2`, **certificado
óptimo y verificado a mano**. En forma ±1 el enunciado queda aún más limpio:

> **(H″±)** Existe `z ∈ {±1}^V` con `#{z=+1} ≥ m/2 − O(1)` y `|(Az)_v| ≤ 1` para todo `v`
> del lado `+` — **discrepancia unilateral ≤ 1** de todas las vecindades del lado positivo
> (con la paridad forzada: `(Az)_v = 0` si `d_v` par, `= ±1` si impar).

Esto es una **mejora** del programa, no un retroceso: un target de discrepancia acotada es
exactamente lo que las técnicas de partial coloring saben perseguir — pedir `≤ 1` es mucho
más natural que pedir `= 0`. Todo lo que sigue en esta nota se lee con (H″) en lugar de
(H′); las mediciones de criticalidad en β = 1/2 no cambian (el quiebre es del centro, no
del redondeo), y la fragilidad del piso explica la caída "por exactamente 1" de
`G(28,1/2)` que antes parecía misteriosa.

## 0. Notación

`G` de orden `m`, grados `d_v`. Para `S ⊆ V` y `v ∈ S`, el **defecto** es
`δ_S(v) = deg_S(v) − ⌊d_v/2⌋`. (H′) pide `S` con `|S| ≥ m/2 − O(1)` y `δ_S ≡ 0` en `S`
(⚠ refutada como universal; ver arriba — el objetivo vigente es (H″)).

## 0bis. (H‴): mapa de ataque, y por qué NO es "otra conjetura" (2026-08-07)

**Es la interpolación entre dos teoremas conocidos**, con el mismo exponente:

| régimen | estado |
|---|---|
| `s` chico, `β → 0` | trivial |
| `s = Θ(m^{2/3})`, `G` **aleatorio**, target constante (`d`-regular) | **Teorema (KSW 2011)** |
| `s = Θ(m^{2/3})`, `G` **arbitrario**, target proporcional | **(H‴) — el aporte posible** |
| `s = Θ(m)`, `β = ½` | **falso** (colapso del primer momento; medido hoy) |

Es decir: (H‴) no inventa una escala nueva — pide que el resultado de KSW **sobreviva al
pasar de aleatorio a arbitrario**, cambiando el target constante por el proporcional
(que es justo lo que un grafo con grados heterogéneos puede sostener).

**Tres vías de ataque, en orden de plausibilidad:**

1. ~~**Segundo momento sobre la aleatoriedad de `S`**~~ — **es una reformulación del
   problema, no un atajo (evaluada 2026-08-07)**. `E[X²]/E[X]²` se domina por los pares
   `(S,S')` de solapamiento grande; en `G(n,½)` (KSW) eso se controla porque la
   adyacencia es aleatoria e independiente del solapamiento, pero en un grafo
   **arbitrario** el adversario puede agolpar todos los conjuntos balanceados en una
   región (inflando `E[X²]` sin subir `E[X]`). Cerrar ese hueco exige
   **anticoncentración uniforme sobre grafos arbitrarios** — exactamente el muro que
   aparece en la barrera de formas y en KSSS. Misma dificultad, otra ropa.
2. ~~**Vía la escalera de ventanas**~~ — **CERRADA 2026-08-07, y la razón es
   estructural.** La idea era: ventana 1 con target constante ya da tamaño **lineal**
   certificado (`0.55m`–`0.57m`), y (H‴) pide sólo `m^{2/3}`, así que "sobra aire".
   **Falso: los dos enunciados no están ordenados por dificultad.** Si `S` tiene ventana 1
   y `|S| = γm`, al restringir a `S' ⊂ S` con `|S'| = m^{2/3}` los grados inducidos caen
   a `≈ β·r` con fluctuación `√(βr) ≫ 1`: **la ventana 1 NO es hereditaria hacia abajo**,
   se destruye al bajar de escala. Y usar el conjunto lineal como grafo huésped y
   aplicarle (H‴) es circular.
   **Lección para el mapa de targets**: el espacio tiene DOS ejes — rigidez del target
   (θ) y tamaño — y **no es monótono en diagonal**. La escalera de ventanas mide
   *tamaño lineal con targets rígidos*; (H‴) vive en *tamaño sublineal con targets
   flexibles*. Son regímenes distintos; ningún resultado de uno se hereda al otro
   gratis. (Este error, no registrado, costaría semanas.)
3. **Constructiva/absorción — ÚNICA VÍA VIVA, y con perfil distinto** (arquitectura de §1
   abajo, recalibrada a `m^{2/3}`). Con el primer momento a favor, la fase A es
   discrepancia **con holgura** (no crítica), y eso cambia el juego respecto de (H″):

   **Diseño concreto (2026-08-07).** Construir `S` por **rondas de duplicación**:
   `S_0` = un vértice; en cada ronda se duplica el tamaño eligiendo el siguiente bloque
   **por método probabilístico con alteración**, corrigiendo el defecto con vértices de
   reserva antes de la ronda siguiente. Claves del diseño:
   - a tamaño `s`, el objetivo `βd_v` tiene ancho `√(βd_v) ≈ √(s/2)`, y la holgura del
     primer momento a esa escala es `e^{Θ(s log(m/s))}` — enorme comparada con el número
     de correcciones necesarias (`O(s)` vértices, `O(√s)` de defecto típico);
   - **la ventana ±1 hace la corrección local**: mover UN vértice cambia `deg_S(v)` de a
     1 en sus vecinos, así que el defecto se corrige por caminos de intercambio, no por
     absorción algebraica (que era lo que trababa (H″) — allí el defecto vivía en un
     retículo rígido);
   - la escala final `m^{2/3}` se alcanza en `log(m^{2/3})` rondas, y el error acumulado
     por ronda debe ser `o(tamaño de la ronda)`: es exactamente una recursión geométrica,
     el patrón estándar de las pruebas de absorción (Rödl–Ruciński–Szemerédi).

   **Obstáculo identificado**: la corrección por intercambio necesita que la reserva
   tenga trazas variadas contra `S` — el mismo requisito "rank-rich" de la absorción
   modular, pero ahora sobre `ℤ` y con ventana ±1, donde es **mucho más débil**
   (basta variación `≥ 1` en el grado hacia `S`, no generar un retículo).
   **Primer sub-objetivo comprobable**: probarlo para `G(n,½)` con `S` construido así —
   si el diseño de rondas funciona en el aleatorio, la pregunta pasa a ser qué grafos
   arbitrarios carecen de reserva variada, y ésa es una pregunta estructural acotada
   (candidatos: uniones de cliques — donde (H‴) es fácil por otra vía).

⚠ El dato duro que la sostiene: `F ≈ 1.4·m^{2/3}` medido en spread 1 hasta `m = 48` con
exactos certificados — o sea que en la clase más rígida el objeto de (H‴) **existe con
la constante correcta**.

## 1. La reducción en dos fases

> **Lema A (balanceo unilateral, ABIERTO — el corazón).** Existen constantes `c, D` tales
> que todo `G` tiene `S₀` con `|S₀| ≥ m/2 − o(m)` y `|δ_{S₀}(v)| ≤ D` para todo `v ∈ S₀`,
> y además `G` retiene una reserva `R ⊆ V∖S₀`, `|R| ≥ c·m`, disjunta de `S₀`.

> **Lema B (absorción entera, ABIERTO pero con tecnología conocida).** Si `S₀` tiene defecto
> total `T = Σ_{v∈S₀}|δ_{S₀}(v)|` y la reserva `R` es rica en trazas (las diferencias de
> trazas `N(u)∩S₀`, `u ∈ R`, generan una malla suficientemente fina de `ℤ^{S₀}` en normas
> chicas), entonces existe `S ⊆ S₀ ∪ R` con `δ_S ≡ 0` y `|S| ≥ |S₀| − O(T)`.

> **Reducción (aritmética, PROBADA trivialmente).** A + B ⟹ (H′) con pérdida
> `o(m) + O(T)`. Con `D = O(1)` y `T = O(m/√d̄)` la pérdida es `o(m)`; para llegar a
> `m/2 − O(1)` hace falta `T = O(1)`, que es la versión fuerte de A.

**El crux, dicho sin vueltas**: A con `D = O(√(d log m))` es gratis (S aleatorio + unión).
A con `D = O(1)` para **todos** los vértices retenidos está por debajo de la barrera de
discrepancia de sistemas generales — lo que lo hace plausible acá es la **unilateralidad**
(los vértices incorregibles se descartan, no se corrigen) y que el target está en el centro
(el descarte no sesga: la mitad sobra). Ninguna variante publicada de partial coloring
(Spencer, Lovett–Meka, Banaszczyk) tiene el modo "descartar la restricción junto con el
punto"; ésa es exactamente la pieza nueva a probar.

## 2. Casos resueltos hoy (para calibrar el enunciado)

- **Clique `K_m` (Probado)**: `S` = cualquier `⌈m/2⌉` vértices: `deg_S = |S|−1 = ⌊(m−1)/2⌋` ✓.
  Pérdida 0.
- **Unión disjunta de cliques (Probado)**: aplicar lo anterior por componente; la suma de
  `⌈s_i/2⌉` es ≥ m/2. Pérdida 0. (Explica el 0.625 medido en "cliques distintas": hay
  holgura, no déficit.)
- **Grafos con gemelos abundantes (Probado, esbozo)**: pares de gemelos `u,u'` (misma
  vecindad) se meten "uno sí, uno no": cada gemelo dentro ve exactamente la mitad de cada
  clase gemela. Si `G` es unión de clases gemelas de tamaño par, la partición mitad-por-clase
  balancea todo exacto. Consistente con que blow-ups eran los casos fáciles de la escalera.

Los casos duros son los twin-free densos — los mismos de siempre.

## 3. Dos hallazgos de hoy que fijan la forma del lema

**(a) Unilateralidad (Medido).** Las soluciones no vienen en pares complementarios: el
complemento de un testigo óptimo queda balanceado sólo al nivel del azar. La involución
`S ↔ V∖S` actúa en la **condición de densidad** (hace factible el centro: `e(S) = e(S,S̄)/2
en esperanza sólo en β = 1/2`), no apareando soluciones. ⟹ no hay que buscar un teorema de
punto fijo que produzca pares; hay que buscar un proceso que construya UN lado.

**(b) La escalera de ventanas (Medido, `target_rotation_scan.py`).** Con targets interpolados
`t_v(θ) = ⌊(1−θ)d_v/2 + θr⌋` en `G(m,1/2)`, `m ≤ 28`:

```
θ:        0.00   0.20   0.40   0.60   0.80   1.00
|S|/m:    0.508  0.511  0.496  0.488  0.484  0.290
```

Plano mientras el target toma ≥ 2 valores; colapso exactamente cuando se vuelve constante
(ventana 0 = regularidad). **Toda la dureza de #82 es el último escalón de ventana.** Para el
lema esto significa: la fase A puede permitirse ventana `D` generosa (hasta `D = 1` parece
gratis a `m` chico), y la fase B (absorción) es la única que paga el escalón final — donde
está la pared conocida `t/d = 0.5`. La absorción NO intenta regularizar un grafo: corrige
`T` unidades de defecto con `O(T)` cirugías puntuales usando la reserva; la pared histórica
era para producir el balanceo entero por absorción, no para el remate.

⚠ Advertencia de escala: `m ≤ 28` es la zona donde todo coincide. El barrido a `m = 36, 44`
decide si la meseta de ventana 1 es real o artefacto chico. Si a `m` grande la ventana 1
también colapsa a `Θ(m^{2/3})`, la fase A debe apuntar a `D = O(1)` genuino, no a `D = 1`.

## 4. Plan de demostración del Lema A (la pieza nueva)

**Forma del proceso** (iterated one-sided partial coloring con descarte):

1. Arrancar de `x = 0` (todos fraccionarios, "mitad adentro") sobre `V∖R`.
2. En cada ronda, caminar en el subespacio que mantiene `⟨fila_v, x⟩` congelado para los
   `v` **activos** (los que siguen con chance de quedar adentro y balanceados), hasta
   redondear la mitad de las coordenadas (Lovett–Meka estándar).
3. **La novedad**: cuando la pared de restricciones activas impide avanzar (el subespacio se
   queda sin dimensiones), en vez de aceptar discrepancia se **descartan** las restricciones
   más costosas — y descartarlas es legal porque descartar `v` sólo requiere sacarlo de `S`,
   no arreglar su grado. El punto a probar: se puede elegir qué descartar de modo que (i) el
   total descartado sea `o(m)`, y (ii) los `v` retenidos terminen con `|δ| ≤ D`.
4. La cuenta de dimensiones a hacer: en cada ronda hay `~n_t/2` coordenadas vivas y `~n_t/2`
   restricciones vivas (una por vértice retenido esperado) — **el sistema es cuadrado en
   cada escala**, que es la firma del punto crítico β = 1/2 medido. En sistemas cuadrados
   Lovett–Meka no da `D = O(1)`; el margen tiene que salir del descarte (cada descarte
   durante el redondeo libera una dimensión Y una restricción, y NO corre el centro,
   porque el tamaño objetivo `m/2` se mantiene con otros vértices del pool fraccionario).

**⚠ Corrección importante (mismo día): no existe la versión débil `(1/2−η)m`.** A tamaño
final `m/2 − t` el centro de `deg_S(v)` se corre a `(1/2 − t/m)d_v`, o sea el defecto
respecto de `⌊d_v/2⌋` queda **forzado** a `≳ t·d_v/m ≈ t·p`. Con defecto `D = O(1)` el
tamaño final tiene que ser `≥ m/2 − O(1/p)`: en densos, `m/2 − O(1)`. Esto tiene dos caras:
(i) explica por qué la pérdida medida es exactamente 0 o 1 — **la forma `m/2 − O(1)` de
(H′) no es un accidente, es la única posible**; (ii) elimina el refugio de una meta débil
por tamaño: toda la presión está en la fase A a tamaño `m/2` clavado, y el único grado de
libertad blando es el defecto `D` (que la fase B debe rematar). La medición 3 (curva
`D*(t)`) cuantifica esta rigidez en instancias reales.

## 5. Plan del Lema B (absorción entera)

Los movimientos disponibles: agregar `u ∈ R` (suma su traza `χ_{N(u)∩S}` al vector de grados
y agrega su propia ecuación) o borrar `w ∈ S₀` (resta su traza y borra su ecuación). Para
corregir `δ ∈ ℤ^{S₀}` con `‖δ‖₁ = T`:

- **mod 2**: el span de las clases de trazas en `F₂^{S₀}` — resuelto por la maquinaria
  propia (Lema 7.2) y ahora también por Ramos–Hulak–de Queiroz (Teorema 8.9: el span es
  exactamente el de las clases de trazas en `F₂^U/⟨1⟩`). Tecnología existente.
- **sobre ℤ**: hace falta que las **diferencias de trazas** (pares `u, u' ∈ R` con
  `N(u)∩S₀` y `N(u')∩S₀` cercanas) generen los `e_v` con combinaciones cortas. En grafos
  densos aleatorios las trazas están `√d`-separadas y los pares cercanos son raros — acá
  el diseño correcto es dyadico: corregir primero el bit alto del defecto con trazas
  cualesquiera (barato porque `|δ| ≤ D = O(1)`) y el bit bajo con paridad (F₂). Con
  `D = O(1)` el problema entero es de rango finito y **medible**: el rango de la malla de
  diferencias de trazas sobre instancias reales es una corrida de una tarde.

## 6. Qué medir la próxima (barato, decide enunciados)

1. Rotación y ventana a `m = 36, 44` (¿la meseta de ventana 1 es real?).
2. El rango entero de la malla de trazas de una reserva aleatoria contra `S₀` (¿Lema B
   plausible con `D = 1, 2`?).
3. La versión `(1/2 − η)m` del ILP: fijar `|S| = (1/2 − η)m` y medir cuánta holgura de
   defecto sobra — calibra la conjetura de trabajo del §4.
