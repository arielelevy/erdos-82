# El paso `(ρ,θ)` de la retención NO es gratis: su contenido es SELECCIÓN CUADRÁTICA

> **Qué es esto.** El complemento matemático de la reactivación de la reducción por retención
> (restaurada al mapa el 20/08). Tres derivaciones y una medición que dicen **dónde vive
> exactamente** el contenido del paso `(ρ,θ)` con pendiente `p > 1` — y es la misma familia
> cuadrática de todo R1 (steering / (A) / (B)). Las rutas lineales quedan enterradas con
> medición.
>
> Etiquetas: **Derivado (1–3) / Medido (la cancelación del tilt) / el paso sigue ABIERTO;
> los recocidos adversariales a `m = 32, 36` están corriendo.**

---

## 1. El baseline aleatorio garantiza sólo `p ≥ 1 − o(1)` *(corregido por el gate 20/08)*

`S` uniforme de tamaño `ρm`: `deg_S(u) = ρ·deg(u) ± O(√(m log m))` ⟹
`spread(G[S]) ≤ ρ·s + O(√(m log m))` ⟹ `θ ≤ ρ + O(√(m log m)/s)`. ⚠ **Esto es sólo la
cota SUPERIOR** — «pendiente EXACTAMENTE 1» (la versión original de esta sección) pedía
además `spread(G[S]) ≥ ρs − o(·)`, que es **FALSA por host**: si el spread lo realiza un
outlier único, el azar lo excluye con probabilidad `1−ρ` y comprime de más. Lo correcto:
en perfiles **suaves** el azar da pendiente exactamente `1`; en general, `≥ 1 − o(1)` sin
garantía de más. La lectura operativa no cambia: **el azar no ENTREGA `p > 1` uniforme**,
que es lo que el paso necesita.

## 2. Spencer/Beck–Fiala tampoco: mejora el término equivocado

La discrepancia clásica sobre el sistema de vecindades baja el aditivo
(`√(m log m) → √m`), pero **no toca el `ρ·s` multiplicativo**. Con targets proporcionales
(`t(u) = ρ·deg(u)`) el mejor caso es `θ = ρ + O(√m/s)`: pendiente `1`, otra vez.

## 3. El tilt lineal se CANCELA a primer orden — Derivado y Medido

Para comprimir el perfil (targets `t(u) = ρd̄ + (ρ−ε)(deg(u)−d̄)`, que sí darían `θ < ρ`),
la selección fraccionaria lineal `x_v = ρ + α(d̄ − deg(v))/s` entrega

```
Σ_{v∈N(u)} x_v = ρ·deg(u) − (α/s)·[D_u − d̄·deg(u)]        D_u = Σ_{v∈N(u)} deg(v)
```

— o sea que la compresión disponible es la **assortatividad** `D_u − d̄·deg(u)`: un funcional
**cuadrático** del grafo (y es exactamente el `D_u` del doble centrado de
`R1_casigem_doble`: la vecindad de `X²`). **Medido a `m = 1024`**:

```
           corr(deg, asort)    β (pendiente)    compresión relativa β/s
gnp             −0,053            −0,85              −0,008
aks             −0,129            −2,03              −0,006
```

**Cero en los dos** — y en `aks`, el enemigo canónico heterogéneo, también (mi especulación
de que su construcción `p_i + p_j` daría assortatividad explotable era falsa: medido,
levemente negativa). ⟹ **ninguna selección afín EN EL GRADO puede dar `p > 1`**.
⚠ *(alcance corregido por el gate 20/08)*: la versión original decía «ninguna selección
lineal de vértices», que es MÁS de lo derivado — una selección `x_v` afín en OTRO
estadístico por vértice (p.ej. la propia assortatividad `g_v = D_v − d̄·deg(v)`) sí
comprime (+0,30 medido en el gate). Pero `g_v` es información **cuadrática** del grafo ⟹
el hallazgo REFUERZA la tesis de la nota (el contenido del paso es cuadrático), sólo que
la frase enterraba de más. Enterrado con medición: **lo afín en el grado**.

## 4. ⟹ dónde vive el paso, y por qué esto ordena

El contenido de `(ρ,θ)` con `p > 1` es **selección con objetivo cuadrático**: elegir `S`
usando información de segundo orden (pares, codegrees), no una función de los grados. Eso es:

- la MISMA familia que el steering de bloques (elegir entre nubes de candidatos = selección
  con potencial cuadrático), que ya validó sus insumos;
