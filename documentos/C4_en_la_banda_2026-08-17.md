# C4 en la banda: el descenso local SOBREVIVE, y lo que crece es el `k`

> **Qué es esto.** `C4` (disponibilidad de descenso por `k`-swaps) había pasado el 16/08 en
> `m = 80, y = 12`, o sea `c = y/log₂m = 1,898` — un punto donde la banda está **vacía**
> (`1,3√80 = 11,6 < 12,6 = 2log₂m`). Es el paso (2) de la ruta de cota inferior que quedó como
> única sobreviviente (`R1_LLT_no_transporta` §4), así que había que llevarlo **adentro**.
> Corrido en la VM: los puntos nuevos son los únicos tres que existen.
>
> Etiquetas: **Medido / Derivado**.

---

## 1. Por qué hay exactamente UN `y` por `m`

Tres condiciones, y se cruzan en un punto:

```
(a) y > hom(gnp)              si no, F ≥ y ya lo da hom y el enunciado es vacío
(b) y ≤ 1,3·√m                el techo derivado (R1_p2_colisiones_refutada §4)
(c) c = y/log₂m ≤ c_4 = 2,138 lo máximo que k ≤ 4 puede servir — y k = 4 es el último k
                              con enumeración COMPLETA, o sea el último con instrumento
```

`(a)` pide `c > 2`; `(c)` pide `c ≤ 2,138`. La ventana `c ∈ (2 ; 2,138]` deja **un solo `y`**:

```
m =  256   log₂m =  8   →  y = 17   (c = 2,125)    1,3√m = 20,8 ✓
m =  512            9   →  y = 19   (c = 2,111)            29,4 ✓
m = 1024           10   →  y = 21   (c = 2,100)            41,6 ✓
```

Y la ventana `c ∈ (2 ; 2,138]` sólo es no vacía para `m ≳ 120`, o sea que **el punto viejo
(`m = 80`) no podía estar adentro ni en principio.**

## 2. El resultado — **Medido**

`codigo/c4_banda_lanzar.sh` en la VM (7 celdas en paralelo, criterios `(J-1)`–`(J-4)` fijados
antes de correr).

### (J-1) el control de comparabilidad PASA

```
greedy k = 1, éxito:   m=40 → 0,0 %     m=256 → 0,0 %     m=512 → 0,0 %     m=1024 → 0,0 %
```

El `k = 1` sigue muerto en todos los tamaños nuevos, igual que en el punto viejo ⟹ la
dinámica de descenso **no cambió de régimen** y la comparación es directa. ✓

### (J-2) la disponibilidad está SATURADA y no informa — como se declaró antes

```
frac_bajada (existe un k-swap que baja)      k=1      k=2      k=3
m =   80, y = 12   (c = 1,90)               82,2 %   100 %    100 %
m =  256, y = 17   (c = 2,13)               30,0 %   100 %    100 %
m =  512, y = 19   (c = 2,11)               37,5 %   100 %      —
m = 1024, y = 21   (c = 2,10)                8,3 %   100 %      —
```

`k ≥ 2` da `100 %` en todas partes ⟹ **la disponibilidad no discrimina**, y estaba declarado
antes de medir para que ese `100 %` no se leyera como logro. Lo que sí se mueve es `k = 1`:
**se derrumba `82 % → 30 % → 8 %`** al crecer `m` a `c` casi fijo — o sea que el `k` mínimo
para que *exista* un descenso sube con `m`, que es la misma señal que da §(J-3) sobre el `k`
mínimo para que el descenso *termine*.

### ★ (J-3) lo que sí informa: que el descenso TERMINE en spread 0

```
greedy, éxito (%)          k = 1     k = 2                       k = 3
m =   40, y = 12  c=2,26     0,0     76,7  (mediana 26 pasos)   100,0  (mediana 6, 30/30)
m =  256, y = 17  c=2,13     0,0     75,0  (mediana 64 pasos)   100,0  (mediana 7,  8/8)  ★
m =  512, y = 19  c=2,11     0,0     33,3  (mediana 52 pasos)   100,0  (mediana 7,  6/6) ★
m = 1024, y = 21  c=2,10     0,0        ← corriendo                inalcanzable en Python
```

> **A `k = 2` el éxito se conserva de `m = 40` a `m = 256` (`77 % → 75 %`) y después CAE a la
> mitad (`33 %` a `m = 512`).** Y el modo de falla cambia: a `m = 256` cuatro de los cinco
> fallos son por **cap de pasos**, mientras a `m = 512` cinco de ocho son **«atascado»** — no
> es que falte presupuesto de pasos, es que **no hay descenso disponible desde donde quedó**.

> ★★ **Pero `k = 3` lo restaura COMPLETO, y al mismo costo en pasos**: `100 %` en **los dos**
> puntos de la banda medidos (`8/8` a `m = 256`, `6/6` a `m = 512`), con **mediana 7 pasos** en
> los dos, contra los 6 de `m = 40` — o sea **plano en `m` sobre tres tamaños**. O sea que la
> degradación de `k = 2` **no es el mecanismo muriéndose: es el umbral corriéndose.** El
> descenso local **sobrevive a la entrada en la banda**, con `k = 3` y sin pagar más pasos.

