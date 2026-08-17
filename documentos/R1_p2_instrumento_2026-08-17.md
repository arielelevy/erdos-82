# R1 — El detector de duales era CIEGO, y el blanco de (P-2) está mal enunciado

> **Qué es esto.** Se fue a medir `(P-2)` **dentro de la banda** —`y ∈ [C log₂m , 1,3√m]`, la
> zona que nadie había medido porque el instrumento existente corre a `y = 2log₂m`, o sea en
> el borde donde `y ≈ hom` y la conclusión es vacua—. La etapa de PODER, que es obligatoria
> antes de leer cualquier «el adversario no encontró nada», **falló**, y al abrirla salieron
> tres cosas.
>
> Etiquetas: **Probado / Verificado / Refutado / Abierto**.

---

## 1. El detector `S(G)` es ciego a duales EXACTOS — **Refutado, con certificado**

`R1_p2_offdiag.jl` mide `S(G) = max_{θ lejos de los duales} |Φ(θ)|/Φ(0)` buscando el máximo
por **recocido en `θ`**. La aritmética de que existe un máximo global que el recocido tiene
que encontrar es de dos líneas y es exacta:

> En `2cliques`, un `y`-conjunto con `a` vértices en la primera clique tiene
> `e(S) = C(a,2) + C(y−a,2) = C(y,2) − a(y−a)`.
> Con **`y` impar**, `a` e `y−a` tienen paridad opuesta ⟹ `a(y−a)` es **siempre par** ⟹
> `e(S) ≡ C(y,2) (mod 2)` para **todo** `S` ⟹ en `θ = ¼𝟙` la fase es constante ⟹
> **`|Φ| = Φ(0)`, o sea `S(G) = 1` exacto**, el máximo posible.

Evaluado a mano contra lo que el recocido informa (`codigo/R1_p2_aguja.jl`, MC 40.000
tuplas, piso `0,005`):

```
 host          m    y   en ¼𝟙   en ¾𝟙   S_recocido   predicción
 2cliques     64   11   1,0000   1,0000     0,4976    1,00 (dual EXACTO)
 bipartito    64   11   1,0000   1,0000     0,3303    1,00 (dual EXACTO)
 2cliques     64   21   1,0000   1,0000     0,0132    1,00 (dual EXACTO)   ← el PISO
 bipartito    64   21   1,0000   1,0000     0,0129    1,00                 ← el PISO
 2cliques    128   11   1,0000   1,0000     0,3262    1,00
 2cliques    128   21   1,0000   1,0000     0,0105    1,00                 ← el PISO
 bipartito   128   21   1,0000   1,0000     0,0119    1,00                 ← el PISO
 gnp         128   21   0,0045   0,0054     0,0109    piso                 ✓
 2cliques    128   14   0,0086   0,0001     0,2594    sin dual exacto      (ver §4)
```

> **A `y = 21` la verdad vale `1,0000` —el máximo absoluto— y el recocido informa `0,0105`,
> que su propio veredicto etiqueta «en el piso — sin degeneración».**

Y la ceguera **crece con `y`** (`y=11`: encuentra `0,33`; `y=21`: nada), porque el dual es un
**punto** en un espacio de dimensión `y`: es aguja en un pajar, y el pajar crece
exponencialmente. Es el mismo patrón que el greedy de `hom` del 17/08: **un detector que es
cota inferior no puede sostener una afirmación de ausencia.**

### ⟹ Qué deja de valer

El índice `R1_INDICE §10(C)` —«**La búsqueda adversarial NO encuentra degeneración a
escala**», con la lectura «`libre ≈ cramsey`: la restricción C-Ramsey no está atando»— usa
este buscador. **No es evidencia**: el buscador no encuentra degeneración ni cuando la
degeneración es total y está en un punto conocido. Y `§10(D)` («el mecanismo de la ley de
intercambio queda respaldado a `m = 4096`») se apoyaba en (C), así que baja con él.
**Lo que sobrevive es `§10(A)` y `§10(B)`** en su parte **positiva** (los hosts construidos
que degeneran, medidos directamente, dan `42×` el piso); sus partes **negativas** («el clique
plantado no degenera») quedan sin respaldo, por la misma razón.