- la MISMA familia que (A)/(B) del switching (anti-concentración conjunta / conteo local);
- y el género Kwan–Sauermann (Littlewood–Offord **cuadrático**) que el brainstorm original
  ya nombraba como tecnología con dueño.

**La reducción por retención no esquiva la dificultad cuadrática de R1: la re-expresa en la
coordenada del spread** — que la moneda del repo señala como la que gobierna. Su ventaja no
es esquivar, es que (i) el blanco es MUCHO más débil (halvear el spread reteniendo `> ½`,
contra regularidad exacta), y (ii) el margen adversarial medido es enorme (`0,70–0,75`
contra umbral `0,5`).

## 5. ★ Los recocidos adversariales, corridos (20/08): SOBREVIVE con margen

Criterios (R-1)–(R-3) prefijados antes de correr (`< 0,5` mata; `≥ 0,65` sobrevive;
tendencia vs la serie vieja):

```
m                20      24      28      32      36     umbral 0,5 · predicción mecanismo
retención adv.  0,700   0,708   0,750   0,750   0,750   0,7071 · techo condicional 0,841
```

⚠ *(gate 20/08)*: la tabla original decía «techo DM 0,707» — **error doble**: el `0,707`
como techo fue retirado el mismo 07/08 (el condicional es `0,841` vía `γ = 2/3`), y con
el rótulo viejo los propios datos (`0,750`) habrían VIOLADO el techo sin que nadie lo
note. El `0,7071` vigente es la **predicción del mecanismo**, no un techo.

- **(R-1)** ✓ los iniciales certifican. **(R-2)** ✓ `0,75 ≥ 0,65`: **sobrevive con margen
  del 50 % sobre el umbral**. **(R-3)** ✓ la serie es estable/creciente por encima de
  `2^{−1/2}`. ⚠ *(gate 20/08 — tensión declarada)*: la lectura original («la triple
  coincidencia `2^{−1/2}` se consolida») está en tensión con la §2 de
  `seleccion_cuadratica`: la serie asienta en **`0,75 = ¾`, que es la aritmética EXACTA
  del mecanismo de borrado dirigido** — si ese es el asintótico del recocido, la serie
  es evidencia de `¾`, no de `2^{−1/2}`. Cuál de las dos constantes es el `r*` verdadero
  queda abierto (y `¾ > 2^{−1/2}`: mejor para la reducción).
- ⚠ **Salvedades**: (i) ~~`m = 36` no convergido~~ **RESUELTO el mismo día**: el resume
  (`adversarial_halving_resume.py`, 400 pasos más a temperatura baja desde el mejor grafo)
  no encontró NINGUNA mejora — **`0,7500` es estable a 650 pasos totales** ✓; (ii) el
  recocido no tiene control de poder formal (regla del repo) — sí muestra poder empírico
  (bajó `0,906 → 0,750` y `0,917 → 0,750` establemente); (iii) `m ≤ 36` es chico: la
  lección «`Θ(log m)` y `m^ε` indistinguibles a `m ≤ 40`» aplica — esto NO prueba la
  asintótica, mide que el adversario chico no encuentra el contraejemplo; (iv) *(gate
  20/08)* `m=32` corrió 300 pasos contra 400 de `m=20..28` — la serie no es homogénea en
  presupuesto; (v) *(gate)* el «650 pasos totales» de `m=36` tiene el prefijo `250+`
  HARDCODEADO en el resume (no leído del JSON, que además se sobreescribe) — la
  procedencia del 650 no es verificable desde los artefactos; (vi) *(gate)* hay UNA sola
  semilla y UN recocido por tamaño (`seed=82`; resume `99`) — el defecto que
  `R1_B_adversario_propio` ya catalogó, distinto del control de poder y también ausente.
- ★ **Y el `0,75` dejó de ser un número misterioso el mismo día**: es la aritmética exacta
  del mecanismo de BORRADO DIRIGIDO sobre el host de dos átomos
  (`seleccion_cuadratica_2026-08-20.md` §2) — el recocido encontró el extremal de ese
  mecanismo. Las dos constantes medidas (`2^{−1/2}` y `0,75`) quedan **derivadas**.

**Siguiente instrumento si se persigue**: el steering de bloques adaptado a SELECCIÓN
(elegir qué borrar, no qué construir) — mismo género, código pariente del pipeline.

## ⚠⚠ 5bis. LA SERIE NO ERA COMPARABLE ENTRE ÓRDENES — artefacto de presupuesto (21/08)

