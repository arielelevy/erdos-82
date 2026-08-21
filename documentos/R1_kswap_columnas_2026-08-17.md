# El último paso del switching: SUMAS DE COLUMNA + SPREAD, y por qué `k` NO tiene que crecer

> ⚠ **§6 CORREGIDO (además de la marca del §2)**: «(A) es elemental» es FALSO
> (`R1_A_no_es_elemental_2026-08-19.md`).

> **Qué es esto.** El lema de patrón prescrito (`R1_switch_matriz` §5) generalizado a `k`-swaps,
> y la reconciliación con el `c_k` de `C4`. Tres resultados:
>
> 1. **La condición es de SUMAS DE COLUMNA, y la factibilidad es SPREAD** (`≤ k`). Verificado
>    con tolerancia 0.
> 2. **El `p_k = C(2k,k)/4^k` de `C4` es la versión `t`-promediada de esa condición** — Vandermonde,
>    exacto — y la tabla `c_k` **coincide con la del repo** (`c=2,5→k=6`, `c=3→k=7`, `c=4→k=11`),
>    obtenida por otro camino.
> 3. ★ **El costo de la factibilidad es INDEPENDIENTE de `m`** (medido a tres cifras sobre un
>    rango de 64× en `m`) mientras el presupuesto crece como `ln m` ⟹ **se paga con margen
>    `ln m/ln log m`, y ya a `k = 1`** ⟹ **`k` no tiene que crecer.** Divergencia con `C4`, y con
>    su razón.
>
> Etiquetas: **Verificado (0 discrepancias) / Derivado (la ley `f_k`) / Medido (4 tamaños ×
> 4 escalas) / Abierto (el conteo en host adversarial)**.

---

## 1. El lema, para `k`-swaps

> **Lema (sumas de columna).** Sea `V ⊆ S` con `|V| = k`, `W` disjunto de `S` con `|W| = k`,
> `T = (S∖V) ∪ W`, y `d'_u = |N(u) ∩ (S∖V)|`. Entonces `T` es `r`-regular **⟺**
> ```
> |N(u) ∩ W| = r − d'_u  =: t_u          para todo u ∈ S∖V          [COLUMNAS]
> |N(w) ∩ (S∖V)| + |N(w) ∩ W| = r        para todo w ∈ W            [LADO W]
> ```
> y **existe un `r` admisible ⟺ `max d' − min d' ≤ k`, o sea `spread(S∖V) ≤ k`.**

*Prueba.* `deg_T(u) = d'_u + |N(u)∩W|`; pedirle `= r` despeja `t_u`. Como `t_u ∈ {0,…,k}` por
ser el tamaño de una intersección con `W`, hace falta `d'_u ∈ {r−k,…,r}` para todo `u`, y tal
`r` existe exactamente cuando el rango de `d'` cabe en una ventana de ancho `k`. ∎

**(K-2) Verificado con tolerancia 0**: el conteo por columnas+spread da **exactamente** el mismo
número que la enumeración bruta de `(V,W)` con test de regularidad — `0` discrepancias en
`(16,6)` y `(20,7)`, `k = 1,2`.

⟹ el conteo del último paso se parte en **dos factores independientes**:

```
#(V,W)  =  P(factible: spread ≤ k)  ×  C(m−y,k) · Π_u [C(k,t_u)/2^k] · (lado W)
              ← propiedad de S                   ← propiedad del HOST
```

## 2. ★ La reconciliación con `C4`, y la corrección que trae

**(K-1), tolerancia 0** (`k = 1..12`): `Σ_t C(k,t)² = C(2k,k)` (Vandermonde) ⟹

> **`p_k = C(2k,k)/4^k` es la condición de columnas con `t_u` PROMEDIADO**:
> `Σ_t (C(k,t)/2^k)² = P(Bin(k,½) − Bin(k,½) = 0) = p_k`.

Y la tabla que sale es la del repo, **por otro camino**:

```
k      p_k       c_k = k/log₂(1/p_k)    2k/log₂(πk)   error
4    0,27344         2,1382               2,1909      2,46 %
6    0,22559         2,7930               2,8326      1,42 %
7    0,20947         3,1040               3,1398      1,15 %
11   0,16819         4,2771               4,3045      0,64 %
       c = 2,5 → k = 6   ·   c = 3 → k = 7   ·   c = 4 → k = 11     ✓ = la tabla del repo
```

⚠⚠ **Y acá está la corrección a lo que yo mismo propuse.** El promedio sobre `t_u` corresponde a
`r = deg_S(u)`, o sea **partir de un conjunto YA regular**: `m^k·p_k^y` cuenta los swaps que
**preservan grados exactamente**. El último paso del switching parte de `φ > 0`, y paga además
la **factibilidad**, que `m^k p_k^y` **no contiene**. ⟹ *no* es una identificación directa:
`c_k` gobierna el factor del host, y el spread es un costo aparte.

★ **Y ese costo aparte ya estaba escrito en el repo, sin engancharse con esto**:
`R1_LLT_no_transporta` dice *«muchos conjuntos con spread `≤ c√(y log y)` sale de concentración
sola; arreglarlos es intercambio»*. **La factibilidad del último paso ES esa condición de
spread** ⟹ el ingrediente (A) del switching no es «concentración de `φ`»: es **conjuntos de
spread chico**, que es un enunciado más fuerte y más concreto.

> ⚠⚠ **CORREGIDO el 19/08 — `R1_A_no_es_elemental_2026-08-19.md`**: **`(A)` NO es «escritura elemental»**. Es un estimado de **cola inferior CONJUNTA** para `y` grados dependientes en un host fijo — el género que `R1_LLT_no_transporta` cerró (con dos debilitamientos a favor: es una **ventana** y es **un solo lado**). El palomar sobre perfiles da uno *popular*, no uno *estrecho*; Chebyshev no alcanza una desviación grande; y el descenso es `C4`, Medido y no Probado. ⟹ **la ruta tiene DOS abiertos, no uno y una escritura.** Medido: cuesta un constante por vértice, y `aks` la baja `6–10×` sin salirse de lo pagable.


## 3. ★★ El costo de la factibilidad no ve `m` — y eso decide

`P(spread(S) ≤ s)` sobre `y`-conjuntos al azar, `400.000` muestras por celda:

```
log(1/P)/y      s=1      s=2      s=3      s=4
m=64   y=8    0,5348   0,2262   0,0763   0,0166        ln(m/y) = 2,079
m=256  y=8    0,5326   0,2257   0,0761   0,0165                  3,466
m=1024 y=8    0,5355   0,2259   0,0760   0,0165                  4,852
m=4096 y=8    0,5325   0,2253   0,0760   0,0165                  6,238
m=4096 y=12   0,7366   0,4108   0,2085   0,0936                  5,833
m=4096 y=16   0,8062   0,5557   0,3215   0,1801                  5,545
m=4096 y=20     inf    0,6103   0,4173   0,2590                  5,322
```

- **(K-3) el exponente por vértice es independiente de `m` a tres o cuatro cifras** sobre un
  rango de **64×** — mientras `ln(m/y)`, que es el presupuesto por vértice, crece `2,08 → 6,24`.
  **Ése es el hecho que hace que la cuenta se pague.**
- **Ley**: `f_k ≈ ½·ln y − ln(k+1) + O(1)` (el ancho de la ventana contra el desvío
  `σ = √(y−1)/2` de `Bin(y−1,½)`). Reproduce la columna `s=2` a `0,02–0,06`; `s=4` cae **fuera**
  del régimen `k ≪ σ` y ahí el modelo no aplica (declarado).
- **Y decrece rápido en `k`**: a `y=16`, `f` va `0,81 → 0,56 → 0,32 → 0,18` en `k = 1..4`.

> **La condición del método**, por vértice: `f_k ≤ ln(m/y)` ⟺ `(3/2)·ln y ≲ ln m + ln(k+1)`.
> En la banda `y = c·log₂m` se tiene `ln y ≈ ln log m` ⟹ **se satisface con margen
> `ln m / ln log m`, y ya a `k = 1`.**