## 2. El arreglo, y sale de un teorema que el repo ya probó — `S_struct`

No hay que buscar a ciegas: **(P-3) completa** dice dónde pueden estar los duales exactos.
Si `|Φ(θ)| = Φ(0)` entonces `ψ_{ij} = θ_i + θ_j ∈ {0,½}` para todo par, y de ahí que **o
todos los `θ_i ∈ {0,½}`, o todos en `{¼,¾}`**. Y `Φ` es **simétrica en las coordenadas de
`θ`** (la suma es sobre tuplas ordenadas de vértices distintos), así que de un patrón de dos
valores **sólo importa cuántas** coordenadas toman el valor alto. Luego:

```
la lista COMPLETA de candidatos a dual exacto tiene O(y) puntos, no 4^y:
  (a) diagonal      t·𝟙 con t = p/q, q ≤ 12          (Lema 11 cubre q ≥ 3)
  (b) dos valores   w coordenadas en b, y−w en a, con (a,b) ⊂ {0,¼,½,¾}
```

`S_struct` evalúa la lista entera en grueso, refina los cinco mejores, y **recocina sólo
localmente** alrededor del mejor (para agarrar casi-duales). El recocido deja de ser el
buscador y pasa a ser el refinador. `codigo/R1_p2_estructurado.jl`.

**(F-1) el control de poder, y esta vez es una verdad conocida, no una expectativa**: en
`2cliques`/`bipartito` con `y` impar el dual exacto existe por la aritmética de §1, así que
el instrumento **tiene** que devolver `1,0000`. Lo devuelve — y además encuentra que a `y`
**par** también hay dual exacto, en el patrón `0^{y−2}|½^2`, que es exactamente el caso
`|W| = 2` del teorema (P-3) («todo par gemelo o anti-gemelo ⟹ XOR»). ⟹ **dientes a todo `y`,
en las dos paridades, `200×` el piso.**

## 3. La banda, medida con el detector sano

`m = 1024`, piso de MC `0,005` (40.000 tuplas):

```
 host          y=40 (4log₂m)    y=42 (1,3√m = techo)   y=43 (impar)
 2cliques      1,0000 = 200×      1,0000 = 200×          1,0000 = 200×
 bipartito     1,0000 = 200×      1,0000 = 200×          1,0000 = 200×
 gnp           0,0132 =  2,6×     0,0119 =  2,4×         0,0161 =  3,2×
 clique3log    0,0110 =  2,2×     0,0101 =  2,0×         0,0101 =  2,0×
 cliqueSqrt    0,0111 =  2,2×     0,0108 =  2,2×         0,0115 =  2,3×
 indepSqrt     0,0100 =  2,0×     0,0107 =  2,1×         0,0129 =  2,6×
 umbral        0,0152 =  3,0×     0,0332 =  6,6×         0,0298 =  6,0×
```

- **(F-2) VERDAD**: `gnp` se queda en `2,4–3,2×` el piso, que es exactamente el techo de
  sobreajuste esperado (máximo de ~520 candidatos con ruido `0,005` ⟹ ~`3σ`). ✓
- **(F-3) LECTURA**: los hosts **dentro** de la clase (`clique3log`) y los de afuera por
  clique/independiente plantado se quedan **en el nivel de ruido en toda la banda**,
  incluido el techo derivado y las dos paridades.
- `umbral` (vecindades **anidadas**, `hom = m/2`, fuera de la clase) es el único que asoma:
  `3,0 → 6,6×`. Consistente con el Lema 3 —anidación **es** la degeneración— y con que esté
  fuera de la clase.