Al extender a `m = 40, 44` apareció el defecto: el presupuesto **relativo** cae
monótonamente y correlaciona con la «serie creciente».

```
m                 20     24     28     32     36     40     44
retención       0,700  0,708  0,750  0,750  0,750  0,800  0,796
pasos/arista     2,11   1,45   1,06   0,91   0,71   0,39   0,11
```

⟹ **la lectura «la serie crece y asienta en `¾`» es probablemente sub-optimización, no
señal**: los pasos por arista bajan `20×` de `m=20` a `m=44` y la retención sube en el
mismo orden. Lo que la evidencia sostiene es **`r*` no baja de `≈0,70` donde la búsqueda
tiene poder** (`m ≤ 24`, presupuesto `≥ 1,4` pasos/arista) — y NADA sobre una tendencia.
⚠⚠ Esto desactiva la lectura de `¾` como asintótico (§6) **en la dirección de `2^{−1/2}`**:
el `0,750` de `m ≥ 28` puede ser el techo del instrumento, no del problema. La tensión
`r*` sigue abierta, ahora con la sospecha invertida.
✅ **Control correcto, corriendo**: presupuesto escalado a `≈1` paso/arista (`m=40`: 800
pasos; `m=44`: 950) — si con eso `m=40` baja de `0,800`, queda confirmado el artefacto.
✅ **CONTROL CERRADO (21/08) — y el cuadro queda más limpio de lo esperado**:

```
m                        20     24     28     32     36     40     44
retención (presup. bajo)  ·      ·      ·      ·      ·    0,800  0,796
pasos por arista          2,11   1,45   1,06   0,91   0,71   0,38   0,11
retención a ~1/arista   (0,700)(0,708) 0,750  0,750  0,750  0,775  0,750
```

⟹ **a presupuesto comparable (`≈1` paso/arista) la serie es PLANA en `0,750 = ¾`**
(`m = 28,32,36,44`; `0,775` a `m=40`), y los valores más bajos (`0,700` y `0,708`) son los
de `m = 20,24`, que corrieron con `1,5–2×` MÁS presupuesto por arista. ⟹ el artefacto era
real —`m=44` bajó de `0,796` a `0,750` al escalar el presupuesto— **pero a presupuesto
igualado la meseta en `¾` REAPARECE**, y lo que separa a `0,70` de `0,75` es cuánto
presupuesto se le da, no `m`.
**La lectura honesta, entonces**: la evidencia **no separa** `¾` de `2^{−1/2}`; lo único
robusto es `r* ≥ 0,70` en los tamaños medidos, con `¾` como el valor que el instrumento
alcanza a presupuesto uniforme y `0,70` como el que alcanza cuando se le da más. La tensión
sigue abierta, y el experimento que la decidiría es presupuesto `≥ 2` pasos/arista a
`m ≥ 32` (VM).

## 5ter. ★★★ LA TENSIÓN `r*` RESUELTA (21/08): es `3/4` con granularidad entera, y `2^{-1/2}` era COINCIDENCIA

El control de presupuesto se había corrido **sólo hacia arriba** (`m=40,44`) y nunca hacia
abajo en los órdenes chicos, que eran justo los que tenían `1,5-2x` más presupuesto.
Corrido eso, y con la aritmética entera a la vista, la serie se explica sola:

```
m      medido      = k/m        ceil(3m/4)   (ceil(3m/4)-1)/m     2^{-1/2}
20     0,7000      14/20             15          0,7000            0,7071
24     0,7083      17/24             18          0,7083            0,7071
28     0,7143      20/28             21          0,7143            0,7071
32     0,7500      24/32             24          -- (ya es 3m/4)
36     0,7500      27/36             27          --
40     0,7750      31/40             30          -- ⚠ UN VERTICE ARRIBA de 3m/4
44     0,7500      33/44             33          --
```

⚠⚠ **El `m=40` estaba OMITIDO de esta tabla** (relectura 21/08, tarde): es el único de los
siete órdenes que **no** cae en `3m/4` ni un vértice abajo — cae un vértice **arriba**,
`31/40`, y con presupuesto comparable al de `m=44` (`800/780` contra `950/946` pasos por
par, y ambos con un movimiento descartado por timeout). No lo explica el presupuesto y no
tengo explicación. Queda declarado como medido en el paper (§5 y limitaciones). ⟹ la lectura
«los tres valores bajos son `(ceil(3m/4)-1)/m` y el resto se queda en `3m/4`» vale para
**seis de siete**, no para los siete; `r* = 3/4` sigue siendo lo que la evidencia sostiene
mejor, con un punto en contra declarado en vez de omitido.

