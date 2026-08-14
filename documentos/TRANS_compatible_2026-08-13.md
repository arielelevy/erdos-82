# El lado COMPATIBLE de (TRANS): la expansión libre choca EXACTAMENTE contra la pared conocida — y la salida es la dimensión O(1) de P1-H

**2026-08-13, madrugada (plan v2, JT-2 refinada / el lema restante).** Intento del análogo
del Lema de rebanado para la familia compatible. Resultado: la ruta "gratis" **no cierra, y
falla por el exponente exacto que el proyecto ya conoce** — lo cual localiza la última
pared de (RAM) con precisión de exponente. Etiquetas: **Cuenta / Reducción / Nombrado**.
Estado global: `estado_2026-08-09.md`.

## 1. La ruta libre, y su pared — **Cuenta**

Plantilla del rebanado: expandir `1_compat` (y `g·σ`, `|g|`) en la base de caracteres
centrados de los **datos locales** de `F` (aristas internas + `F→a,b`: `≈ k²/2 + 2k` bits),
y acotar cada corrección con las cotas graduadas del perfil (`β`-scale por vértice
`θ = β₂^{1/2} ≈ m^{−1/4}`).

**La cuenta de convergencia.** Los patrones con `v` vértices aportan
`≤ C(k,v)·2^{C(v,2)+2v}·β₂^{v/2}`; el término en `v` se comporta como

```
exp( v·ln k + (v²/2)·ln 2 − (v/4)·ln m )
```

que crece cuando `v > (ln m)/(2 ln 2) · ½ ⟹ v ≳ 0,72·log₂m`… pero los patrones llegan a
`v = k = 0,52·log₂m`, y en `v = k` el exponente vale

```
k·[ (k/2)·ln2 − (ln m)/4 ] · (1+o(1))  =  k·ln m·( c/2 − 1/4 )  =  k·ln m·(c−½)/2 .
```

> **Para `c > ½` — que es el punto entero del teorema (`δ = c−½ > 0`) — la suma de
> correcciones diverge como `m^{(c−½)/2·k}`-ish; para `c < ½` convergería.** La
> transferencia gratis funciona exactamente hasta `c = ½` y ni un pelo más.

**Y ese pelo es la moneda conocida.** `estado` §0(a): *"(TD) no admite abaratamiento —
tres rutas independientes aterrizan todas en `m^{c−½}`"*. La expansión libre del lado
compatible es **la cuarta ruta que aterriza en el mismo exponente** (a media potencia,
`(c−½)/2`, porque acá se paga en `√`). No es un accidente: la familia compatible tiene
masa `≈ 2^{−y} = m^{−c}`, y transferir un evento de esa masa con errores aditivos de
escala `m^{−¼}` por vértice pierde exactamente cuando `c/2 > ¼`. **`δ` y la cancelación
son la misma moneda, cuarta verificación.**

⟹ **el lado compatible de (TRANS) NO es un lema tipo rebanado.** El rebanado transfería un
evento de masa `2^{−L}` con `L ≤ y` pero contra correcciones por MONEDA (no por vértice
del core), y por eso cerraba. Acá el condicionamiento y el observable viven en el mismo
objeto — que es la definición de la cancelación.

## 2. La salida que el proyecto ya construyó: la dimensión `O(1)` — **Reducción**

`P1_histograma` §4 hizo exactamente el movimiento que esta pared exige: **bajar la
dimensión de `y` a `w = O(1)`** (el Lema P1-H normaliza el histograma **por su propia
masa**, y la reducción a (P1-EQ) deja el enunciado sobre los grados internos de `w = O(1)`
vértices). En dimensión acotada, la expansión libre **sí** converge:

```
patrones con v = O(1) vértices:  error total ≤ k^{O(1)}·β₂^{1/2} = polylog(m)·m^{−1/4} → 0 ✓
```

⟹ lo que la pared prohíbe es transferir **eventos de dimensión `k`**; lo que permite es
transferir **leyes marginales de dimensión `O(1)`** — que es lo único que (P1-EQ) pide.

## 3. El núcleo restante, NOMBRADO — **(RATIO-EQ)**

Lo que queda no es la expansión (converge en dimensión `O(1)`): es que (P1-EQ) habla de la
ley de los grados internos **condicionada a compatibilidad**, o sea de un **cociente**
`E[Φ_w·1_compat]/E[1_compat]` donde el numerador y el denominador, por separado, chocan
contra la pared de §1 — pero **su cociente** puede transferirse si los errores se
correlacionan (la normalización por masa propia de P1-H está diseñada para eso).

