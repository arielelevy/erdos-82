# La matriz de transiciones: UN salto, y el precio del switching es `ln2/ln(m/y)` → 0

> ⚠ **§8 CORREGIDO (además de la marca del §1)**: «(A) es escritura elemental» es FALSO
> (`R1_A_no_es_elemental_2026-08-19.md`): es anti-concentración CONJUNTA, y la ruta tiene DOS
> abiertos. ⚠ Y la arquitectura de bloques **no** lo reemplaza (gate 21/08, A1).

> **Qué es esto.** La medición que `R1_switchings §4/§5` dejó especificada como «la que decide»:
> la matriz `E(j→j')` en vez de dos columnas agregadas. Resultado en una línea:
>
> > **La escalera es de UN paso, la pérdida por paso es `Θ(1)`, y la fracción del exponente
> > que el switching consume es `≈ ln2/ln(m/y)` — que tiende a `0`.** El riesgo registrado
> > (`exp(−Θ(y²))` contra `exp(−Θ(y log y))`) era de la escalera fina, y la escalera fina no
> > es lo que el método usa.
>
> Etiquetas: **Verificado (el álgebra, tolerancia 0) / Medido (13+13+11 celdas exhaustivas) /
> Derivado (la ley del exponente) / Abierto (los dos ingredientes, en host adversarial)**.

---

## 1. La desigualdad, y qué hay que medir de ella

Con `L_j = {y`-conjuntos con `φ = j}` y el bipartito de `k`-swaps:

```
|L_0|  ≥  E(j→0) / max_{S'∈L_0} b_j(S')        y como E(j→0) = Σ_{S'∈L_0} b_j(S'):
cota / |L_0|  =  avg_b / max_b
```

> ⟹ **la pérdida de UN salto es un solo cociente**, y `b_j ≤ C(y,k)·C(m−y,k)` = el grado del
> grafo de swaps ⟹ **a lo sumo polinomial, nunca exponencial.** El `exp(−Θ(y²))` lo generaba
> multiplicar `Θ(y²)` peldaños, no el método.

Y lo que una prueba necesita son **dos** ingredientes, ninguno de ellos Fourier:

```
(A) |L_j| ≥ c·C(m,y) para algún j     concentración de φ (funcional CUADRÁTICO, Chebyshev)
> ⚠⚠ **CORREGIDO el 19/08 — `R1_A_no_es_elemental_2026-08-19.md`**: **`(A)` NO es «escritura elemental»**. Es un estimado de **cola inferior CONJUNTA** para `y` grados dependientes en un host fijo — el género que `R1_LLT_no_transporta` cerró (con dos debilitamientos a favor: es una **ventana** y es **un solo lado**). El palomar sobre perfiles da uno *popular*, no uno *estrecho*; Chebyshev no alcanza una desviación grande; y el descenso es `C4`, Medido y no Probado. ⟹ **la ruta tiene DOS abiertos, no uno y una escritura.** Medido: cuesta un constante por vértice, y `aks` la baja `6–10×` sin salirse de lo pagable.

(B) E(j→0) ≥ |L_j| · frac{a>0}        disponibilidad para una FRACCIÓN (las trampas dan 0)
(C) max_b ≤ C(y,k)·C(m−y,k)           GRATIS, y medido fino a un factor 3
```

## 2. Medido — la matriz, 13 celdas exhaustivas (`m = 16..22`, `y = 4..8`, `k = 1,2`)

- **(T-1) simetría `E(j→j') = E(j'→j)` y (T-2) grado por fila: OK en 13/13.**
- **(T-5) la pérdida `avg_b/max_b` en el mejor `j` vale `0,64–0,86` en 13/13, y NO decae en
  `y`.** El piso trivial `1/grado` es `10⁻²–10⁻³`, o sea que `b` está **concentrado**, no
  solamente acotado: `max_b ≈ 0,3·grado` ⟹ **el ingrediente (C) no necesita teorema.**
