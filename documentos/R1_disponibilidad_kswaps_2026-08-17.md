# La disponibilidad de `k`-swaps tiene FORMA CERRADA — y reorienta el problema

> ⚠ **§6 desactualizado (21/08)**: «todo lo abierto de R1 se apoya en una sola familia» ya no
> vale — `R1_j4_refuta` mostró que el conteo crudo falla a `j ≥ 4`, `R1_pesos_por_nivel` que
> el objeto correcto es el promedio, y el gate del 21/08 retiró `(ND-w)` de tamaño del mapa.

> **Qué es esto.** La ruta de cota inferior de R1 quedó apoyada en el descenso por `k`-swaps
> (`R1_LLT_no_transporta` §4), y `C4_en_la_banda` lo midió adentro: `k=3` da `100 %` en los dos
> puntos de la banda accesibles. Lo que faltaba era entender **qué gobierna** eso, porque la
> enumeración completa —el instrumento— se termina en `k = 4`.
> Resultado: **la disponibilidad es un conteo de Poisson con media explícita**, verificado
> exactamente contra lo medido. Eso (a) **deriva la ley `c_k` en vez de postularla**, (b) **rompe
> el muro del instrumento para la mitad de disponibilidad**, (c) corrige el `k ~ √m/log m` que
> escribí antes: alcanza **`k = O(log log m)`**, y (d) **muestra que la disponibilidad no era el
> cuello.**
>
> Etiquetas: **Derivado / Verificado / Abierto**.

---

## 1. Qué es un `k`-swap, en términos de clases de patrón

`c4_kswaps_enumerados` usa el potencial `φ(d) = min_{r factible} Σ_i (d_i − r)²` (la distancia²
al vector regular factible más cercano; el `r` recorre los pares cuando `y` es impar — la
paridad del handshake, otra vez). Un **`k`-swap de granularidad ≤1** desde `S` saca
`T_out ⊂ S` (`|T_out| = k`) y mete `T_in ⊂ V∖S` tal que el vector de conteos sobre los
retenidos `R = S∖T_out` se preserva salvo `±1` en **una** coordenada:

```
Σ_{v∈T_in} A_{wv}  =  |N(w) ∩ T_out|   para todo w ∈ R,  salvo ≤1 coordenada (±1)
```

Escrito con el vector de patrón `c_R(v) = (A_{wv})_{w∈R} ∈ {0,1}^{y−k}`:

> **un `k`-swap existe ⟺ el vector objetivo `cout` se escribe como SUMA de `k` vectores de
> patrón de vértices de afuera** (salvo `±1` en una coordenada).

⟹ **la disponibilidad de `k`-swaps es una pregunta sobre el perfil de clases de patrón de orden
`y−k`** — la misma jerarquía que gobierna los arcos de `(P-2)` y `(P-3)` cuantitativo
(`R1_p2_instrumento` §4). No es un mecanismo aparte.

## 2. La forma cerrada — **Derivado**

Para `gnp`, las entradas de `Σ_{v∈T_in} c_R(v)` son `Bin(k,½)` independientes por coordenada,
así que con `b_k(j) = C(k,j)/2^k`:

```
P(un k-conjunto de afuera sirve) = [Π_{w∈R} b_k(cout_w)] · (1 + Σ_{w₀} [b_k(cout_{w₀}+1)+b_k(cout_{w₀}−1)] / b_k(cout_{w₀}))
```

y promediando sobre `cout` (que es `Bin(k,½)` por coordenada, porque `T_out` es un `k`-conjunto
del propio `S`) aparece **solo** el `p_k`:

```
E_cout [ Π_{w} b_k(cout_w) ]  =  ( Σ_j b_k(j)² )^{y−k}  =  p_k^{y−k},      p_k = C(2k,k)/4^k
```

> **`λ_k = C(y,k) · C(m−y,k) · p_k^{y−k} · (1 + (y−k)·κ_k)`**,   `κ_k = Σ_j b_k(j)²·[b_k(j+1)+b_k(j−1)]/b_k(j) / p_k`
>
> y el número de `k`-swaps disponibles es **Poisson(`λ_k`)**.

### ★ La ley `c_k` sale de acá, no hay que postularla

`c4_kswaps_enumerados` traía `c_k = k/log₂(1/p_k)` como predicción del umbral. Tomando logs en
`λ_k = 1` con `C(m−y,k) ≈ m^k/k!`:

```
k·log₂m + (y−k)·log₂ p_k ≈ 0   ⟺   y ≈ k·log₂m / log₂(1/p_k) = c_k · log₂m
```