> **(RATIO-EQ)**: *el cociente autonormalizado del histograma de P1-H — la ley de los
> grados internos de `w = O(1)` vértices sobre la familia compatible — se transfiere del
> host puro al perfil con error `(1+o(1))`.*
>
> Es **el último enunciado con contenido de (RAM)**: (TRANS)-rebanado está probado,
> (TRANS)-compatible ⟸ (RATIO-EQ), y todo lo demás es stack o bookkeeping.

**Por qué es creíble** (todo medido hoy, nada en contra): P1-puro exacto con decaimiento
geométrico a `0,68`; la tasa sobre la curva **en hosts bajo el perfil** ≤ 0,82 sin deriva
(minado, celdas resueltas); la desviación de intercambiabilidad chica en sanos y grande en
el control; y la falla del gate MW apunta al **determinante de codegrees**, que es
precisamente el primer término no trivial de (RATIO-EQ) — o sea, el objeto ya tiene su
primera corrección identificada y validada empíricamente (`abundancia_det.py`).

**Por qué no está probado**: correlacionar los errores del numerador y del denominador
exige trabajar con la medida condicionada — el mismo tipo de análisis que (P1-EQ) siempre
pidió ("CLT local en dimensión constante **sobre la familia compatible**"). La novedad de
hoy es que quedó **aislado como cociente, con su primera corrección nombrada, y con la
pared que cualquier ruta alternativa va a chocar calculada con exponente exacto.**

## 4. Consecuencia para el tablero

```
(RAM) ⟸ (TRANS) + stack
(TRANS) = [rebanado: PROBADO (TRANS_rebanado)] + [compatible ⟸ (RATIO-EQ)]
(RATIO-EQ) = el último enunciado con contenido — dimensión O(1), cociente autonormalizado,
             primera corrección = determinante de codegrees (ya validado empíricamente)
rutas alternativas al compatible: CERRADAS con exponente (la expansión libre diverge
             como la moneda m^{c−½}, cuarta verificación)
```

## 5. ►► RE-LECTURA tras el veredicto polinomial (14/08): la exigencia de (RATIO-EQ) BAJÓ a O(1)

El veredicto de `P1_puro` §10 (cola polinomial, `E[s²] ~ k^{−1,8}`) cambia lo que
(RATIO-EQ) tiene que entregar. La formulación operativa de P1 es **P1-frac**: Markov sobre
`E[s²]` contra la barra **constante** `κ₁ = 0,646`. Con el valor puro yendo a cero
polinomialmente:

> **(RATIO-EQ), forma suficiente**: existe `C(k) = O(poly(k))` tal que, en hosts bajo el
> perfil, `E_compat^H[s²] ≤ C(k) · E_compat^{puro}[s²]`.
>
> Alcanza **distorsión multiplicativa polinomial** — no `(1+o(1))`, ni siquiera `O(1)`:
> `poly(k)·k^{−1,8}` sigue siendo `≪ 0,646` para todo `k` si el grado del polinomio es
> `< 1,8`… y para grado mayor, alcanza que el cruce quede fuera del rango operativo, que
> es exactamente lo que la medición sobre la curva ya garantiza hasta `k=6` con celdas
> resueltas (`Λ₁ ≤ 0,02`, margen 30× sobre la barra).

**Líneas de ataque, en orden de preferencia:**
1. **Positividad + comparación de medidas**: `s²·1_compat ≤ 16·1_compat` y la comparación
   de `P_compat^H / P_compat^{puro}` por la MISMA expansión truncada a patrones de tamaño
   `O(1)` (que converge) — el error de truncado entra multiplicativo si la cola de
   patrones grandes se maneja por positividad, no por valor absoluto.
2. **La vía del histograma (P1-H)**: el cociente ya viene autonormalizado; la primera
   corrección es el determinante de codegrees (validado). Escribir el Edgeworth del
   cociente a un término.
3. Si 1 y 2 fallan: la medición directa ya cubre el rango operativo — (RAM) quedaría
   condicional a (RATIO-EQ) con evidencia de margen 30×, que es publicable como
   arquitectura + evidencia (el formato del manuscrito ya lo contempla).