⟹ **evidencia de que no hay falla GRUESA de (P-2) a escala fija dentro de la banda**, y esta
vez con un detector cuyo poder está **demostrado** (`200×`) en cada escala leída. Es lo que
`§10(C)` afirmaba y no podía sostener.

⚠ **Lo que esto NO es**: hosts **construidos**, no búsqueda adversarial. Y el piso de MC
(`0,005`) sigue **muy** por encima del blanco de `(P-2)`, así que detecta fallas gruesas y
nunca verifica `(P-2)`. Sigue siendo cota inferior — pero ahora con poder demostrable en vez
de ninguno, y eso es lo que habilita la etapa del adversario.

## 4. ★★ El blanco `(P-2′)` está MAL ENUNCIADO — y lo prueba la fórmula del propio repo

`R1_lemas` deja el blanco así: *basta `|Φ(θ)| ≤ m^{y/2}·polylog` fuera de vecindades de los
dos puntos duales.* **Eso es falso, y falla en `gnp`.** La misma nota tiene la fórmula
`|Φ(θ)|/Φ(0) ≈ Π_{i<j}|cos(π(θ_i+θ_j))|`; evaluada en `θ = (t,0,…,0)` —un solo `θ_i` no
nulo— los `y−1` pares que tocan la coordenada 1 dan `|cos πt|` y el resto da `1`:

```
|Φ(t,0,…,0)| / Φ(0)  =  |cos(π t)|^{y−1}          (exacto para gnp en media)
t = ¼  ⟹  2^{−(y−1)/2}
```

y ese punto está **«lejos de los dos duales»** en la métrica que el instrumento usa. Contra
el blanco `m^{y/2}·polylog / Φ(0) ≈ 1/√(C(m,y))`:

```
m = 64, y = 8     verdad 2^{−3,5} = 0,088   (medido 0,115)
                  blanco 1/√C(64,8) = 1,5·10⁻⁵
                  ⟹ CUATRO órdenes de magnitud por encima, en el host SANO
```

> **No hay dos puntos duales: hay una JERARQUÍA de arcos.** Los `θ` con `w` coordenadas
> activas y `y−w` en `{0,½}` forman arcos de dimensión `w` donde `|Φ|` decae como
> `2^{−(y−w)·algo}` en vez de bajar al piso de cancelación de raíz cuadrada. Es exactamente
> la estructura de **arcos mayores / arcos menores** del método del círculo, y el
> enunciado correcto de `(P-2)` es **integrado** sobre el complemento de esa jerarquía, no
> puntual fuera de dos puntos.

⚠ **El presupuesto medido es ajustado**: el `∫|Φ|` es `O(1)·N_y` a los tamaños accesibles
(`R1_p2_generico`: la parte genérica sola da `0,85–1,04·N_y` a `y=6`, `m=20..30`, y el pico
aporta otro `≈N_y`).

> ⚠⚠ **CORREGIDO el mismo día — `R1_p2_arcos_2026-08-17.md`.** De acá se concluyó que «hay
> que calcular los arcos con su cancelación, no acotarlos». **Es al revés para la parte
> COHERENTE**: los arcos son colas gaussianas (`Q(w)/Q(0) ≈ λ^w/w!` con `λ = y·P(|N|>k)`),
> se acotan en valor absoluto, y con un radio de excisión de `O(√log y)` desvíos su aporte
> total queda en `O(1/y)` del principal. Lo ajustado de este `∫|Φ| = O(1)·N_y` es la
> **FLUCTUACIÓN**, no los arcos coherentes — y son dos cosas distintas que esta medición
> mezcla. El blanco se repara cambiando el **radio** de excisión, no el nivel.

### ★★★ Y la jerarquía de arcos **ES** la jerarquía de clases de patrón — *Derivado*

El barrido lo dice sin que se lo pregunten: **el máximo de `S_struct` sobre todos los hosts
no degenerados se alcanza SIEMPRE en un patrón con exactamente UNA coordenada distinta.**

