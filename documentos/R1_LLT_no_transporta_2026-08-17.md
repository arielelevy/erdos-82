# R1 — El (LLT) no transporta; y R1 sólo necesita una COTA INFERIOR

> ⚠⚠ **SEGUNDA CAPA DE CORRECCIÓN (21/08)**: la marca de esta nota apunta a
> `KSSS_transporta_2026-08-20.md` («KSSS SÍ transporta»), y el gate (`documentos/GATE_paperB_2026-08-21.md`, A2) mostró que su
> afirmación de «espacio de probabilidad IDÉNTICO» **es falsa en las dos coordenadas**. La
> lectura correcta: el espacio de KSSS es **pariente** del de R1 (grafo fijo, subconjunto
> aleatorio) y su cota inferior puntual es para el **ESCALAR** a escala `Θ(n)`; los dos gaps
> (dimensión y escala) siguen abiertos.

> **Qué es esto.** La nota anterior identificó `(P-2)` como un teorema local y re-priorizó la
> línea (LLT) a camino crítico. El paso obligatorio era leer los enunciados exactos y decidir
> si la tecnología transporta. **No transporta**, y falla en el eje que más importa. Pero al
> ponerlos uno al lado del otro aparece algo que vale más que el transporte:
> **R1 sólo necesita una cota INFERIOR, y toda la pared de hoy es una propiedad de la
> arquitectura de Fourier, no del problema.**
>
> Etiquetas: **Verificado (literatura) / Derivado / Abierto**.

> ⚠⚠ **CORREGIDO EN ALCANCE el 20/08 — `KSSS_transporta_2026-08-20.md`.** El chequeo de esta
> nota cubrió MW90/LW/Hyp4.1/Sah–Sawhney (aleatoriedad en ARISTAS) y lo que dice de ellos
> sigue en pie. Pero **KSSS (arXiv:2208.02874, la prueba de Erdős–McKay) no estaba en la
> lista y SÍ transporta el espacio**: grafo C-Ramsey FIJO + subconjunto de vértices
> aleatorio, con **cota inferior puntual** `Pr[e(G[U]) = x] ≥ κn^{−3/2}` en el bulk (Thm 1.2)
> — el teorema local de un lado existe PROBADO para el ESCALAR `e(G[U])` a escala `Θ(n)`.
> Los gaps que quedan para R1: dimensión (escalar → vector de grados) y escala
> (`Θ(n) → ω(log n)`). Y sus herramientas son la arquitectura de R1 (buckets = clases de
> patrón, rango robusto = B_spec-defl, CW-rango≤2 = Lemas 9/10, **switchings promediados
> por momentos = R1_switch_matriz**).

---

## 1. El enunciado que hace falta ya está escrito — en el paper de este repo

`paper/regular_induced_typebased.tex`, Hipótesis 4.1 y Remark 4.2:

```
LLT(w,y):  P( G[S] es t-regular | x )  ≥  (c/√y)^{y−1} · exp( −(C/y)·Σ_{v∈S}(t−μ_v(S))² )
```

con `t` el menor entero `≥ μ̄_S` con `ty` par (la corrección de paridad que el gate cazó: con
`ty` impar no existe grafo `t`-regular y la hipótesis era insatisfacible). Y el Remark dice
textualmente qué falta:

> *«What is required in general is a local limit lower bound for the joint degree vector of an
> inhomogeneous random graph, in growing dimension `y−1`, uniform over the sets `S`. No such
> theorem is in the literature, and v1 of this paper erred in treating it as an available
> input; it is the central open ingredient of this program.»*

⟹ **la revisión de literatura ya estaba hecha y registrada**, y su conclusión es que el
teorema no existe. Lo que sigue es la comparación con lo que R1 necesita, que **no es lo
mismo**.

## 2. La comparación, eje por eje — **Verificado**

```
                              dimensión        grafo                  qué es ALEATORIO
McKay-Wormald 90 / LW 24      secuencia (n)    aleatorio, homogéneo   las ARISTAS
  (arXiv:1702.08373)          enumeración: #grafos con secuencia dada; y la secuencia de
                              grados de un grafo aleatorio ~ binomiales casi independientes
LLT(w,y) (Hyp. 4.1 propia)    y−1, creciente   aleatorio inhomogéneo  las ARISTAS
Sah-Sawhney 20                ESCALAR          aleatorio G(n,p)       las ARISTAS
  (arXiv:2006.11369)          LLT/anticoncentración para conteos de subgrafos; incluye
                              «transference between fixed-size and independent models»
─────────────────────────────────────────────────────────────────────────────────────
R1  (P-2-LLT)                 y−1, creciente   ★ FIJO y ADVERSARIAL   ★ el y-CONJUNTO
```

> **La diferencia no es de grado, es de tipo.** En todo lo disponible la aleatoriedad son las
> aristas, así que el vector de grados es una **suma de aportes independientes por arista**. En
> R1 el grafo está **fijo** (y es adversarial dentro de la clase) y lo aleatorio es el
> subconjunto ⟹ `d(S)` es un funcional **CUADRÁTICO** de `1_S` con **suma fija**. Ni la
> independencia ni la linealidad están disponibles.

⟹ **perturbar el caso homogéneo de [MW90] —la ruta que el Remark 4.2 propone para el paper—
no sirve para R1**: no hay nada que perturbar, porque el objeto aleatorio es otro.