- **(T-4) el salto grande está DISPONIBLE en 13/13**: siempre hay niveles con masa `≥ 1 %` y
  fracción con bajada `≥ 1 %`.

## 3. Medido — la escalera óptima es de UN paso (DP sobre la matriz)

Camino más ancho, arrancando **sólo** en niveles con masa `≥ 5 %` (lo único que (A) entrega):

```
m  y  k   pasos   ρ_esc = Σlog(max_b)/log C     V[0]/|L_0|
20 7  1     1            0,2746                   0,5676
20 8  1     1            0,3003                   0,6419
22 6  1     1            0,3649                   0,4622
16 6  1     1            0,3667                   0,6399
16 6  2     1            0,5975                   0,4062
16 6  3     1            0,7331                   0,1696
```

- **(D-1) control `V[0] ≤ |L_0|` en 13/13** ✓ (es una cota inferior; si la superara, hay bug).
- **UN paso en 13/13**, y `V[0]` recupera **una fracción constante** de la verdad (`0,10–0,64`).
- **(D-3), declarado antes de medir: subir `k` EMPEORA** (`0,367 → 0,598 → 0,733` en
  `k = 1,2,3`). ⟹ **el switching no quiere el `k` creciente que el greedy necesitaba**: `k`
  compra alcance —que no es la restricción activa— y paga `log max_b`, que es lo que el
  exponente cobra. **Divergencia con `C4`: la palanca de esta ruta no es `k`.**

## 4. ★ Medido — la trampa es EXCLUSIVAMENTE el último peldaño, y el switching la saltea

`m = 20, y = 8`, exhaustivo, con la caída por paso:

```
 j    |L_j|    masa   caída prom   caída max   frac SIN bajada
 0       17  0,0001      0,000          0         1,0000
 2     2028  0,0161      0,190          2         0,9048    ← la trampa, y sólo acá
 4    12076  0,0959      2,043          4         0,0202
 6    17512  0,1390      3,818          6         0,0000
 8    26286  0,2087      5,475          8         0,0000    ← nivel típico
10    18695  0,1484      6,992         10         0,0000
```

- **`frac sin bajada = 0` para todo `j ≥ 6`**: arriba del último tramo, **todos** los conjuntos
  tienen bajada. La trampa del endgame (`90,5 %` a `φ=2`) es un fenómeno de **un** peldaño.
- **`caída max = j` en todo `j ≤ 14`**: desde cada nivel hay un swap que aterriza **directo en
  `φ = 0`** ⟹ el camino del DP va `φ=6 → 0` **sin pisar `φ=2`**. **El switching esquiva la
  trampa saltándola.**
- **(E-2) `pasos_necesarios/pasos_pagables = 0,50–0,82`, plano en `y`** (`0,575 · 0,496 ·
  0,606 · 0,632 · 0,511` en `y = 4..8`) ⟹ **VIVE**, y no crece con `y`, que era el criterio.
- **(E-3) control de poder**: la caída típica crece con `y` (`1,70 → 3,78 → 3,59 → 6,19 →
  7,76`), así que el modelo `φ_típico/caída` es legible. ⚠ `k=2` empeora otra vez el cociente
  (`0,93` a `m=16`), segunda confirmación independiente de (D-3).

## 5. ★★ El ÚLTIMO paso: el álgebra, verificada, y el precio en el exponente

> **Lema (patrón prescrito), Verificado con tolerancia 0.** `T = S − v + w` es `r'`-regular
> **⟺** `A_{uw} = r' − deg_S(u) + A_{uv}` para todo `u ∈ S∖{v}`, más `deg_T(w) = r'`.

*Prueba.* `deg_T(u) = deg_S(u) − A_{uv} + A_{uw}`; pedirle `= r'` despeja `A_{uw}`. ∎

Dos consecuencias, y son las que gobiernan todo:

1. **`(v,r')` es FACTIBLE sólo si `deg_S(u) − A_{uv} ∈ {r'−1, r'}` para todo `u`** — condición
   sobre `S`, **no** sobre `w`. Por eso la mayoría de los `S` no tiene ningún swap a `φ=0`.