⟹ **(J-3) se cumple en el punto medible**: el éxito con `k ≤ 4` queda muy por encima del
`50 %` pedido — está en `100 %`. Y el número de pasos **no crece** con `m` a `k` fijo
suficiente (6 → 7), que es la parte que más importa para un argumento: el descenso no se
alarga, sólo pide un `k` más grande.

⚠ **Y la mediana de pasos crece**: `26 → 64` de `m=40` a `m=256`. El cap de pasos tiene que
escalar con `m`; el `tope` por defecto del script está **cableado a `y = 12`**
(`6·12^1,5 = 250`), así que a `y` mayor hay que pasarlo a mano o el cap muerde. Es una trampa
del instrumento, no del objeto, y quedó registrada.

## 3. ⚠ El instrumento no escala, y eso también es el resultado

Costo medido de UNA enumeración completa (que el greedy necesita **por paso**):

```
                       k=2        k=3         k=4
m =   80, y = 12      0,04 s     0,45 s      7,8 s        (medidos)
m =  256, y = 17      0,19 s    17,5  s     61   s        (extrapolados del modelo C(y,k)·C(m−y,2))
m =  512, y = 19      0,58 s   108    s    ~470 s
m = 1024, y = 21      0,83 s   605    s   ~2700 s
```

El `D2` del meet-in-the-middle **se reconstruye por cada `T_out`**, así que el costo es
`C(y,k)·C(m−y,2)` y explota. Consecuencias:

- ⚠ **Pero el costo del greedy lo pagan los FALLOS, no los éxitos**: con mediana de 7 pasos a
  `k = 3`, un ensayo exitoso cuesta `7 × (costo por paso)`, o sea `2 min` a `m = 256` y `13 min`
  a `m = 512`. **Por eso `m = 512` a `k = 3` SÍ es alcanzable** (con `tope` chico), y está
  corriendo. Lo que no es alcanzable es `m = 1024` a `k = 3` (`605 s/paso × 7 = 1,2 h` por
  ensayo) ni `k = 4` en ningún punto de la banda.
- Y un solo ensayo que agote el cap cuesta `tope × (costo por paso)`: a `m = 512, k = 3` con
  `tope = 120` serían **3,6 h para un solo ensayo fallido**. De ahí que haya que poner `tope`
  chico y leer los «tope» como no-decididos. Hubo que matar tres celdas por esto.

⟹ **la verificación por enumeración completa se termina en `k = 4`, y en la práctica en `k = 3`
a `m ≤ 512`.** Coincide con lo que la aritmética de `c_k` ya decía: entrar más adentro pide `k`
creciente (`c = 3 → k = 7`), y ahí no hay instrumento.

## 4. Lectura

```
sobrevive               ★ el DESCENSO entra en la banda: k=3 da 100 % a m=256, y=17, en 7
                        pasos de mediana (contra 6 a m=40). El paso (2) de la ruta de cota
                        inferior tiene mecanismo medido DENTRO de la banda.
el umbral se corre      k=2 alcanza a m=40 y m=256 (77 %, 75 %) pero NO a m=512 (33 %), y ahí
                        el fallo es "atascado", no falta de pasos ⟹ el k necesario CRECE con m
no informa              la disponibilidad (frac_bajada = 100 % a k>=2 en todo)
falta                   k=3 a m=512 (corriendo) y a m=1024 (inalcanzable en Python);
                        k=2 a m=1024 (corriendo)
```

> **La lectura, en una línea: el descenso local sobrevive a la banda, y lo que crece con `m` no
> es el número de pasos sino el `k` que hace falta.**

Y eso es exactamente lo que la aritmética de `c_k` ya predecía por otra vía
(`R1_C3_ya_estaba_decidido` §3): entrar más adentro pide `k` mayor (`c = 3 → k = 7`). Las dos
cosas coinciden, y juntas dicen dónde está el problema real: **no en que el mecanismo falle,
sino en que su parámetro `k` tiene que crecer — y la enumeración completa, que es lo que hace
legible a `C4`, se termina en `k = 4`.**

⚠ **Lo que esta medición NO dice**: no dice que `k = 3` alcance para todo `m` de la banda
(está medido a `m = 256` y `512`, no más allá). Lo que sí quedó resuelto por otra vía es
**cuánto tiene que crecer `k`**: la forma cerrada de `λ_k` da `k = O(log log m)` para el `c → ∞`
que R1 necesita (`R1_disponibilidad_kswaps_2026-08-17.md`), no una potencia de `m`.

★★ **Y hay un dato que reorienta el problema**: a `m = 512` la forma cerrada da `λ_2 ≈ 22`
—o sea **veintidós** `2`-swaps disponibles en un `S` típico— y aun así `k = 2` falla el 67 % de
las veces. ⟹ **la disponibilidad en un `S` típico NO es el cuello**: el greedy se atasca en `S`
**atípicos** (φ chico, pocos vértices fuera del target), donde el conteo que importa es el de
swaps que **bajan**, que es otro y mucho más chico. Eso es lo que hay que medir y lo que dice
qué potencial usar.