⚠ **Lo único que sí es un puente parcial** es la *«transference between fixed-size and
independent models»* de Sah–Sawhney: es exactamente el paso «subconjunto de tamaño fijo ↔
inclusión independiente» que R1 necesitaría. Pero está desarrollado para estadísticos
**escalares** de grafos **aleatorios**, así que es una pieza, no el teorema.

## 3. ★★ Y acá está lo que vale más: R1 sólo necesita una COTA INFERIOR

El objetivo de R1 es

```
para todo G C-Ramsey existe y en la banda con   N_y ≥ c·N_y^pred      (o incluso N_y ≥ 1)
```

o sea **un enunciado de un solo lado**. Y toda la pared de hoy —las cuatro rutas con pérdida
exponencial en `y`— es sobre **acotar el ERROR de un desarrollo asintótico**, que es un
problema de **dos lados**:

```
(P-1)+(P-2)+(P-3)  calcula N_y asintóticamente         ⟹ necesita el error acotado
lo que R1 necesita  N_y ≥ c·pred                        ⟹ no necesita ningún error acotado
```

⚠ **Y hay que decirlo con precisión, porque es fácil equivocarse acá**: una cota inferior
**obtenida por Fourier** choca con la misma pared (habría que mostrar que los arcos menores no
cancelan el término principal, y eso es otra vez una cota superior sobre ellos). Lo que la
esquiva es una cota inferior **sin Fourier**.

> ⟹ **La pared de hoy es una propiedad de la arquitectura de Fourier, no del problema.**
> Y `(P-1)+(P-2)+(P-3)` es una arquitectura de Fourier: prueba **más** de lo que R1 necesita,
> y es justo ese exceso el que choca.

Consistente con esto: la Hipótesis 4.1 del paper propio es una **«local limit LOWER bound»** —
de un solo lado— precisamente porque el primer momento no necesita más. R1 estaba pidiendo la
versión de dos lados sin necesitarla.

## 4. La ruta sin Fourier, y el repo ya la tiene abierta

Lo que una cota inferior necesita, en dos pasos:

```
(1) MUCHOS conjuntos casi-regulares:  Ω(C(m,y)) conjuntos con spread de grados ≤ s.
    Sale de CONCENTRACIÓN sola (el spread de y binomiales es ~√(y log y)/2, así que
    P(spread ≤ c√(y log y)) = Ω(1)). No necesita comportamiento LOCAL.
(2) ARREGLARLOS con movimientos locales: de un conjunto con spread ≤ s llegar a spread 0
    intercambiando vértices. Es combinatoria de intercambios, no análisis de Fourier.
```

**El paso (2) es exactamente la línea `k`-swaps / A1–A2 de este repo**, que opera a escala
`ω(log m)` —la escala correcta— y que el `MAPA §3` ya marca como **«la única línea viva que NO
está capeada»**, con `C4` corrida y cumpliendo.
⚠⚠ **Corregido: `C3` NO estaba sin correr** — se corrió el 11/08 y FALLÓ (`τ = O(1)`). Y no es
la rama de esta ruta: ésta usa `C4`. Ver `R1_C3_ya_estaba_decidido_2026-08-17.md`.

⟹ **dos líneas convergen**: la cota inferior que R1 necesita y la maquinaria de `k`-swaps son
el mismo objeto. Y el criterio que le corresponde es **`C4`** (disponibilidad de descenso),
que **pasó** el 16/08 — **no `C3`**, que es la rama estructural de la dicotomía y que se corrió
el 11/08 y falló. Lo accionable es llevar `C4` a la banda.

⚠ Hueco conocido y registrado: la rama estructural de `k`-swaps tiene un hueco de `log m` a
escala `ω(log m)` (`kswaps_plan_2026-08-11.md`). No está resuelto y no lo resuelve esta nota.

## 5. Estado, sin adornos

```
(P-2) por Fourier          PARED, con cuatro certificados (R1_p2_es_LLT §4)
(P-2-LLT) dos lados        no existe en la literatura, y lo disponible NO transporta (§2)
lo que R1 NECESITA         cota inferior de un lado ⟹ no pasa por Fourier (§3)
la ruta                    concentración + movimientos locales = k-swaps, por C4 (pasó);
                           C3 es otra rama y ya había fallado el 11/08
```

⚠ **Nada de esto prueba nada nuevo.** Lo que hace es sacar la arquitectura de Fourier del
camino crítico —con certificado de por qué— y poner en su lugar una línea que ya estaba
abierta, con su criterio de decisión ya escrito y sin correr.

## 6. Referencias verificadas

```
Liebenau-Wormald, «Asymptotic enumeration of graphs by degree sequence, and the degree
  sequence of a random graph», arXiv:1702.08373 — enumeración + la secuencia de grados de un
  grafo ALEATORIO ~ binomiales casi independientes. Aristas aleatorias.
Sah-Sawhney, «Local limit theorems for subgraph counts», arXiv:2006.11369 — marco general de
  anticoncentración/LLT para estadísticos de grafos; ESCALAR, sobre G(n,p); incluye la
  transferencia fixed-size ↔ independent. Mejora a Fox-Kwan-Sauermann y refuta dos de sus
  conjeturas.
McKay-Wormald 1990 — el caso homogéneo del que el Remark 4.2 del paper propio quiere partir.
```