2. **Dada una `(v,r')` factible, el patrón de `w` está prescrito en `y−1` bits** ⟹ en un host
   balanceado `E[#w] = (m−y)·2^{−(y−1)}`.

**(F-1) validación**: `a(S)` por el álgebra de patrones contra `a(S)` por enumeración bruta de
los `y(m−y)` swaps — **0 discrepancias en 600 casos** (`(16,6)` y `(20,7)`, 300 cada uno).
**(F-3) control**: `avg_a` crece **proporcional a `(m−y)`** (`avg_a/(m−y) = 1,0–1,5·10⁻³` a
`m = 20,24,28,32,40`) ✓.

## 6. ⚠ Y (F-2) falló como estaba declarado — pero el error fue el OBJETO, no el número

Predije pendiente `−1` para `log₂(avg_a)` contra `y` (un bit prescrito más por vértice) y
salió **`−2,4565` a `m=24` y `−2,4696` a `m=32`** — idénticas a dos tamaños, o sea una ley
genuina en `y`. Pero **`avg_a` sobre `S` UNIFORME es el objeto equivocado**: cobra además la
probabilidad de que `S` esté en un nivel bajo, y el switching **no la paga** porque arranca en
un nivel cuya masa (A) ya le entrega. *(La alternancia `12,9× / 1,9×` que se ve en la tabla es
la paridad del handshake: con `y` impar sólo hay `r'` pares, la mitad de las `(v,r')`.)*

**El objeto correcto es la fracción del exponente consumida**, `1 − ln V[0]/ln C(m,y)`, y ahí
la predicción del patrón prescrito **sí** vale:

```
                    consumido    ln(m/y)    α = consumido·ln(m/y)
m=22 y=6 k=1         0,5422       1,2993          0,7045
m=20 y=6 k=1         0,5510       1,2040          0,6634
m=20 y=5 k=1         0,5476       1,3863          0,7592
m=18 y=6 k=1         0,6058       1,0986          0,6656
m=16 y=5 k=1         0,6605       1,1632          0,7682
m=20 y=7 k=1         0,7249       1,0498          0,7610
m=16 y=6 k=1         0,7281       0,9808          0,7141
m=20 y=8 k=1         0,7965       0,9163          0,7298
                                       α medio = 0,7207   ln2 = 0,6931   (4 %)
```

> **★★ Ley del exponente (Derivada + Medida a 4 %):**
> ```
> fracción consumida  =  1 − ln N_y^{cota} / ln C(m,y)  ≈  ln 2 / ln(m/y)
> ```
> El `ln 2` es el bit por vértice del patrón prescrito; el `ln(m/y)` es el presupuesto
> `ln C(m,y) ≈ y·ln(m/y)`. **En la banda `y = c·log₂m` se tiene `ln(m/y) → ∞`** ⟹ la fracción
> consumida **tiende a `0`**: el margen no es una constante, crece como `log m/log log m`.

Extrapolando la ley (`y = 2,5·log₂m`):

```
m         256      1024      4096     16384      10⁶
consumido 0,272    0,187     0,141    0,113     0,070
cota      N_y ≥ C^0,73   C^0,81   C^0,86   C^0,89   C^0,93
```

⟹ bajo (A) y (B), el switching no daría `N_y ≥ 1` a duras penas: daría **`N_y ≥ C(m,y)^{1−o(1)}`**.
⚠ Es extrapolación de un ajuste hecho a `m ≤ 22`, y es la contabilidad del método, **condicional
a (A) y (B)**.

## 7. ⚠⚠ Lo que esto NO es, dicho con precisión

`frac{a>0} > 0` **implica** `N_y ≥ 1`. Así que **el switching no fabrica existencia**, y sería
inflar el resultado decir que reduce la dificultad lógica. Lo que cambia es **qué** hay que
contar y **con cuánta precisión**:

```
Fourier      N_y = término principal + error,  con el error superpolinomialmente más chico
             que cualquier desigualdad ⟹ hace falta un LLT (y no transporta)
switching    E(j→0) = primer momento de un conteo LOCAL (#w con patrón prescrito), con
             tolerancia que consume sólo ln2/ln(m/y) del exponente ⟹ alcanza una
             estimación GRUESA, con pérdida exponencial permitida
```

> ⟹ **el aporte es la tolerancia, no la existencia.** Y por eso el LLT hacía falta allá y no
> acá: allá se comparaba una cota absoluta contra `y^{−y/2}`; acá se compara un conteo local
> contra un presupuesto exponencialmente generoso.

**Y el conteo local es la familia que ya está identificada**: «cuántos `w` tienen un patrón
prescrito sobre un conjunto chico» **es** la anti-concentración conjunta de grados, o sea la
familia `(LOW-W)` de `R1_familia_unica_2026-08-17.md`, con los pesos por nivel de
`R1_pesos_por_nivel_2026-08-17.md`. ⟹ **la ruta de switchings aterriza en la MISMA familia que
`(P-3)`**, y eso es consistente con que los arcos y las clases de patrón sean lo mismo.

⚠ **Dos limitaciones que hay que tener en la mesa**:

1. **Todos los hosts medidos son `gnp`.** Los switchings son combinatorios y transportan al
   grafo fijo y adversarial —eso es lo que los hacía la herramienta correcta—, pero el
   ingrediente (B) es una propiedad **del host**, y en `gnp` se mide, no se prueba. En un
   `C`-Ramsey adversarial el conteo de patrones es exactamente lo abierto.
2. **Todo está FUERA de la banda**: a `m = 20` la banda pide `y > 2,5·log₂m ≈ 10,8` y acá
   `y ≤ 8`. Es la trampa de la ventana vacía que este repo ya tiene escrita (el `110×` del
   Lema 7 a `m=28`). Lo medido es el **mecanismo**, no una afirmación sobre la banda — y la
   enumeración exhaustiva no llega a la banda (la pared de `C4_en_la_banda`).

## 8. Estado

```
(P-1)  término principal      HECHA
(P-3)  exacta                 CERRADA
(P-3)  cuantitativa           ⟸ B_spec + p₀  (⚠ ver la corrección abajo)
(P-2)  por Fourier            AMURALLADA, cuatro certificados + el LLT no transporta
(P-2)  por switchings         ← la contabilidad CIERRA con margen log m/log log m,
                                y queda reducida a (A) concentración de φ + (B) el conteo
                                local de patrones = la familia (LOW-W)
```

> ⚠⚠ **«sin abiertos propios» quedó corregido el mismo día —
> `R1_bspec_no_es_gratis_2026-08-17.md`**: `B_spec` **no es gratis en R1** (`(H2)` se cerró en
> (RAM) porque **el corte construye el host**; R1 **recibe** el host de un adversario), y además
> la convención por **filas** es **falsa** para `aks` (`λ² = Θ(m²)`, constante `1/48`). Con
> **doble centrado** vale y queda plana en los cuatro hosts en clase, pero está **Medida, no
> Probada** ⟹ **`(P-2)` NO es la única abierta.**

**Lo siguiente**, y ahora está en un solo lugar: **(B) sobre hosts de la clase**, o sea
`E_{S∈L_j}[#{(v,w) : S−v+w regular}]` en un `C`-Ramsey — que es `(LOW-W)` con `j` = el nivel.
⚠ Y **(A) es escritura**: `φ` es cuadrático en `1_S` con suma fija, así que la concentración
sale de dos momentos; no está escrita.

## 9. Código

```
codigo/R1_switch_matriz.py   la matriz E(j→j') y la cota de un salto      (T-1)…(T-5)
codigo/R1_switch_dp.py       la escalera óptima por camino más ancho      (D-1)…(D-4)
codigo/R1_switch_caida.py    la caída por paso y las trampas por nivel    (E-1)…(E-4)
codigo/R1_switch_ultimo.py   el álgebra del patrón prescrito y su escala  (F-1)…(F-4)
```
