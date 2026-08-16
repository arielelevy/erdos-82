# Lema F.3c′ — el cociente modulado en **banda ancha**: la prueba de F.3c ya era agnóstica a la banda

**2026-08-16 (noche).** Cierra el último ítem de (a) en `ruta_incondicional_2026-08-16.md`.
Etiqueta: **Probado** (la prueba es la de F.3c con un solo paso generalizado) +
**Verificado exacto (FC2, 5/5)**. Código: `codigo/f3c_banda_ancha.jl`.
Estado global: `estado_2026-08-09.md`.

---

## 1. Por qué hacía falta

`F3c_2026-08-15.md` probó el Lema F.3c **bajo la hipótesis `q_uv ∈ [½−η_b, ½+η_b]` con
`η_b ≤ 0,044`** — una banda angosta. Pero la referencia que entrega el **corte espectral**
no la respeta: medida sobre hosts en ventana, da `q_uv ∈ [0,29, 0,74]`
(`RQ_modulado_constante_2026-08-16.md`). Si F.3c dependiera de la angostura, la Definición
3.1 no podría tomar el corte y (H2) seguiría siendo hipótesis.

**No depende.** Al releer la prueba, `η_b` chico se usa en **un solo lugar**, y sólo para
escribir el resultado en forma de Taylor.

## 2. Enunciado

> **Lema F.3c′.** Sea `μ_mod` el modelo producto modulado con `P[u∼v] = q_{uv}` y
> `P[a\text{-bit}_u] = q_{a,u}`, todos en una banda `[q₋, q₊] ⊂ (0,1)` que contiene a `q̄`.
> Sea
>
> ```
> ρ  :=  max{  [(1−q₋)/q₋] / [(1−q̄)/q̄] ,   [(1−q̄)/q̄] / [(1−q₊)/q₊]  }
> ```
>
> el **cociente de esquina** de la banda. Entonces cada uno de los 8 cocientes de conteos
> de ventana bajo corrimientos unitarios cumple
>
> ```
> R_mod(x)  =  R_hom(x) · ρ^{±3}
> ```
>
> — distorsión **constante**: uniforme en el combo, en `k` y en `m`, y **sin exposición al
> `k²`**.
>
> *(F.3c es el caso `[q₋,q₊] = [½−η_b, ½+η_b]`, donde `ρ = (½+η_b)/(½−η_b) = 1+4η_b+O(η_b²)`
> y se recupera la forma `(1+O(η_b))^{≤3}`.)*

## 3. Prueba — dónde cambia y dónde no

Los cuatro pasos de F.3c, revisados uno por uno:

**(a) La biyección de S1.1 es ponderable.** El doble conteo `(F,v) ↔ (F₀,π,v)` vale para
pesos producto, y el peso del core factoriza exacto. **No usa la banda.** *(Sin cambio.)*

**(b) El cociente es un promedio de razones en banda.** Dividiendo las dos identidades de
S1.1 —con el **mismo `𝒜`** en las dos líneas— los pesos `w(F₀,π)` y los factores de slots
son comunes al numerador y al denominador, así que

```
M^∖_π / M^∩_π  =  promedio ponderado de  (1−q_{a,v})/q_{a,v}  sobre v
```

⚠ **Éste es el único paso que tocaba la banda**, y lo que necesita es una propiedad que no
tiene nada que ver con que sea angosta: **un promedio ponderado de valores en un intervalo
cae dentro del intervalo**. Como `q ↦ (1−q)/q` es decreciente, el promedio está entre
`(1−q₊)/q₊` y `(1−q₋)/q₋`, o sea a distancia multiplicativa `≤ ρ` del valor homogéneo
`(1−q̄)/q̄`. F.3c escribía esa distancia como `(1±2,2η_b)`, que es su **desarrollo de Taylor
para banda angosta**; escribirla como `ρ` es **estrictamente más general y exacto**.

**Los factores de aristas internas —la exposición `k²`— se cancelan idénticamente**, porque
nunca difieren entre las dos líneas de S1.1. *(Sin cambio, y es lo que mantiene la
distorsión constante en vez de `poly(k)`.)*

**(c) `X̄/Ȳ` modulados.** `X̄_mod` es a su vez un cociente mismo-`𝒜`, así que el mismo
argumento de esquinas da `X̄_mod/Ȳ_mod = (X̄/Ȳ)_hom·ρ^{±1}`. La no-degeneración (S3b) se
hereda: la ley de conservación de la ventana es *reference-free*. *(Cambio idéntico al de
(b).)*

**(d) Composición.** Cada uno de los 8 estados de `u₀` se alcanza con **≤ 3 movimientos
elementales** (S1 §4), cada uno con distorsión `ρ^{±1}` por (b)–(c). ⟹ `ρ^{±3}`. **No usa
la banda.** *(Sin cambio.)* ∎

⟹ **La prueba de F.3c ya era agnóstica a la banda.** Lo único específico de `η_b ≤ 0,044`
era la forma en que estaba *escrito* el resultado.

## 4. Verificación FC2 — criterio prefijado, enumeración exacta

`m = 16`, `k = 4`, conteos esperados por enumeración completa. Criterio fijado **antes** de
medir: `|R_mod/R_hom| ≤ ρ³` para toda la banda, hasta `η = 0,24` (la del corte).

```
 eta    banda            rho     rho^3    R_mod     |Rm/Rh|   vs rho^3   veredicto
0,044   [0,456, 0,544]  1,193    1,698   0,51515    1,0217     0,602      CUMPLE
0,10    [0,400, 0,600]  1,500    3,375   0,50628    1,0396     0,308      CUMPLE
0,15    [0,350, 0,650]  1,857    6,405   0,50928    1,0334     0,161      CUMPLE
0,20    [0,300, 0,700]  2,333   12,704   0,52864    1,0044     0,079      CUMPLE
0,24    [0,260, 0,740]  2,846   23,056   0,56096    1,0658     0,046      CUMPLE
```

**5/5, y el resultado es más fuerte que el enunciado.** La cota por esquinas crece de
`1,70` a `23,06` al abrir la banda, pero **la distorsión medida no crece**: se queda en
`1,00–1,07` en todo el rango. A `η = 0,24` la cota es floja por un factor **22×**.

Es el mismo fenómeno que F.3c ya había observado a `η` chico (*"las esquinas casi no se
pagan"*, distorsión `≈ η/2` contra la cota `10η`): el promedio ponderado se queda **cerca
del centro** de la banda, no en las esquinas. La cota por esquinas es correcta y suficiente;
la realidad es mucho mejor.

## 5. Consecuencia

```
la Definición 3.1 puede tomar el CORTE          ✔ su referencia cae en banda [0,29, 0,74]
F.3c′ cubre esa banda                           ✔ Probado, y verificado 5/5
la distorsión sigue siendo CONSTANTE            ✔ ni poly(k) ni creciente en m
```

⟹ **el ítem (a) de `ruta_incondicional` queda cerrado**: no hay nada en el cociente
modulado que impida usar la referencia del corte. Combinado con la uniformidad en escala
(`H2_uniformidad_escala_2026-08-16.md`) y la precondición de banda
(`RQ_rank_r_2026-08-16.md`), **(H2) deja de necesitarse como hipótesis: la entrega el
corte por construcción.**

⚠ **Lo que esto NO hace.** No toca la vara, que sigue siendo *Medido* y sigue estando en los
dos teoremas. T2 pasa a depender **sólo** de ella y de los tres ítems mecánicos de (c) —que
es exactamente el objetivo que `ruta_incondicional` fijó para este paso—, no a ser
incondicional todavía.