⟹ **`c_k` ES el umbral `λ_k = 1`**, y el `p_k = C(2k,k)/4^k` que parecía puesto a mano es la
probabilidad de colisión de `Bin(k,½)`, que sale del promedio sobre `cout`.

## 3. Verificado contra lo medido — **exacto**

`swaps_medios` y `frac_con_swap` de `C4_en_la_banda` contra la fórmula:

```
                     λ_1 predicho   swaps_medios medido   1−e^{−λ}   frac_con_swap medido
m =   80, y = 12         4,78              —               99,2 %          100 %
m =  256, y = 17         1,054            1,05             65,1 %          65,0 %   ★ exacto
m =  512, y = 19         0,679            0,75             49,3 %           50,0 %
m = 1024, y = 21         0,422            0,25             34,4 %           25,0 %   (n=12, ruidoso)
```

El punto de `m = 256` está medido con `n = 20` conjuntos y da `1,05` contra `1,054` predicho, y
`65,0 %` contra `65,1 %`. **La distribución es Poisson y la media es la fórmula.**

## 4. ★ Lo que compra: la disponibilidad ya no necesita enumeración

```
λ_k por (m, y, k)         k=1     k=2      k=3       k=4
m =   40, y = 12         1,97    19,7      297     4,4·10³
m =  256, y = 17         1,05    33,1    2,9·10³   3,3·10⁵
m =  512, y = 19        0,679    28,1    4,0·10³   8,4·10⁵
m = 1024, y = 21        0,422    22,4    5,0·10³   1,9·10⁶
```

Se calcula a **cualquier** `k`, `m`, `y` — el muro de `k ≤ 4` era del enumerador, no del objeto.

### ★★ Y corrige el `k ~ √m/log m`: alcanza `k = O(log log m)`

`R1_C3_ya_estaba_decidido` §3 concluía que entrar en la banda pide `k ~ √m/log m`. **Eso es el
`k` del TECHO** (`y = 1,3√m`), y **R1 no necesita el techo**: le basta `y = c·log₂m` con
`c → ∞` *tan lento como se quiera*, porque eso ya da `F/log n → ∞`, que **es** #82. Con
`c = log₂log₂m`, el `k` mínimo con `λ_k ≥ 1`:

```
m =  2^8   2^10   2^12   2^16          k mínimo =  3     4     5     7
```

⟹ **`k = O(log log m)`**. Benigno para una prueba, y la forma cerrada da la disponibilidad ahí
sin enumerar.

## 5. ★★★ Y lo más importante: la disponibilidad NO era el cuello

Poniendo `λ_k` al lado del éxito del greedy:

```
                      λ_2      éxito k=2        λ_3       éxito k=3
m =   40, y = 12     19,7        76,7 %         297         100 %
m =  256, y = 17     33,1        75,0 %       2,9·10³       100 %
m =  512, y = 19     28,1        33,3 %       4,0·10³       100 %
```

> **`λ_2` está PLANO (20–33) mientras el éxito de `k=2` se derrumba `77 % → 75 % → 33 %`.**
> Hay veintiocho `2`-swaps disponibles en un `S` típico a `m = 512`, y el greedy igual se
> atasca en dos de cada tres corridas.

⟹ **la disponibilidad en un `S` TÍPICO no explica nada.** El greedy se atasca en `S`
**atípicos** —`φ` chico, pocos vértices fuera del target— y ahí el conteo que importa no es
`λ_k` sino

> **`λ_k^{baja}(φ)` = el número esperado de `k`-swaps que BAJAN `φ`, desde una configuración con
> `φ` chico.** *(Su forma cerrada sigue **Abierta**; lo que SÍ está medido es qué la bloquea.)*

Eso es el objeto correcto. Y **ya está medido qué lo bloquea** — §5bis.

## 5bis. ★★★ El bloqueo es el ENDGAME `φ = 2`, y NO lo arregla subir `k` — **Medido**

`codigo/c4_atascados.py` en la VM (`m = 512, y = 19, k = 2`): se corre el greedy hasta que se
traba y se examina el estado. **Todos los fallos son la misma configuración:**

```
  #     motivo  pasos   φ  spread  fuera  dmin_H   sw_k   ¿un 3-swap baja?
  0       tope    120    2      2      2     230     29    NO (mejor 2)
  1       tope    120    2      2      2     225     18    SI (φ 2→0)
  5   atascado     19    2      2      2     223     36    NO (mejor 2)
  (más, con tope=200: 7 fallos, TODOS φ=2, fuera=2, spread 1–2, dmin_H 227–231)
```

Lo que dice, punto por punto:

- **El descenso llega SIEMPRE a `φ = 2` sin problema.** Toda la dificultad está en **el último
  paso**: `φ = 2 → 0`.