## 4. ⟹ `k` NO tiene que crecer, y la razón importa

```
C4          pedía que el descenso TERMINE          ⟹ k creciente (c=3 → k=7), sin instrumento >4
switching   pide un PRIMER MOMENTO con tolerancia  ⟹ k = 1 alcanza
```

El switching paga `log max_b ≈ k·log m` **por paso**, y la factibilidad ya es alcanzable a `k=1`
⟹ **subir `k` es puro desperdicio**. Y eso es exactamente lo que el DP había medido sin que yo
entendiera por qué: `ρ_esc = 0,367 → 0,598 → 0,733` en `k = 1,2,3`, y el cociente de `(E-2)`
igual. **Dos mediciones independientes y ahora la razón.**

⚠ No contradice a `C4`: son demandas distintas sobre el mismo objeto. Lo que dice es que la
pared de `C4` (sin instrumento pasado `k=4`) **no está en el camino de esta ruta**.

## 5. El factor del host, medido — y es lo único que queda

**(K-4)** dada `(S,V,r)` factible, `#W` medido contra `C(m−y,k)·Π_u C(k,t_u)/2^k`:

```
k=1  y=6:  0,663 (m=20) · 0,621 (24) · 0,554 (32)        ⟵ plano en m
k=2  y=6:  0,216 · 0,194 · 0,175        y=10: 0,073 · 0,146
     y=6 → y=10 predice ×0,60 por el lado W (y^{−k/2});  medido ×0,58
```

⟹ la razón es **plana en `m`** (el lado `W` no depende de `m`) y decae **sólo como `y^{−k/2}`**,
que era el criterio. **(K-5) regresión** contra lo medido antes: `0,628/0,620`, `0,0264/0,0238`,
`0,030/0,0289` ✓.

⚠ **Las celdas `k=1, y=10` salieron con `meas = 0` contra `pred ≈ 1,8`**, y mi criterio de poder
estaba puesto sobre el número de instancias factibles (`≥ 30`) cuando **tenía que estar sobre
`pred`** (la cantidad esperada de aciertos): con `pred = 1,8`, un `0` tiene probabilidad `16 %` y
no refuta nada. **Criterio mal puesto, dicho.** No cambia la lectura porque `k=2` cubre `y=10`
con poder, pero es el criterio el que estaba flojo, no el dato.

## 6. Estado, y qué queda

```
switching:  |L_0| ≥ |L_j|·frac/max_b
  (A)  #{S : spread(S) ≤ k} ≥ C(m,y)·e^{−y·f_k}    ← f_k INDEPENDIENTE de m, medido; falta
                                                     escribir la cota binomial (es elemental)
  (B)  E[#W con sumas de columna prescritas]        ← EL ÚNICO ABIERTO, y es el HOST:
                                                     = (LOW-W) de R1_familia_unica, con j = k
  (C)  max_b ≤ C(y,k)C(m−y,k)                      ← gratis
```

**Lo único abierto es (B) sobre un `C`-Ramsey**, y ahora tiene forma cerrada y `k = 1` de arranque:
*cuántos `w` tienen un patrón prescrito sobre un `(y−1)`-conjunto de spread `≤ 1`.* Es `(LOW-W)`
con `j = 1`, que es **Turán = Lema 2, probado** — pero para un patrón **completo**, no para un
grado. Ahí está el salto, y es el mismo hueco `w ≥ 3` con otra cara.

⚠ Todo lo de acá es `gnp`. El factor del host es **exactamente** lo que un `C`-Ramsey adversarial
puede romper, y no está medido en la clase.

## 7. Código

```
codigo/R1_kswap_patron.py   (K-1) Vandermonde y c_k · (K-2) columnas+spread tol. 0 ·
                            (K-3) el costo de la factibilidad · (K-4) el factor del host ·
                            (K-5) regresión contra R1_switch_ultimo
```
