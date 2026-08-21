# ⚠⚠ RAMA B, corrección el mismo día: la literatura degrada mi propia ley, y el puente `rank → hom` está MUERTO — pero la pregunta queda más filosa

> **Qué es esto.** El chequeo de literatura que `R1_ramaB_rango_2026-08-22.md` §4 dejaba como
> *«primer movimiento: LEER, no computar»*. Hecho. Resultado en tres partes: **(a)** el objeto
> no es el rank-Ramsey publicado; **(b)** el puente que yo esperaba (`rank → #filas distintas
> → hom`) está **muerto, y se sabía**; y **(c)** la ley `r ≈ 2log₂m − 6` de esa nota
> **descansa en UN solo punto informativo** — hay que degradarla. A cambio, la pregunta queda
> planteada con precisión y con un test decisivo y barato.
>
> Etiquetas: **posicionamiento en literatura: leído (dos papers) / el puente muerto: Probado
> (mi contraejemplo) + conocido (teorema publicado) / la degradación de mi ley: obligada /
> el test decisivo: enunciado, sin correr.**

---

## 1. El objeto NO es el «rank-Ramsey» publicado

**Beniamini–Linial–Shraibman, *The Rank-Ramsey Problem and the Log-Rank Conjecture*
(arXiv:2405.07337).** Definen *Rank-Ramsey* como: **(i)** número de clique chico, **(ii)** el
adjunto del **COMPLEMENTO** tiene **rango REAL** chico. Construyen dos familias con separación
polinomial, una con `ω` acotado (hasta 41) y otra con `ω` logarítmico y rango del complemento
`O(n^{2/3})`; y leen la construcción de Nisan–Wigderson desde esa óptica.

⟹ **es un objeto vecino pero distinto del mío en las dos coordenadas**:

```
                        BLS (publicado)              lo nuestro (RANK-R)
la matriz               complemento de A             A misma
el cuerpo               R (rango real)               F2
la hipotesis Ramsey     solo omega chico             hom = max(omega, alpha) <= C log m
```

La diferencia del cuerpo no es cosmética (ver §2) y la de la hipótesis tampoco: `α` chico es
justo lo que le da fuerza a la clase. ⟹ **`(RANK-R)` no está cubierta por ese paper**, y hay
que decirlo así en el paper unificado en vez de citarlo como si fuera lo mismo.

## 2. ★ El puente `rank → hom` está MUERTO — y ya se sabía

Mi esperanza era el análogo de **Kotlov–Lovász** (*The rank and size of graphs*, JGT 1996):
sobre **`R`**, un grafo twin-free de `n` vértices tiene rango `≥ 2log₂n − O(1)`, o sea
`#clases de gemelos = O(2^{r/2})`. Con eso, y como una clase de gemelos es un independiente
(el Lema del repo), saldría `α ≥ m/2^{r/2}` y de ahí `(RANK-R)`.

**Sobre `F₂` eso es FALSO, y hay teorema.** *The `F₂`-Rank and Size of Graphs*
(arXiv:2206.11625): para grafos twin-free de orden `2^n`, el rango `F₂` **`n` es alcanzable
para todo `n` par**, y para `n` impar el mínimo es **`n+1`, y es tight**. O sea: sobre `F₂` la
única cota es la trivial `#filas distintas ≤ 2^r`, y **es esencialmente óptima**.

**Y lo confirmé de primera mano, con el propio host del repo:**

```
j3_m128_d9:  rank_F2 = 8,  #filas distintas = 128 = m  (TWIN-FREE)
             2^{r/2} = 16  <<  128     ==>  el analogo de Kotlov-Lovasz es FALSO sobre F2
             2^r = 256     >=  128     ==>  la cota trivial se sostiene, y JUSTO
```

⟹ el palomar de gemelos da `α ≥ m/D = 1`: **vacío**. Es exactamente lo que
`R1_familia_unica` §5 llamaba «la ruta del rango `F₂` es VACÍA» — y ahora está claro **por
qué**, y que no hay reparación: el fenómeno del rango real no transfiere.

## 3. ⚠⚠ Y eso degrada mi propia ley: `r ≈ 2log₂m − 6` tiene UN punto informativo

`R1_ramaB_rango_2026-08-22.md` §3 decía que el rango medido es «exactamente `2log₂m − 6`»
sobre dos puntos (`8` a `m=128`, `10` a `m=256`). Con el teorema en la mano, el `m=128`
**no informa**:

```
        m      n=log2m   minimo teorico twin-free   2log2m - 6   r MEDIDO
      128        7 (impar)         n+1 = 8               8            8     <- COINCIDEN
      256        8 (par)           n   = 8              10           10     <- difieren
```

A `m = 128` los dos modelos predicen **el mismo 8**, así que ese punto no separa nada. Y el
host de `m=128` **alcanza el mínimo teórico exacto** (8) — o sea que ahí la hipótesis
`C`-Ramsey **no obstruye el rango mínimo en absoluto** (y `hom = 13 ≤ 17,5`, certificado).
El único punto que distingue es `m=256`, donde el host mide `10` contra el mínimo `8`: **está
`2` por encima del mínimo alcanzable**, o sea puede ser simplemente un recocido más débil, no
una obstrucción.

⟹ **la ley `2log₂m − 6` queda degradada a: un punto informativo, con lectura alternativa
igualmente compatible.** Género conocido en este repo (un doblaje no separa hipótesis) y esta
vez el que lo cometió fui yo, en la nota de esta misma sesión.

## 4. ★★ Y los dos modelos deciden `(LOW-W)` a `j=3` en direcciones OPUESTAS