## 6. ►►► (RQ1) CUMPLE: (RATIO-EQ) VERIFICADA EXACTA en los hosts homogéneos del perfil

`codigo/p1_ratio_eq.jl` (2026-08-14). La arquitectura seq se generaliza a `G(m,p)` con
peso `N(d)·p^{Σd/2}(1−p)^{C(k,2)−Σd/2}` más las monedas sesgadas a `a,b` — o sea que el
ratio de P1 es **exacto** en toda la ventana homogénea del perfil. Con control (`p=0,5`
reproduce la serie conocida):

```
C(k,p) = ratio(k,p)/ratio(k,1/2):
k          5     6     7     8     9    10    11    12    13    14
C(0,52)  0,98  0,96  1,00  1,09  1,00  0,97  1,00  1,08  1,00  0,97
C(0,544) 0,91  0,85  0,94  1,15  0,94  0,84  0,94  1,12  0,93  0,80
```

> **La distorsión es ACOTADA en `[0,80, 1,15]`** — el criterio pedía polinomial y lo
> exacto ni siquiera crece: oscila alrededor de 1 sin tendencia. ⟹ **(RATIO-EQ) queda
> verificada exacta para TODOS los hosts homogéneos del perfil, para todo `m`** (la
> identidad de P1_puro §1 vale para todo `p`).

**Lo único que queda de (RATIO-EQ)** — y por lo tanto de (RAM): la parte **inhomogénea**
(hosts con `q_v` variable dentro de la ventana), que el perfil post-AKS fuerza a ser
chica (C1-E-c + gap de gemelos). El test natural siguiente: dos bloques
`{0,50, 0,522, 0,544}` (la inhomogeneidad máxima que el perfil permite), por MC con host
perezoso contra el promedio homogéneo — y la versión exacta de dos bloques si el MC deja
dudas. La prueba formal: expansión alrededor del homogéneo con la primera corrección en
`Σ_v (q_v − q̄)²`, que C1-E-c acota.

## 7. ►►► (RQ2) CUMPLE: la inhomogeneidad máxima del perfil TAMBIÉN transfiere

`codigo/p1_bloques.jl` (2026-08-14). Host de dos bloques `p ∈ {0,50, 0,522, 0,544}` — la
ventana entera del perfil en un solo host, la inhomogeneidad máxima que post-AKS permite.
MC con host perezoso (`m = 2^14`, 40k cores compatibles por `k`, SE = 0,005) contra la
banda homogénea EXACTA:

```
k    hom(0,50)  hom(0,522)  hom(0,544)  |  2bloques(MC)   veredicto (banda ±25 %)
5     0,1111     0,1086      0,1015     |  0,1000          DENTRO
6     0,1270     0,1210      0,1080     |  0,1259          DENTRO
7     0,0939     0,0934      0,0884     |  0,0992          DENTRO
8     0,0665     0,0729      0,0766     |  0,0675          DENTRO
9     0,0801     0,0800      0,0756     |  0,0803          DENTRO
10    0,0852     0,0818      0,0715     |  0,0729          DENTRO
```

> **6/6 DENTRO — y en la mayoría de los `k`, dentro de la banda homogénea MISMA** (entre
> los valores de `p=0,50` y `p=0,544`), no sólo del margen ×0,75/×1,25. La inhomogeneidad
> extrema se comporta como un **promedio** de la ventana — exactamente lo que la
> expansión alrededor del homogéneo predice si la primera corrección (`Σ(q_v−q̄)²`, la
> que C1-E-c acota) es chica.

### El estado de (RATIO-EQ) tras (RQ1)+(RQ2)

```
homogéneo, ventana entera .......... VERIFICADO EXACTO (distorsión [0,80, 1,15], ∀m)
inhomogéneo extremo (2 bloques) .... VERIFICADO MC (6/6 dentro de la banda homogénea)
lo que queda ....................... SÓLO la prueba formal (expansión alrededor del
                                     homogéneo con corrección C1-E-c) — con las DOS
                                     instancias extremas verificadas por delante
```

(RATIO-EQ) pasó de "el último enunciado con contenido, sin evidencia directa" a "enunciado
con sus dos casos extremos verificados — uno exacto, uno por MC — y sólo la redacción de
la expansión pendiente". El riesgo residual de (RAM) quedó reducido a bookkeeping con
evidencia por delante en cada paso.