```
m = 128    0,1335   umbral  y=11   ½^10|¾^1
m = 256    0,0781   umbral  y=22   ¼^1|½^21
m = 512    0,0815   umbral  y=18   0^17|¼^1
m = 1024   0,0520   umbral  y=30   ¼^1|½^29
m = 2048   0,0729   umbral  y=22   0^21|¼^1
m = 4096   0,0157   indepSqrt y=64 ¼^43|¾^21
```

Y la razón es **álgebra exacta**, no estadística. Con `w = 1` coordenada desalineada, los
pares dentro del bloque dan `ψ_ij ≡ 0` y los `y−1` que tocan a la especial dan `ψ ≡ ¼`, luego
la fase colapsa a `¼·deg_S(v_esp)` y

```
|Φ| / Φ(0)  =  | E_S [ i^{deg_S(v_esp)} ] |        (arco |W| = 1)
gnp:  d ~ Bin(y−1,½)  ⟹  |cos(π/4)|^{y−1} = 2^{−(y−1)/2}
umbral (vecindades ANIDADAS): 0,13 — cuatro veces más, y es exactamente su patología
```

> **El arco de orden `w` mide la anti-concentración CONJUNTA de `w` grados dentro del
> conjunto — o sea la clase de patrón de orden `w`.** `w = 1` es el **Lema 2** (Turán,
> `min(d, m−1−d) = Ω(m/log m)`); `w = 2` es el **Lema 3** (cadena anidada ⟹ independiente);
> y el hueco conocido `w ≥ 3` de los lemas **es** el hueco de los arcos de orden `≥ 3`.

⟹ **`(P-2)` y `(P-3)` cuantitativo no son dos piezas: son la misma, y la variable que las
ordena es `w`.** (`R1_lemas` ya lo sospechaba —«la versión cuantitativa de (P-3) es
esencialmente (P-2)»—; acá queda identificado el diccionario.) Y explica por qué `umbral`
—anidación pura— es el único host no degenerado que asoma: es el extremo del arco `w = 1`.

## 5. Criterios: los tres veredictos

```
(E-1) sobreajuste del recocido    anneal/rand ≈ 1 en TODO host y todo y ⟹ el recocido no
                                  fabricaba señal: lo que informaba era el máximo del ruido
(E-2) DIENTES dentro de la banda  ✗ FALLÓ — y el fallo ES el hallazgo (§1): a y impar el
                                  detector da el piso donde la verdad vale 1,0000
(F-1) dientes del detector sano   ✓ 1,0000 = 200× piso a todo y, las dos paridades
(F-2) verdad (gnp)                ✓ 2,4–3,2× piso = el techo de sobreajuste
(F-3) lectura en la banda         ✓ los hosts en clase, en el nivel de ruido
```

## 6. Lo que sigue

1. **El adversario dentro de la banda, ahora sí.** Con `S_struct` como objetivo (poder
   demostrado) y `hom` certificado por CP-SAT: recocido **sobre el grafo** buscando subir
   `S_struct` sujeto a la clase. Antes de esto no tenía sentido correrlo.
2. **Reescribir el blanco de `(P-2)`** como enunciado integrado con jerarquía de arcos, y
   contar cuántos arcos hay y cuánto aporta cada nivel `w`. Es la pieza teórica que §4 deja
   planteada, y es barata de empezar: la fórmula `Π|cos|` ya da el aporte por arco.

## 7. Código

```
codigo/R1_p2_aguja.jl          la ceguera, con la verdad evaluada a mano en ¼𝟙 y ¾𝟙
codigo/R1_p2_banda.jl          el barrido con el detector VIEJO (documenta el fallo (E-2))
codigo/R1_p2_estructurado.jl   ★ S_struct: la lista completa de candidatos + refinamiento
codigo/resultados_R1/p2_aguja.log · p2_banda_res.txt · p2_estruct_res.txt
```
