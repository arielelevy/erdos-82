# R1 — El teorema de estabilidad de capa (2026-08-17)

> **Qué es esto**: la pieza `(P-3)` cuantitativa, que era *el nudo* de R1, dejó de ser una
> pregunta de análisis y pasó a tener una **cadena con fórmula cerrada exacta**. Lo que
> queda abierto es **un** enunciado combinatorio, y está aislado.
>
> Etiquetas, estrictas: **Probado** / **Verificado** (numérico, no prueba) / **Abierto**.

---

## 0. El enunciado

Para `S` un `y`-conjunto de vértices del host, el **sesgo de capa** es

```
β(y) = | E_S [ (−1)^{e(S)} ] |,      e(S) = # aristas inducidas
```

`(P-3)` necesita `β(y) = o(1)` para todo grafo `C`-Ramsey. La versión **exacta**
(`β = 1 ⟹ familia XOR ⟹ hom ≥ m/2`) está cerrada desde ayer (Lemas 10 y 11), pero es de
medida nula: lo que la prueba usa es la versión cuantitativa.

## 1. La cadena, paso por paso

### (1) Descomposición — **Probado**

Con `S = T ⊍ {u}`, `|T| = t = y−1`, y `g(T) = E_{u∉T}[(−1)^{deg_T(u)}]`:

```
β = | E_T [ (−1)^{e(T)} · g(T) ] |  ≤  √( E_T[ g(T)² ] )        (Cauchy–Schwarz)
```

### (2) La identidad de códigos — **Probado**, verificado a `10⁻¹⁶`

Para `u ∉ T`, `(−1)^{deg_T(u)} = (−1)^{(Σ_{i∈T} r_{v_i})_u}` con `r_v ∈ F₂^m` la fila de `v`:

```
g(T) = 1 − 2 · w_{fuera de T}( Σ_{i∈T} r_{v_i} ) / (m − t)
```

⚠ El peso **restringido a las posiciones fuera de `T`**. La versión ingenua (peso sobre las
`m` posiciones) da error `0,4–0,7` a `m` chico. Verificado exacto (`1,1·10⁻¹⁶`) en cinco
hosts × `m ∈ {32,128,512}` — `codigo/R1_codigo.jl`.

### (3) ★ La fórmula cerrada: es un **Krawtchouk** — **Probado**, verificado a `10⁻¹²`

Sea `g̃(T)` el promedio sobre **las `m` columnas** (sin excluir `T`), y
`d(u,u')` la distancia de Hamming entre las filas `u` y `u'`. Entonces **exactamente**:

```
        E_T[ g̃(T)² ] · m  =  (1/m) · Σ_{u,u'}  K̂_t( d(u,u') ) ,
                              K̂_t(k) = K_t(k;m) / C(m,t)
```

porque para `u,u'` fijos, `E_T[Π_{i∈T} (−1)^{A_iu+A_iu'}]` es el promedio hipergeométrico de
`±1` sobre `(y−1)`-subconjuntos, o sea el **Krawtchouk normalizado**.

- La **diagonal** `u=u'` da `K̂_t(0) = 1`, y aporta `1`. **Ese es el valor genérico medido**:
  `gnp` da `E[g̃²]·m = 1,000` a `m = 64, 128, 256` ✓.
- Verificado por enumeración completa de todos los `T`: error `0` a `1,9·10⁻¹²` en 20 casos
  (`gnp`, `aks`, `2cliques`, `bipartito`, `umbral`) — `codigo/val_krawtchouk_estabilidad.jl`.
- ⚠ **Conecta con maquinaria que el repo ya tiene**: es el mismo Krawtchouk del lado de
  `Σ^{1/k}` en la línea (RAM). Mismo objeto, otro uso.

### (4) De `g̃` a `g` — **Probado**

`m·g̃ = (m−t)·g + Σ_{u∈T} ε_u` con `|Σ_{u∈T} ε_u| ≤ t`, luego `|g| ≤ (m|g̃| + t)/(m−t)` y

```
E[g²]  ≤  ( m²·E[g̃²] + 2mt·√(E[g̃²]) + t² ) / (m−t)²
```

Con `E[g̃²] ≤ K/m` y `t = O(log m)` esto da `E[g²] ≤ (K+o(1))/m` — el término cruzado es
`O(t·m^{−3/2})`, despreciable. La cota es **ajustada**: a `m=16, t=4` predice `|g| ≤ 1,0`
contra `|g| = 1,0` medido en `2cliques`.

### (5) La cota de la banda — **Verificado** (falta la cota clásica escrita)

Partiendo la suma de (3) por nivel de correlación `ρ(u,u') = 1 − 2d/m`:

```
|ρ| ≤ 1−ε   (banda central)  ⟹ aporta ≤ m · M_t(ε,m),   M_t(ε,m) = max_{|ρ|≤1−ε} |K̂_t(k)|
|ρ| > 1−ε   (casi-gemelos)   ⟹ aporta ≤ N_ε / m
```

**`m · M_t(ε,m) ≤ 1` medido**, y el `t` que hace falta es **`≈ log₂ m`**:

```
ε = 0,50    m=64 → t=6    128 → 8    256 → 8    512 → 10    1024 → 10
            (la predicción ingenua log m/ε daría 9, 10, 12, 13, 14: el Krawtchouk
             decae MÁS RÁPIDO que ρ^t, así que la capa requerida es menor)
```

⚠ **Refutación registrada**: la cota **multiplicativa** `|K̂_t(k)| ≤ |ρ|^t` **es falsa**
punto a punto — falla siempre en `k ≈ m/2` (razón hasta `10⁶`), donde `ρ^t` colapsa más
rápido que el Krawtchouk. En valor **absoluto** ahí los dos son `≲ 10⁻⁵`, así que la cota
correcta es la **absoluta sobre la banda** (`M_t`), no la multiplicativa. El criterio estaba
mal planteado, no el teorema — `codigo/val_kraw_puntual.jl` y `val_kraw_banda.jl`.

### (6) ★★ El paso que vuelve la hipótesis (casi) gratis — **parcialmente Probado**

`N_ε = #{pares con |ρ| > 1−ε}`. **El teorema NO pide `N_ε = 0`**, pide `N_ε = O(m·polylog)`:

> Un **apareamiento entero** de gemelos exactos aporta `N = m` y **pasa**. Lo que rompe es
> una **clase** grande: una clase de tamaño `s` aporta `s(s−1)`.

Y para **gemelos exactos** eso es gratis de `C`-Ramsey: *una clase de gemelos exactos es un
clique o un independiente*, así que `hom ≤ C log m` acota cada clase, y como los gemelos
exactos forman una **relación de equivalencia**:

```
N₀ = Σ_clases s_i(s_i−1) ≤ (max s_i)·Σ s_i ≤ C·m·log m
⟹  E[g̃²]·m = O(log m)  ⟹  β ≤ O( √(log m / m) ) → 0        ∎ (para gemelos exactos)
```

Medido — `codigo/R1_casigemelos.jl`, tres controles:

```
(V) verdad    gnp / aks       N_ε = 0 exacto;  peor|ρ| 0,44 → 0,19  (cae como m^{−1/2}) ✓
(D) dientes   gnp+clase(s)    N = s(s−1) EXACTO: 2, 12, 56, 240                         ✓
    degenerados  umbral N/m = 253 · 2cliques N/m = m−1 = 511                      GRANDE ✓
```

⚠ La columna `hom` de ese script es un **greedy**, o sea cota inferior, y **falla**: dice
`hom = 9` para `gnp+clase(16)`, que por construcción tiene un independiente de 16. No
apoyarse en ella; para `hom` va el exacto por CP-SAT (`R1_hom.py`).

---

## 2. Lo que queda abierto — **UNA cosa, y aislada**

> **(CASI-GEMELOS)** — *Abierto*. En un grafo `C`-Ramsey sobre `m` vértices, ¿cuántos pares
> `u ≠ u'` tienen `d(u,u') ≤ m/log m`? Hace falta `O(m·polylog m)`.

Por qué es **esa** la cota y no otra: un par a correlación `ρ` no aporta `1` sino `ρ^t`, y
con `t ≈ log m` un par sólo pesa si `ρ ≥ 1 − O(1/log m)`, o sea `d ≤ O(m/log m)`. Los
casi-gemelos "moderados" ya los come la banda del paso (5).

**Por qué no es gratis como el caso exacto**: la relación "casi-gemelo" **no es de
equivalencia** y una familia de casi-gemelos **no es homogénea**, así que el argumento de
`hom ≤ C log m` no se transporta directo. Es el único hueco.

⚠ Y hay una razón para no esperar que `C`-Ramsey prohíba gemelos: **explotando** un grafo
`C`-Ramsey sobre `m/2` vértices (cada vértice → un par independiente) se obtiene un grafo
que **sigue siendo `C`-Ramsey** y tiene `m/2` pares de gemelos exactos. O sea: los gemelos
**existen** dentro de la clase, y por eso el enunciado correcto es de **conteo**, no de
ausencia. Esa construcción da `N₀ = m`, justo en el borde de lo que la cota admite —
consistente.

---

## 3. Estatus de `(P-3)` después de esto

```
                                      antes (16/08)          ahora (17/08)
version EXACTA (beta = 1)             Probada                Probada
version CUANTITATIVA                  ABIERTA, sin forma      reducida a (CASI-GEMELOS),
                                      (el "nudo")             con formula cerrada exacta
formula para E[g^2]                   no existia              Krawtchouk, exacta a 1e-12
la hipotesis que hace falta           "no hay casi-gemelos"   N_eps = O(m polylog)
                                      (falsa: los gemelos      — y el caso EXACTO sale
                                       existen en C-Ramsey)     GRATIS de C-Ramsey
```