- **La trampa tiene una sola forma**: `φ = 2` con **exactamente dos** vértices fuera del target
  por `±1` (`spread` 1 o 2 según si son `+1,+1` o `+1,−1`).
- **No hay estructura de gemelos**: `dmin_Hamming ≈ 223–231 ≈ m/2`. La trampa **no** es el
  fenómeno de casi-gemelos que (P-3) persigue.
- **Hay swaps disponibles** (`18–54`), todos **plateau**: el greedy deambula, no se queda sin
  movimientos. Por eso el modo de falla es «tope» y no «sin_swaps».
- ⚠⚠ **Y subir `k` NO lo arregla: `(K-2)` da 1 de 3 = 33 %.** Desde una trampa de `k=2`, un
  `3`-swap baja sólo un tercio de las veces. **Hay mínimos locales genuinos**, no artefactos del
  `k` chico.

**Por qué el último paso es especial, y es estructural**: un `k`-swap de granularidad ≤1 cambia
**a lo sumo UNA** coordenada retenida, y en `±1`. Desde `φ = 2` con dos vértices fuera, llegar a
`0` exige **arreglar los dos a la vez** — sacar uno en `T_out` con reemplazo exactamente
on-target **y** que la única perturbación permitida acierte al otro, con el signo correcto. Con
`k = 2` no hay holgura (`T_out` tiene que ser justo los dos); con `k = 3` hay algo, y se ve: es
el `33 %`.

⟹ **la terminación es el hueco real, y tiene forma precisa**: no es «el descenso se degrada»,
es **un problema de dos vértices en el último paso**.

⚠ **Y la estrategia ingenua queda descartada por esta medición**: «descender con `k` chico y
subir `k` cuando se traba» **no funciona** (33 %). Lo que sí funciona es `k = 3` **desde el
principio** (100 %, 6/6 a `m = 512`, mediana 7 pasos): las trampas son **alcanzables pero
evitables**, o sea que el problema es del **camino**, no del repertorio de movimientos. Para una
prueba eso significa que el argumento no puede ser «el greedy termina»: tiene que ser o un
conteo sobre caminos, o un reinicio con la trampa acotada en medida.

Dos señales adicionales de que `λ_k^{baja}` es el objeto: el cociente `λ_3/λ_2` crece
`15 → 86 → 142 → 225` con `m`, o sea que la reserva que hace falta cerca del final **crece**
aunque `λ_2` no se mueva; y el éxito depende del `tope` de pasos, que es lo que uno espera si el
último paso es una búsqueda aleatoria con tasa `λ_k^{baja}` por paso.

⚠ **Y hay que decir qué NO se sigue**: `λ_k^{baja}` no es `λ_k` por un factor simple. El intento
ingenuo (`λ_k` × P(la perturbación pega en un vértice fuera de target) × P(los `k` entrantes
caen on-target)) da el orden correcto a `m = 512` pero **falla a `m = 40`** (predice atascado
donde se mide `77 %`). No lo escribo como fórmula porque no pasa su propio control.

## 6. Para un host C-Ramsey (no `gnp`): dónde aterriza

La fórmula de §2 usa que las entradas son `Bin(k,½)` independientes, que es `gnp`. Para un host
adversarial, §1 dice qué la reemplaza: **cuántas maneras hay de escribir el objetivo como suma
de `k` vectores de patrón del host**, o sea una propiedad del **perfil de clases de patrón de
orden `y−k`**. Y la disponibilidad sólo puede fallar si esos vectores están **confinados** (a un
sublático, a pocas clases), que es exactamente la degeneración que los **Lemas 9/10/11** ya
caracterizan y que cuesta `hom ≥ ⌈m/2⌉` o `⌈m/3⌉`.

⟹ **consolidación, no un abierto nuevo**: la disponibilidad, los arcos de `(P-2)` y `(P-3)`
cuantitativo son **la misma familia** —esparcimiento cuantitativo de clases de patrón de orden
`w`— con `w = y−k`, `w` = orden del arco, y `w` = el de los lemas. Todo R1 se apoya hoy en una
sola familia de enunciados abiertos, en vez de tres cosas sin relación.

## 7. Código

```
codigo/c4_atascados.py       ★ el endgame: caracteriza las trampas y pregunta si un
                               (k+1)-swap las desbloquea  (K-2 = 33 %)
codigo/resultados_R1/c4_banda/c4b_atasc_m512.log · c4b_desbloq_m512.log
codigo/c4_kswaps_enumerados.py  el enumerador completo (k ≤ 4) y el potencial φ
codigo/resultados_R1/c4_banda/  las corridas de C4 en la banda
```