Como el conteo es `C(m,j)/2^r` (esa ley sí está verificada, 0,6–3,5 % en cuatro celdas):

```
              r = log2m (el minimo)        r = 2log2m - 6
   m=256      conteo = 0,165 m^2           conteo = 10,5 m
   m=1024     conteo = 0,166 m^2           conteo = 10,6 m
   m=4096     conteo = 0,167 m^2           conteo = 10,7 m
              => Theta(m^2): (LOW-W)       => Theta(m): (LOW-W) a j=3
                 a j=3 REFUTADA               SOBREVIVE (y saturada)
```

⟹ **toda la rama B se reduce a un solo enunciado, y es binario:**

> **(RANK-R)** ¿Fuerza la hipótesis `C`-Ramsey que `rank_{F₂}(A) − log₂m → ∞`?
> Si sí, `(LOW-W)` vive a `j=3`. Si el mínimo twin-free (`log₂m + O(1)`) es alcanzable en
> clase, `(LOW-W)` está **refutada ya en `j=3`** y el marco entero se cae.

## 5. ★ Y hay evidencia estructural en AMBAS direcciones — por eso es una pregunta

**A favor de que la clase SÍ obstruye** (⟹ `(LOW-W)` vive): los extremales del teorema de
rango mínimo se construyen (dice el propio paper) desde **matrices de Hadamard simétricas y
grafos fuertemente regulares cuasi-aleatorios**. El caso limpio `m = 2^n` con `n` par y rango
exactamente `n` fuerza que las `m` filas sean **todo** el espacio de `2^n` elementos, y la
construcción canónica de eso es `A_{uv} = B(u,v)` con `B` una forma **simpléctica** sobre
`F₂^n` — el **grafo simpléctico**, fuertemente regular, cuyo `α` y `ω` son `~2^{n/2} = √m`.
⟹ **el extremal canónico de rango mínimo está lejísimo de la clase** (`√m` contra `C log m`).

**A favor de que NO obstruye** (⟹ `(LOW-W)` muere): a `m = 128` el repo **ya tiene** un host
que alcanza el mínimo teórico exacto y está **dentro** de la clase con `hom` certificado. Ahí
la clase no cobró nada. ⚠ Con la salvedad de que `m=128` es el caso `n` impar, donde el mínimo
es `n+1` y las filas usan sólo **la mitad** del espacio — o sea hay más libertad que en el
caso `n` par, y puede ser justo eso lo que lo hace posible.

## 6. ⟹ El test decisivo, y es barato

> **Construir (o refutar la existencia de) un grafo `C`-Ramsey de `m = 256` vértices con
> `rank_{F₂}(A) = 8`.**

El teorema garantiza que **existe** un twin-free de rango `8` a `m=256` (`n=8` par). La
pregunta es si alguno está en clase. Dos ataques, los dos baratos:

```
(i) DIRECTO   tomar los extremales explicitos (simplectico / Hadamard) a m=256 y certificar
              hom por CP-SAT. Prediccion: alpha ~ 16 = sqrt(m) >> 20?  -- 16 < 20, o sea
              ⚠ el simplectico a m=256 podria estar JUSTO dentro del cap. Hay que medirlo,
              no predecirlo.
(ii) ADVERSARIAL  recocido que MINIMICE rank_F2 sujeto a hom certificado en clase, a
              m = 256, 512, 1024. Es el item 2 de la cola de la VM. El observable es
              r - log2(m): si queda O(1), (LOW-W) a j=3 muere.
```

★ Y el (i) es **hoy y local**: el grafo simpléctico a `m=256` es explícito, su rango `F₂` es 8
por construcción, y `certificar_hom.py` decide si está en clase. Si lo está, **`(LOW-W)` a
`j=3` queda refutada con un objeto clásico y explícito** — el mejor tipo de negativo.

## 7. Lo que hay que corregir en la nota anterior

```
R1_ramaB_rango_2026-08-22.md §3   «el rango medido es EXACTAMENTE 2log2m - 6»
                                  -> degradar: un punto informativo; el de m=128 coincide
                                     con el minimo teorico y no separa
R1_ramaB_rango_2026-08-22.md §4   «(RANK-R): cuan bajo puede ser el rango»
                                  -> afilar: la pregunta es si r - log2m queda O(1), y el
                                     minimo twin-free ya se conoce (arXiv:2206.11625)
R1_ramaB_rango_2026-08-22.md §4   «hay senal de que el objeto tiene dueno (rank-Ramsey)»
                                  -> corregir: BLS es rango REAL del COMPLEMENTO con solo
                                     omega chico. NO es nuestro objeto. El paper de F2-rank
                                     (2206.11625) sí toca el nuestro, y mata el puente.
la LEY conteo = C(m,j)/2^r        -> INTACTA (verificada 0,6-3,5 % en cuatro celdas)
las dos correcciones al estado    -> INTACTAS (advb fuera de clase; j3 no estaba certificado)
```

## 8. Fuentes

- G. Beniamini, N. Linial, A. Shraibman, *The Rank-Ramsey Problem and the Log-Rank
  Conjecture*, arXiv:2405.07337.
- *The `F₂`-Rank and Size of Graphs*, arXiv:2206.11625 — el teorema del §2 (mínimo `n` para
  `n` par, `n+1` tight para `n` impar), con las conexiones a Hadamard simétricas y SRG.
- A. Kotlov, L. Lovász, *The rank and size of graphs*, J. Graph Theory 23 (1996) — el
  `O(2^{r/2})` sobre `R`, que es el que NO transfiere.