> **Los tres valores «más bajos» son EXACTAMENTE `(ceil(3m/4) - 1)/m`.** El adversario,
> cuando tiene presupuesto, saca **un vértice más** que `3m/4`; cuando no lo tiene, se queda
> en `3m/4`. Y `(ceil(3m/4)-1)/m -> 3/4` **desde abajo**, pasando por `0,70-0,714` justo
> donde vive `2^{-1/2} = 0,7071`.

**Confirmado con el control faltante** (presupuesto normalizado a `~1` paso/arista):
`m=20` da `0,700` **igual** que con `2,1` pasos/arista, y `m=24` **sube a `0,750`** desde
`0,708` (con menos presupuesto ya no alcanza `17/24` y se queda en `3/4`).

⟹ **`r* = 3/4` es lo que la evidencia dice**, y coincide con la **aritmética exacta del
mecanismo de borrado dirigido** (`seleccion_cuadratica` §2), que predice `3/4` sin ajustar
nada. **`2^{-1/2}` queda sin soporte empírico**: era la discretización de `3/4` leída como
convergencia. ⚠ Sigue siendo `m <= 44` y cotas superiores del mínimo adversarial; lo que
cambia es que **ya no hay dos candidatos, hay uno con dos confirmaciones independientes**
(mecanismo + adversario), y las coincidencias de `2^{-1/2}` (graphon, core) quedan como
coincidencias numéricas del rango `m <= 30`.
★ Y para la reducción esto es **mejor**: `3/4 > 2^{-1/2}`, o sea más margen sobre el umbral
`1/2`.

★ **Lección de método**: comparar valores de un optimizador entre tamaños exige normalizar
el presupuesto por el tamaño del espacio de búsqueda. La serie del 20/08 no lo hacía, y
la conclusión que se apoyaba en su forma (no en su piso) era frágil. Sexta vez que el
instrumento, y no el objeto, explica la forma de una curva en este repo.

## 6. ★ Addendum (20/08, tarde): multi-semilla — NUEVO MÍNIMO a `m=28`, y la tensión se re-abre

Las corridas pre-LaTeX del gate (3 semillas por tamaño; `m=32` canónico extendido a 450
pasos con procedencia verificable tras el parche `--prev-pasos`):

```
m      canónica(82)      s7       s19      MÍN por m
28     0,750             0,786    0,714    ★ 0,7143 = 20/28  (re-verificado desde JSON,
32     0,750 (450p)      0,750    0,781      0,750            certificado, spread 5 → ≤2)
36     0,750 (650p)      0,778    0,833      0,750
serie mínimo-por-m:  0,700 / 0,708 / 0,714 / 0,750 / 0,750    (m = 20..36)
```

- **La salvedad de semilla única queda LEVANTADA** (3 semillas por tamaño) y la
  robustez confirma: nada se acercó al umbral `0,5`.
- ★ **El nuevo mínimo `0,7143` a `m=28` re-abre la tensión a favor de `2^{−1/2}`**: la
  serie ya no «asienta en `¾`» — a `m` chico el adversario baja hasta rozar `0,7071`, y
  los `0,750` de `m ≥ 32` pueden ser sub-optimización (más vértices, mismos pasos).
  La pregunta `r* = ¾` vs `2^{−1/2}` queda abierta y mejor documentada — en cualquier
  caso `r* ≥ 0,71 ≫ 0,5`.
- ⚠ **El experimento separador de `γ` (spread-1 adversarial a `m = 36–40`) NO es
  local-factible**: `F` exacto no certifica a `m=36` en 45 s (casi-regulares = el peor
  caso del ILP, regla vieja) — y la aritmética del gate dice que a `m ≤ 48` los
  exponentes no se separan ni con los datos en la mano. ⟹ **`γ` va AGNÓSTICO en el
  paper** (como parámetro con su evidencia y su debilidad declaradas); la separación
  real pide `F` certificado en spread-1 a `m ≳ 100` = VM.

## 6. Código

```
(la medición del §3: sesión 20/08, 15 líneas numpy sobre gnp/aks m=1024 — tabla arriba)
codigo/adversarial_halving.py    el recocido certificado (07/08), corriendo a m=32,36
```
