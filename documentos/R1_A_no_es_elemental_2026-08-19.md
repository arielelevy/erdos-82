# ⚠ El ingrediente (A) NO es «escritura elemental» — es anti-concentración conjunta

> **Qué es esto.** Una auditoría de una etiqueta **mía**. En `R1_kswap_columnas` §6,
> `R1_switch_matriz` §1 y `R1_RAMAS` §A escribí que el ingrediente `(A)` de la ruta de switchings
> es *«escritura elemental: una cota binomial de ventana»*. **Es falso.** Al ir a escribirla se ve
> que es un **estimado de cola inferior CONJUNTA para `y` grados dependientes** — de la misma
> familia que el LLT que `R1_LLT_no_transporta` mostró que **no transporta** a hosts fijos.
>
> ⟹ la ruta de switchings tiene **dos** piezas abiertas, no «una abierta y una de escritura».
>
> Etiquetas: **Corrige una etiqueta propia / Medido (con datos ya recolectados) / `(A)` pasa de
> Escritura a Abierto**.

---

## 1. Lo que `(A)` pide, y por qué no es elemental

`(A)`: `#{S : spread(S) ≤ k} ≥ C(m,y)·e^{−y·f_k}` con `f_k = O(log y)`.

Rutas elementales, y por qué ninguna cierra:

```
palomar sobre perfiles     los perfiles con spread <= k son poly(y), pero los demás son 4^y
                           ⟹ el palomar da un perfil POPULAR, no uno ESTRECHO. No sirve.
Chebyshev sobre el spread  E[spread] ~ sqrt(y log y) y queremos spread <= k = O(1):
                           es una DESVIACIÓN GRANDE hacia abajo. Chebyshev no da nada.
descenso / movimientos     es C4, que está Medido y no Probado. Circular.
```

⟹ lo que queda es exactamente **anti-concentración conjunta**: los `y` grados de un `y`-conjunto
al azar son **dependientes** (comparten aristas) y hay que acotar por abajo la probabilidad de que
**todos** caigan en una ventana de ancho `k`. En un host **fijo y adversarial**. **Es el género que
`R1_LLT_no_transporta` cerró.**

⚠ Con una diferencia que hay que decir a favor: es una **ventana**, no un punto, y es un **solo
lado**. Así que no es literalmente el LLT — es más débil. Pero **no es elemental**, y llamarla
«escritura» era un error de etiqueta.

## 2. Y está MEDIDO, con datos que ya estaban recolectados

Los conteos de `spread ≤ 3` y de ternas factibles (`spread(d') ≤ 1`) salieron como subproducto de
las corridas de `(B)` (`B_adversario.json`, hasta `6·10⁸` muestras por celda):

```
host          m   y   fracción con terna FACTIBLE     f₃ = ln(1/P(spread≤3))/y
gnp         256  17          2,70e−06                        0,365
clique3log  256  17          2,79e−06                          —
j3_m256_d11 256  17          3,39e−06                          —
advb_p5000  256  17          3,80e−06                          —
aks         256  17          4,40e−07   ← 6,1× bajo gnp       0,446
gnp         512  19          1,35e−07                         0,394
clique3log  512  19          1,40e−07                          —
aks         512  19          1,83e−08   ← 7,4× bajo gnp       0,514
```

- **`aks`, el extremal canónico, SUPRIME `(A)`**, y la supresión **crece con `m`**: `3,9× → 9,7×`
  en `spread ≤ 3`, `6,1× → 7,4×` en ternas factibles.
- ✅ **Pero traducido al exponente por vértice es un corrimiento CONSTANTE**: `f₃` va
  `0,365 → 0,394` (`gnp`) contra `0,446 → 0,514` (`aks`), o sea `+0,08` y `+0,12`. Contra un
  presupuesto `ln(m/y) = 2,7` y `3,3`, **es pagable** — y coincide con lo que la auditoría de
  `(P-1)` ya había encontrado (la heterogeneidad cuesta un factor constante por vértice).
- ★ Y los **adversariales en clase NO suprimen `(A)`**: `j3_m256_d11` da `3,39e−06` y `advb_p5000`
  `3,80e−06`, **por encima** de `gnp` (`2,70e−06`). Nadie atacó `(A)` a propósito, pero los que
  atacaron otras cosas la dejaron intacta o mejor.

## 3. ⟹ El estado corregido de la ruta de switchings

```
antes (lo que yo escribí)         ahora
(A) spread chico   [escritura]    (A) ABIERTA: anti-concentración conjunta, ventana y un lado.
                                      Medida: cuesta un constante por vértice, y aks la baja
                                      6-10x sin salirse de lo pagable
(B) conteo local   [abierta]      (B) ABIERTA (= #82). Sobrevivió dos adversarios, uno con poder
(C) max_b          [gratis]       (C) gratis, sin cambios
```

⚠ **Lo que esto NO cambia**: la **contabilidad** del switching sigue cerrada con margen
`ln m/ln log m`, y `(C)` sigue gratis. Lo que cambia es el conteo de abiertos: **dos, no uno**.

⚠ **Y lo que sí mejora la posición**: `(A)` es una cota **inferior** de una probabilidad de
**ventana** —dos debilitamientos respecto del LLT— y está **medida estable en tres tamaños**. Es
plausible que sea alcanzable por una vía que el LLT puntual no tiene; pero eso es una apuesta, no
un argumento.

## 4. La lección

Es la sexta corrección de etiqueta de esta línea, y la más incómoda porque la escribí **tres
veces** (en `R1_kswap_columnas`, `R1_switch_matriz` y `R1_RAMAS`) sin haber intentado escribir la
prueba. **«Es elemental» no es una etiqueta: es una afirmación, y hay que testearla intentándola.**
El repo ya tiene la regla para mediciones («toda idea se testea con código antes de creerla»); esto
dice que **también vale para las pruebas que se declaran fáciles**.