⚠ **Nada de esto está Probado end-to-end**: los pasos (1)(2)(3)(4) y el caso exacto de (6)
sí; el paso (5) está **Verificado** y le falta escribir la cota clásica de Krawtchouk sobre
la banda; y **(CASI-GEMELOS) está Abierto**. La etiqueta global de `(P-3)` cuantitativo es
**Reducción**, no Teorema.

## 3bis. El ataque adversarial a (CASI-GEMELOS) — corrida del 17/08 en la VM

En vez de medir un proxy, el adversario **maximiza directamente la cantidad que el teorema
acota**, `Q_t = E_T[g̃²]·m`, sujeto a `hom ≤ 2,5·log₂ m`. Valor genérico `Q = 1`.

### El instrumento, y lo que costó tenerlo

⚠ **Dos corridas no decidieron nada, y el control (P) las cazó las dos.** Registro:

1. Volteo de una arista con `T₀ = 0,6`: `Q` se quedó en `1,000` los 4000 pasos. Incrementos
   de `~10⁻³` contra `T = 0,6` es paseo aleatorio puro.
2. Volteo + copia parcial de fila (`m/8` posiciones) con `T₀ = 0,01`: **también** `Q = 1,0`,
   y **sin restricción de `hom`**. Diagnóstico: copiar `m/8` posiciones deja `ρ ≈ 0,12`, y
   `0,12^t ≈ 0` — **cero gradiente**. Aguja en un pajar, no falla de la clase.
3. Con **copia de fila ENTERA** (gemelo exacto en un paso): el control (P) pasa
   contundente — **`Q libre = 128,0` a `m=128` y `96,0` a `m=96`, o sea exactamente `m`,
   el máximo posible.** Recién ahí la corrida con restricción significa algo.

⚠ **Y la enmienda de criterios**, también registrada: los criterios v1 eran por constante
(`muere si Q ≥ 0,1m` / `sostiene si Q ≤ 5 log m`) y **se pisan a `m` chico** — a `m=96` son
`9,6` y `22,8`, y el máximo *sano* alcanzable (clases de gemelos de tamaño `hom`) vale
`Q ≈ hom ≈ 16`, que dispararía el criterio de muerte estando en el régimen bueno. **La
constante no separa las hipótesis; las separa el escalado en `m`.** Criterios v2: decide la
pendiente log-log de `max Q` sobre `m = 64..512`.

### Resultado (primera tanda, 5000 pasos)

```
m=64    Q = 12,33 / 11,62        m=192   Q = 5,96 / 5,29
m=96         8,65 /  4,77        m=256        6,60 / 5,71
m=128        7,21 /  5,85        pendiente log-log ≈ −0,45
```

**`Q` BAJA con `m`** — muy lejos del `+0,25` que mataría la rama, y consistente con (C-B).

⚠ **Dos salvedades, y hay que declararlas**:

- **Los grafos que lograron esos `Q` NO son C-Ramsey.** El greedy de 3 reinicios que
  penalizaba durante el recocido subestima `hom`, y el adversario lo explotó: los mejores
  dan `hom_greedy = 28` (umbral 15) y `32` (umbral 20). ⟹ los números valen como **cota
  superior generosa** (adversario con el doble de presupuesto de `hom`), no como el máximo
  de la clase. Relanzado con 14 reinicios y penalización `1,20`.
- **Falta descartar saturación de búsqueda**: 5000 pasos rinden menos a `m` grande, así que
  la caída podría ser del instrumento. Control corriendo a 12.000–30.000 pasos.

### (C-D): la hipótesis se debilita subiendo la capa — **confirmado**

```
m=64 (t=6,12,18,24):    14,05 → 11,62 → 10,69 → 10,14
m=256 (t=8,16,24,32):    9,01 →  6,69 →  5,20 →  4,18
```

`Q_t` **decrece en `t`**, tal como predice `ρ^t ≈ e^{−δt}`. Y como R1 elige `y` en todo el
rango `ω(log m) … √m`, esto juega **a favor**: a capa más alta sólo sobreviven los pares
más cercanos a gemelos exactos, que es justo el caso que ya sale gratis.

### La certificación exacta, y por qué cambió el diseño

⚠ **El greedy mordió tres veces el mismo día.** CP-SAT resolvió **óptimo** sobre los seis
grafos que el recocido con restricción dura había dejado pasar:

```
grafo        m     ω      α     hom real   umbral   veredicto
m128_s1    128    23     20        23       17,5    VIOLA C-Ramsey
m128_s2    128    17     23        23       17,5    VIOLA
m192_s1    192    25     26        26       19,0    VIOLA
m192_s2    192    33     22        33       19,0    VIOLA
m256_s1    256    26     32        32       20,0    VIOLA
m256_s2    256    28     28        28       20,0    VIOLA
```

(todos `OPTIMO`, y con verificación a mano de que el conjunto devuelto es clique /
independiente — `codigo/certificar_hom.py`).

⟹ **el greedy es inservible como detector de restricción en este problema**, ni con 14 ni
con 40 reinicios. Pero la lectura que queda es fuerte y va en la dirección correcta:

> El adversario, **con presupuesto de `hom` 1,3–1,7× MAYOR** que el que la clase permite,
> sólo llegó a `Q ≈ 3,0–3,6` a `m = 128–256`, cuando romper la estabilidad pide
> `Q ~ 0,1m = 13–26`. Y `Q` se mantiene **plano** mientras el umbral crece con `m`.

⟹ **Cambio de diseño (v5)**: dejar de pelear con la restricción y **medir la ley de
intercambio** — barrer un objetivo de `hom`, medir el par `(hom certificado por CP-SAT,
max Q)`, y leer la curva `Q(hom)`. Es inmune al problema del greedy (que pasa a ser sólo el
empujador durante el recocido) y es el mismo patrón que la ley de intercambio de (RAM).
Criterios en `codigo/R1_ley_intercambio.jl`, fijados antes de correr.

## 3ter. ★★★ LA LEY DE INTERCAMBIO `Q(hom)` — el resultado del 17/08

El diseño que sí funcionó: **no restringir `hom` y leer `Q`, sino barrer un objetivo de
`hom` y medir el par `(hom certificado por CP-SAT, max Q)`**. Inmune al problema del greedy,
que pasa a ser sólo el empujador durante el recocido.

### La curva, con `hom` CERTIFICADO (CP-SAT óptimo, conjunto verificado a mano)

```
m = 128   (umbral C-Ramsey 17,5)        m = 256   (umbral 20,0)
hom cert.   Q       Q/m                 hom cert.   Q        Q/m
   25      4,24    0,033                   30      4,64     0,018
   27      4,49    0,035                   45      7,05     0,028
   29      4,19    0,033                   74     16,38     0,064
   43     13,52    0,106                  128*    99,44     0,389   (*greedy, = m/2)
```

⚠ **El greedy subestimaba `hom` un 40–60 %**: donde decía 16/18/32/20/30/64, CP-SAT da
25/27/43/30/45/74 — **todos óptimos**. La curva de arriba usa el certificado.

### La lectura, y es la decisiva

> **`Q ≈ 4,2–4,6` en `hom ≈ 25–30`, IGUAL a `m = 128` y a `m = 256`.**
> El mismo múltiplo del umbral (1,4× y 1,5×) da el mismo `Q` **absoluto** — o sea `Q/m` se
> parte al medio cuando `m` se duplica. `Q` **no crece con `m`**.

Y del otro lado, lo que cuesta romper algo:

```
llegar a Q = 0,1 m  cuesta  hom = 43 a m=128 (2,5× el presupuesto, = 0,34 m)
                            hom > 74 a m=256 (3,7× el presupuesto, = 0,29 m)
⟹ hom necesario ≈ 0,3 m — LINEAL en m, contra los O(log m) que la clase C-Ramsey permite.
```

**El intercambio es lineal contra logarítmico: un factor `m/log m` de margen.**

⚠ **Lo que esto NO es**: *ningún punto certificado cayó dentro de la clase C-Ramsey* — el
adversario nunca logró bajar el `hom` real hasta `2,5 log₂ m`, ni con objetivo 16. O sea que
la evidencia es de una clase **estrictamente más grande** que la que interesa, y por
monotonía eso empuja en la dirección buena, pero **no es una cota probada**: el recocido no
es exhaustivo. Etiqueta: **Verificado adversarialmente**, no Probado.

⚠ **Y las lagunas del barrido**: `m = 384` no produjo ningún punto y `m=256 s1` falló en los
objetivos bajos — la penalización de dos lados con peso `m/20` es demasiado dura a `m`
grande y el recocido no alcanza el objetivo. Son `NaN` en la tabla, no ceros.

## 4. Código

```
codigo/R1_codigo.jl                   la identidad de codigos (BitMatrix, sin limite de m)
codigo/R1_estabilidad_probada.jl      la formula cerrada vs medicion directa
codigo/val_krawtchouk_estabilidad.jl  ★ la identidad de Krawtchouk, exacta por enumeracion
codigo/val_kraw_puntual.jl            la refutacion de la cota multiplicativa
codigo/val_kraw_banda.jl              M_t(eps,m): la cota en su forma correcta
codigo/R1_casigemelos.jl              N_eps con los tres controles
```
