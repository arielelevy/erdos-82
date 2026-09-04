# GATE B de `codigo/iteracion_mw_producto.jl` — verificación adversarial por fuerza bruta

> **Qué es esto (04/09).** Segundo gate de `documentos/iteracion_MW_2026-09-03.md`, pedido sobre
> el código y la numérica. El punto 1 se verificó **por fuerza bruta pura** (no por el DP ni por
> su port en Python): `2^27` configuraciones etiquetadas a `k = 6`, rebanada `(3,0,1)`.
> Script: `codigo/gate_iteracion_mw_b.py` (+ `codigo/gate_iteracion_mw_b_fit.py` para los ajustes).
> Logs: `codigo/resultados_funsearch/iteracion_mw/gateB_*.log`.
>
> **Resultado en una línea.** El DP **calcula lo que la nota dice** (0 fallas, coincidencia a
> todos los dígitos impresos, incluida la invariancia de escala). Los hallazgos son de
> **enunciado y de alcance**, no de aritmética: **2 BLOQUEANTES** — el `+2` aplicado al
> modelo `--noab`, y sobre todo el punto 5, que **decide**: a `k = 22` (sin anclas) el nodo
> `d = 3` de la torre **ya superó al tope** (`0,834909` contra `0,834886`, medido, no
> extrapolado), o sea que la premisa de §5.3 «torre dominada por el tope» es falsa como enunciado
> asintótico — **4 GRAVES** y **9 MENORES**.

**⚠ Alcance temporal.** El `.jl` y la nota se estuvieron editando **durante** este gate. Todo lo
de abajo se verificó contra `codigo/iteracion_mw_producto.jl` con `md5 = 0322ecab708009551ed9425d52eb582f`
(533 líneas, 04/09 12:19) y contra la nota de 314 líneas (04/09 12:17). Al cerrar, el `.jl` ya
tenía `md5 = 45ee65862af2d21b58806f57c2b7048c`. Los números de línea citados son los del snapshot;
verificar antes de aplicar los arreglos.

---

## 1. Punto 1 — fuerza bruta independiente: **0 fallas**

`k = 6`, rebanada central `(q,p_a,p_b) = (3,0,1)` (`α=3, β=2, nlow=3`), `p = ½`. Enumeración
exhaustiva en numpy de las `2^{15+12} = 2^27` configuraciones etiquetadas, partidas como
(los `2^{20}` tipos de nivel 5) × (los `2^7` patrones sobre `S_T = T∪{a,b}`). El predicado se
escribió desde `compat_slice` de `gate_lema_agregado_g2.py`, no desde el `.jl`.

| cantidad | fuerza bruta (independiente) | `julia iteracion_mw_producto.jl 6 3 0 1 --sinfamilia` |
|---|---|---|
| `#` cores compatibles (entero) | **146 340** | — |
| `P(compat)` | `1,090317964554e−03` | `1,0903e−03` ✔ |
| `A_{k−1}` (fracción tipo-admisible) | `5,572319e−02` (58 430 / 2²⁰) | `5,572e−02` ✔ |
| `⟨μ(Π*_T)⟩` | `1,956668235495e−02` | `1,9567e−02` ✔ |
| `θ` (fracción libre, `base_u = q`) | `0,430737634777` | `0,4307` ✔ |
| `A_{k−2}` | `4,051514e−01` (6 638 / 2¹⁴) | `4,052e−01` ✔ |
| `⟨M⟩_{k−2}` | `2,691137320164e−03` | `2,6911e−03` ✔ |
| `⟨M2⟩_{k−2}` | `7,687436776479e−05` | `7,6874e−05` ✔ |
| `R_{k−2}`, `log₂` | `10,614752`, `3,407999` | `3,408` ✔ |
| `x_{k−2}/k` | `0,784000` | `0,7840` ✔ |

Control interno: `⟨μ⟩ = (146340/2⁷)/58430` reproduce el promedio dígito por dígito, o sea que la
identidad `Σ_T |Π*_T| = #cores` cierra en enteros. Y el `JULIA_REF` que dejó el agente del test en
hosts (`test_iteracion_host.py` línea 60, `(6,3,0,1): (1.0903e-03, 1.9567e-02)`) coincide: **tres
caminos independientes dan el mismo número**.

Verificados de paso, contra la tabla del `.jl`, los seis niveles: `A_ℓ = 1, 1, 1, 0,8672, 0,4052,
0,05572` y `⟨M⟩_ℓ = 1,0903e−3, 1,0903e−3, 1,0903e−3, 1,2573e−3, 2,6911e−3, 1,9567e−2` — **6/6**.
Y con eso la fila `k = 6` de §5.1 de la nota (`θ` 0,431 · `log₂⟨μ⟩/k` −0,946 · `x/k` 1,056 ·
`cierre c < 0,465`) queda **certificada por fuerza bruta**.

## 2. Punto 2 — torre y árbol: **coinciden**, y `R` es invariante de escala

| `d` | `ℓ` | fuerza bruta `log₂R_d` | `x_d/k` | `.jl --arbol --sinfamilia` |
|---|---|---|---|---|
| 0 | 5 | 5,675457 | 1,056288 | `5.675` / `1.0563` ✔ |
| 1 | 4 | 3,407999 | 0,784000 | `3.408` / `0.7840` ✔ |
| 2 | 3 | 2,712948 | 0,642746 | `2.713` / `0.6427` ✔ |

**Invariancia de escala: verificada.** Recalculé `d = 2` con tres normalizaciones de `v_2`
(`b/max b`, `b/Σb`, `b·7,3/max b`): `R = 6,556602108136` **idéntico** a `1e−12`. Es lo esperado:
`a_w` es lineal en `w` y `b_w` cuadrática, luego `R_w = ⟨b_w⟩/⟨a_w⟩²` no cambia bajo `w → λw`.
El soporte tampoco (`{a_{λw} > 0} = {a_w > 0}`), así que ni el conjunto de promediado se mueve.

También verifiqué que el conjunto de promediado de `torre`/`arbol` (`a_w > 0`) coincide con el
tipo-admisible (`M_ℓ > 0`) que usa `correr`: en mi enumeración los `A_ℓ` salen iguales en los
seis niveles.

---

## 3. Hallazgos

### BLOQUEANTE-1 — el `+2` de `x` está aplicado también en `--noab`, donde `|S_T| = ℓ`, y esa fila es la que sostiene la conclusión de §5.2

`x_w := (ℓ + 2 + log₂R_w)/2` es correcto **con anclas**: el `+2` es exactamente `|S_T| = |T|+2`,
y calza con `e(S) ≤ 2^{s}·m^{−1+2η}`, `s = |S|`, de `lema_agregado_Hinf_2026-09-03.md` §2
(línea 43 de esa nota). La aritmética cierra:
`√(ē_ℓ R) = √(4/ε)·2^{(ℓ+2+log₂R)/2}·m^{−1/2+η}`. ✔ **Punto 3 (a): confirmado.**

Pero en el modelo `--noab` **no hay anclas**: `S_T = T`, `|S_T| = ℓ`, y el `+2` sobra. El código
lo suma incondicionalmente en los tres lugares (líneas **230** en `correr`, **319** en `torre`,
**365** en `arbol`; y el comentario de cabecera línea 19 y el de `torre` línea 290).

- **Efecto**: `x/k` inflado en exactamente `1/k` — `+0,050` a `k = 20`, `+0,042` a `k = 24`.
- **Dónde muerde**: la tabla de §5.2 de la nota pone en la misma columna las filas
  `18 (--noab) 0,841 …` y `20 (--noab) 0,836 …` junto a las filas con anclas `k = 10..16`. Con la
  corrección, el tope `--noab` a `k = 18, 20` es `0,786` y `0,786`, no `0,841` y `0,836`.
- **Lo que SÍ sobrevive**: la **brecha** tope − torre es inmune (el `+2` desplaza todos los `d`
  por igual), así que «la brecha se cierra» no depende de esto.
- **Lo que NO sobrevive**: la frase de §5.2 «la brecha se cierra (`0,090` a `k = 16`, `0,027` a
  `k = 20`)` **empalma un número con anclas (`k=16`) con uno sin anclas (`k=20`)**. Son modelos
  distintos con exponente de masa distinto: mi ajuste da `κ_ab ≈ 0,59` y `κ_noab ≈ 0,49`
  (GRAVE-5 (a) abajo). El `--noab` no es «el mismo modelo a `k` más grande».

**Arreglo**: `x = (l + (M.ab ? 2 : 0) + log2(R)) / 2` en las tres líneas (y pasar `M` a `torre`
y `arbol`, que ya lo reciben). Y en la nota: separar las dos series en dos tablas, o poner el
`x` corregido y decir explícitamente que el `--noab` es otro modelo.

### GRAVE-2 — `arbol` **no** recorre el árbol `𝒲` de §1: le faltan las semillas `1_{𝒯*_ℓ}`

§1 de la nota define `𝒲 :=` los pesos generados desde `1_compat` **«y desde `1_{𝒯*_ℓ}` en cada
nivel»** por composiciones de `a` y `b`; y la prueba del Teorema C usa los **tres** términos
`a_w`, `1`, `b_w` del paso, o sea necesita el nodo `1` en cada nivel. `arbol` (línea **378**)
siembra **sólo** `rec(v0, k, "")` con `v0 = 1_compat`: el árbol recorrido es el binario de
`2^k − 1` nodos desde una única semilla. Los «255 nodos» (`k=8`) y «1023 nodos» (`k=10`) que la
nota cita como **árbol completo** son exactamente `2^k − 1`: es un **subárbol**.

**Medido**: enumeré `𝒲` **entero** a `k = 6` (rebanada `(3,0,1)`) — las 6 semillas, 120 nodos
(`Σ_{s=1}^{6}(2^s−1)`), en `gate_iteracion_mw_b.py --arbol`. Los máximos por nivel son
**idénticos** a los del `.jl` (`1,0563 / 0,7840 / 0,6427 / 0,5015 / 0,3642 / 0,2181`) y el máximo
global sigue siendo el tope. O sea: **la omisión no muerde a `k = 6`**, pero la etiqueta «árbol
completo» y el conteo de nodos son incorrectos, y a `k ≥ 8` nadie lo midió.

**Arreglo**: seed adicional por nivel, `rec(indicador(M_ℓ>0), ℓ, "1@ℓ")` para `ℓ = k−1 … 1`.
Costo: ×2 nodos.

### GRAVE-3 — el barrido de rebanadas es de **un solo `q`**, y las rebanadas de `q` extremo son materialmente peores

`main` (línea **527**) barre `q ∈ {q_c−1, q_c, q_c+1}` con `q_c = (k+1)÷2`. Por la condición de
paridad (`(k−1)(q+1)` par) en general **sobrevive un solo `q`** — a `k = 10` y `k = 12` los logs
del repo tienen exactamente un `q`. Entonces «todas las rebanadas» de §5.2 (`k = 6..14`) significa
«las 4 combinaciones `(p_a,p_b)` de un `q`».

Corrí el resto (`gateB_arbol_rebanadas_k8_k10.log`, `gateB_arbol_rebanadas_k10.log`):

| `k` | rebanada | `x_top/k` | cierre `c <` |
|---|---|---|---|
| 8 | (3,0,1) *central* | 1,0052 | 0,4974 |
| 8 | (5,0,0) | 1,0311 | 0,4849 |
| 8 | **(7,0,0)** | **1,1250** | **0,4444** |
| 10 | (5,0,1) *central* | 0,9635 | 0,5189 |
| 10 | (3,1,1) | 1,0096 | 0,4952 |
| 10 | **(7,0,0)** | **1,0099** | **0,4951** |

La rebanada `q = 7` a `k = 8` está `12 %` por encima de la central. No cambia ninguna conclusión
asintótica (son todas `k` chicos), pero **el cuantificador del enunciado es sobre todas las
rebanadas** y la evidencia no lo cubre.

### GRAVE-4 — «el peor camino del árbol es la torre `a, ab, abb, …`» es **falso** fuera de la rebanada central

Punto 4 del encargo. Corrí `--arbol --sinfamilia` sobre las 12 rebanadas de `k = 8` y las 16 de
`k = 10`. Resultado: **el máximo global es el tope en 28/28** (eso sí se sostiene), pero el
**camino máximo por nivel** se desvía de la torre en **casi todas** las rebanadas no centrales:

| `k` | rebanada | primer nivel donde el camino ≠ torre | camino | `x/k` ahí |
|---|---|---|---|---|
| 8 | (3,0,1)/(1,0) | ℓ=1 | `aaabbb` | 0,3097 |
| 8 | (3,1,1) | ℓ=2 | `aabbb` | 0,4759 |
| 8 | (5,0,0) | ℓ=2 | `aabbb` | 0,3760 |
| 8 | **(7,0,0)** | **ℓ=5** | **`aa`** | **0,7421** |
| 8 | (7,0,1)/(1,0) | ℓ=2 | `aabbb` | 0,5126 |
| 10 | (3,0,0) | ℓ=3 | `aabbbb` | 0,4673 |
| 10 | **(3,1,1)** | **ℓ=5** | **`aabb`** | **0,6747** |
| 10 | (7,0,0) | ℓ=4 | `aabbb` | 0,5518 |
| 10 | (7,1,1) | ℓ=2 | `ababbbb` | 0,3248 |
| 10 | (5,0,1)/(1,0) *central* | — (torre pura hasta ℓ=1) | | |

El paréntesis de §5.2 —«a `ℓ ≤ 4` aparece `aabbb…`, un `a` más, con `x` ya `≤ 0,44`»— vale para
la rebanada `(5,0,1)` de `k = 10` y para nadie más: a `k = 8`, `q = 7` la desviación arranca en
`ℓ = 5` con `x/k = 0,7421`, y el camino ganador ahí es `aa`, que es la **cadena de primer
momento**, no la torre. **Arreglo de la nota**: acotar la afirmación a la rebanada corrida, o
correr el árbol en todas.

### BLOQUEANTE-2 — punto 5: la torre **alcanza y pasa** al tope, MEDIDO, a `k = 22`

`codigo/resultados_funsearch/iteracion_mw/torre_noab_k22.log` (`k = 22`, `q = 11`, `--noab`):

```
      l   d   log₂R_d    x_d/k
     21   0   13,735    0,834886     ← tope
     20   1   12,162    0,776364
     19   2   15,083    0,820114
     18   3   16,736    0,834909     ← el nodo d = 3 SUPERA al tope
     17   4   17,162    0,821909
```

No es una extrapolación: **es la medición**. En el modelo sin anclas el peor nodo del árbol deja
de ser el tope entre `k = 20` y `k = 22`. La serie de la brecha `tope − max_{d≥1}` lo venía
diciendo: `0,1059 (k=12) · 0,0918 (14) · 0,0665 (16) · 0,0467 (18) · 0,0270 (20) · −0,00002 (22)`
— el ajuste `a+b/k` predecía el cruce en `k ≈ 28` y llegó antes. (El `+2` de BLOQUEANTE-1 se
cancela en la comparación tope-vs-torre, así que el cruce es real con o sin la corrección.)

⟹ **la premisa de §5.3 («`x_top/k → 0,7925`, torre dominada por el tope») es falsa como
enunciado asintótico**, y con ella los tres números de esa cuenta. Lo que sobrevive es que
**la vara no se toca** (§(d) abajo): el Teorema B sólo consume la cadena de la paridad, que sí
está dominada por el tope. Lo que queda tocado es el **Teorema C**, cuya hipótesis cuantifica
sobre todo `𝒲`, y con él la etiqueta «PROBADO módulo §6.1» del Teorema C.

⚠ Alcance: medido en el modelo `--noab`. Con anclas la brecha a `k = 16` es `0,0896` y su
`brecha·k` recién empieza a caer (`1,66 → 1,53 → 1,43` en `k = 14,15,16`), igual que la del
`--noab` seis pasos antes del cruce (`1,06` a `k=16`, `0` a `k=22`). Ver §7, ítem 2.

### GRAVE-5 — punto 5, con anclas: los datos **no** muestran saturación de la torre por debajo del tope

Corrí la serie que faltaba y armé el ajuste (`gate_iteracion_mw_b_fit.py`, logs
`gateB_torre_serie_ab.log` / `gateB_torre_serie_noab.log`). Datos (rebanada `(q_c,0,1)`, con anclas):

| `k` | 6 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|
| tope `d=0` | 1,0563 | 0,9814 | 0,9635 | 0,9517 | 0,9426 | 0,9303 | 0,9214 | 0,9147 | 0,9099 |
| `d=1` | 0,7840 | 0,7972 | 0,7977 | 0,8003 | 0,8040 | 0,8023 | 0,8023 | 0,8034 | 0,8050 |
| `d=2` | 0,6427 | 0,7370 | 0,7527 | 0,7706 | 0,7846 | 0,7943 | 0,8039 | 0,8127 | 0,8203 |
| `d=3` | 0,5015 | 0,6546 | 0,6846 | 0,7180 | 0,7518 | 0,7639 | 0,7803 | 0,7990 | 0,8182 |
| `d=4` | 0,3642 | 0,5446 | 0,5975 | 0,6351 | 0,6884 | 0,7066 | 0,7335 | 0,7587 | 0,7847 |
| brecha tope − max torre | 0,2723 | 0,1842 | 0,1658 | 0,1514 | 0,1386 | 0,1280 | 0,1175 | 0,1020 | 0,0896 |

**(a) El tope sí converge a `0,7925` — eso queda CONFIRMADO.** El ajuste ingenuo `a + b/k` sobre
`x_top/k` da `a = 0,8220` (LOO `[0,8168, 0,8228]`, rms `0,0015`) y el `a + b·log₂k/k` da `0,7020`
— o sea que **ninguno de los dos ajustes de dos parámetros sirve para citar un número**. Con la
forma que la teoría pide (`⟨μ⟩ ≍ k^{−C}·2^{−κk}` ⟹ `log₂⟨μ⟩ = −κk − C log₂k + c₀`):

```
 ab central, k = 6..16 :  κ = 0,5937   C = 0,317   rms = 0,0332
 ab central, k ≥ 10    :  κ = 0,5922   C = 0,368   rms = 0,0292
 forzando κ := log₂(3/2) = 0,58496 :  C = 0,379    rms = 0,0334   (indistinguible)
```
⟹ los datos son **plenamente compatibles** con `κ = log₂(3/2)`, y por lo tanto con
`x_top/k → (1+κ)/2 = 0,7925`. **§5.1 de la nota queda respaldada por la medición** (y el «0,62
medido a `k=6,7,8`» es, como dice la nota hermana, el `C log₂k/k`).
⚠ El mismo ajuste con `k ≥ 12` (`n = 5`) explota (`κ = 1,12`): `k` y `log₂k` son colineales en un
rango corto. No citar ajustes de 3 parámetros con menos de 7 puntos.

**(b) Y justo por eso la torre queda POR ENCIMA.** `d = 2` vale **`0,8203` a `k = 16`**, ya
`+0,028` **por encima** de `0,7925`, y sube monótono sin señal de dar vuelta (incrementos
`k=13→16`: `0,0096 / 0,0088 / 0,0076`). `d = 3` está en `0,8182` y sube más rápido. Si el tope
converge a `0,7925` (que es lo que dicen los datos, (a)), entonces **el peor nodo del árbol
asintóticamente NO es el tope**, que es exactamente lo contrario del supuesto con el que §5.3
hace su cuenta («torre dominada por el tope»).

La brecha lo confirma desde el otro lado: `a + b/k` sobre los 9 puntos da `a = −0,0067`
(LOO `[−0,0208, −0,0011]`, `b = 1,699`, rms `0,0047`) — **la brecha extrapola a cero o negativa**,
con cruce en `k ≈ 254`; y el máximo de la torre extrapola a `a = 0,8287`
(LOO `[0,8233, 0,8376]`), otra vez **por encima de `0,7925`**. Con la serie `--noab`
(`k = 12..20`): `a = −0,0868`, `b = 2,392`, cruce en `k ≈ 28`.

**(b-bis) Y no es un artefacto de la rebanada elegida.** Corrí la segunda rebanada factible de
cada `k` (`gateB_torre_serie_ab.log`): a `k = 16`, `(9,0,1)` da tope `0,9102` y `d=2` `0,8209`
(contra `0,9099` / `0,8203` de `(7,0,1)`); a `k = 15`, `(9,0,1)` da `0,9203` / `0,8136` (contra
`0,9147` / `0,8127`); a `k = 13`, `(8,0,1)` da `0,9376` / `0,7968` (contra `0,9303` / `0,7943`);
a `k = 12`, `(7,0,1)` da `0,9434` / `0,7857` (contra `0,9426` / `0,7846`). La dispersión entre
rebanadas es `≤ 0,007` en `d=2` y `≤ 0,008` en el tope: **la tendencia y la brecha no dependen de
la rebanada**.

**(c) Lo que NO se puede decidir con estos `k`.** Para `d` fijo el nodo está en el nivel
`ℓ = k−1−d`, que se mueve con `k`, así que no hay razón para que tenga límite propio; y en efecto
los ajustes a `d` fijo se van por arriba de todo: `a+b/k` da `0,9256` (`d=2`), `0,9978` (`d=3`),
`1,0192` (`d=4`) — **los dos últimos por encima del umbral flojo `1/(2c) = 0,962`**, o sea que la
hipótesis del Teorema C, extrapolada ingenuamente, **se rompe**. El ajuste de 3 parámetros sobre
las mismas series da `0,9393 / 1,1221 / 1,3706`, y restringido a `k ≥ 10` da `0,8971 / 0,9757 /
…`: **el rango de extrapolaciones va de `0,70` a `1,37` con rms indistinguibles (`0,001–0,006`)**.
La nota ya dice esto en su `⚠` de §5.2 y tiene razón; lo que agrega este gate es que la dirección
del sesgo está determinada: **`d = 2` ya cruzó el `0,7925` del tope**, con lo cual la lectura
«todos los nodos convergen al mismo `(1+κ)/2`» exige que `d=2` **baje**, y no hay ni un punto que
lo sugiera.

**(d) La vara, en cambio, no se toca.** La cadena de la paridad (columna `x_l`, peso completo) SÍ
está dominada por el tope en toda la serie: a `k = 16` va `0,9099 → 0,8051 → 0,7454 → …`, monótona.
Como el Teorema B sólo consume esa cadena, el exponente `−0,086 + η` de §5.3 depende **sólo** del
tope, y (a) lo respalda. Lo que queda tocado es el **Teorema C**, cuya hipótesis cuantifica sobre
todo `𝒲`.

**Números si el máximo del árbol es `0,8203`** (el valor medido de `d=2` a `k=16`, que por (b) es
una **cota inferior** del máximo asintótico si la serie es monótona):

```
 error del paso     0,8203·0,52 − 0,5 = −0,0735          (§5.3 dice −0,086)
 cierre o(1)        c < 0,5/0,8203 = 0,6095              (§5.3 dice 0,631)   [sigue sobrando para c = 0,52]
 presupuesto de η   η ≤ 0,5 − c(0,8203+0,0871)
                      T2 (c=0,5224): 0,0260              (§5.3 dice 0,0405)
                      T1 (c=0,5356): 0,0140              (§5.3 dice 0,0289)
```
El `o(1)` cierra igual. **El presupuesto de `η` se corta a la mitad**, y eso sí se propaga al
enunciado de (H∞) que §6.3 quiere fijar.

---

## 4. Hallazgos MENORES

**M-6 — `--validar` no valida lo que su comentario dice.** Línea **25**: «tolerancia 0 en
racionales (enteros)». Línea **493**: `abs(dp - n) < 1e-6 * max(1, n)` — tolerancia **relativa
`1e−6` en Float64**. El DP es de punto flotante de punta a punta; no hay racionales en ningún
lado. Además el `println` de línea 496 anuncia «rebanadas que el DP dice posibles y el exhaustivo
no encontró» y **esa dirección no se chequea**: el bucle sólo recorre las rebanadas halladas por
el exhaustivo. Arreglo: recorrer también las `(q,p_a,p_b)` con `Pcompat > 0` y `conteo` ausente.

**M-7 — `arbol` trunca en silencio.** Línea **333**: `maxnodes::Int = 1 << 14`; línea **347**:
`nodos[] <= maxnodes || return`, sin aviso. A `k ≥ 15` el árbol binario tiene `2^k − 1 > 16384`
nodos y el recorrido es en profundidad (rama `a` primero), así que lo que se descarta son las
ramas `b`-pesadas del final. Hoy no hay ninguna corrida de árbol con `k ≥ 15` citada, pero la
próxima que se haga va a mentir sin decirlo. Arreglo: `@warn` al tocar el tope.

**M-8 — el criterio impreso «NO CIERRA» es el flojo.** Líneas **405** y **409** usan
`x/k > 0.962 = 1/(2c)` con `η = 0`, que es el criterio del `o(1)`. El criterio de la **vara** es
`x/k ≤ (½−η)/c − 0,0871 ≈ 0,870` (§4 de la nota). A `k = 16` el tope vale `0,9099`: falla el
criterio de la vara y el programa no dice nada. Arreglo: imprimir las dos columnas.

**M-9 — código muerto en `transiciones`.** Líneas **84** (`dd <= Lp - 1 || return`) y **88**
(`dd - 1 >= 0 || return`) no se disparan nunca: el déficit máximo `L−1` está forzado a bajar
entero (`j[L] = c[L]`, `stay = 0`), y el déficit `0` está forzado a no bajar (`j[1] = 0`). No es
un bug, pero esconde que el filtro real de la ventana son sólo `dy` y `da/db`.

**M-10 — banderas sin documentar.** La línea **22** (`Uso:`) documenta `--noab` y `--validar`;
`--arbol`, `--sinfamilia` y `--prof=` no aparecen. Con `--sinfamilia` el significado de las
columnas `x_l(j0)` y `maxj` cambia (quedan en `-Inf`) y en los logs eso se lee como si la familia
`M^{(j)}` se hubiera medido y hubiera dado `−Inf`.

**M-11 — `stot` no es la suma de la cadena.** Línea **403**: `sum(2.0^(r.xmaxj - xt))`, con
`xmaxj` el máximo sobre la familia `M^{(j)}`, no el `r.x` de la cadena completa. La cantidad que
el Teorema B necesita (`Σ_ℓ √(ē_ℓ R_ℓ)/√(ē_{k−1}R_{k−1})`) usa `r.x`. Con `--sinfamilia`
coinciden; sin ella, `stot` sobreestima. El `1,57–1,66` de la nota está bien porque las corridas
citadas son `--sinfamilia`, pero la fórmula del código no es la del enunciado.

**M-12 — `log2(1+theta)-1` se imprime al lado de `log₂⟨μ⟩/(k−1)` como si fueran comparables.**
Línea **398**. Es la heurística asintótica `μ ≈ ((1+θ)/2)^{k−1}`, y a los `k` medidos está lejos:
`−0,4832` vs `−1,1351` (`k=6`), `−0,5487` vs `−0,8077` (`k=16`), `−0,5499` vs `−0,6546`
(`k=20`, `--noab`). Converge (es el `C log₂k/k` de §3(a)), pero puesto crudo en la misma línea
invita a leerlo como una verificación cuando es la conclusión que se quiere probar.

**M-13 — la rebanada «central» de §5.2 cambia con `k`.** La fila `k=13` de la tabla es la
rebanada `(6,0,1)` (lo verifiqué: `(6,0,1)` da `0,9303 / 0,8023 / 0,7943 / 0,7639 / 0,7066 /
0,6288`, que es la fila; `(7,0,1)` da `0,9306 / 0,8022 / 0,7949 / 0,7642 / 0,7037 / 0,6244`),
mientras que `k = 15, 16` usan `(7,0,1)`. O sea `q/k` salta entre `0,44` y `0,54` a lo largo de la
columna. **Medido**: la dispersión entre rebanadas de un mismo `k` es chica (`k=13`: `x_2/k ∈
[0,7932, 0,7962]` sobre 4 rebanadas), así que la tendencia de §3(b) es robusta — pero la tabla
debería decir qué rebanada es cada fila.

**M-14 — el slot `[SLOT: corriendo]` de §5.2 hay que cerrarlo ya.** Al abrir este gate,
`prod_k16.log`, `prod_k18.log`, `torre_k18.log`, `torre_noab_k22.log` y `torre_noab_k24.log`
estaban **vacíos** (0 bytes); `torre_noab_k22.log` se llenó mientras corría el gate y **ese dato
es el BLOQUEANTE-2**. Siguen vacíos `prod_k16`, `prod_k18`, `torre_k18` y `torre_noab_k24`. Ojo
con citar un slot como si tuviera dato — y la fila `k = 22` hay que meterla en la tabla.

---

## 5. Lo que este gate NO encontró (y verificó)

- **Aritmética del DP**: nada. `transiciones` pondera correctamente
  (`Π_d C(c_d, j_d)·2^{−ℓ}·¼`), los forzados `j[0]=0` / `j[L−1]=c[L−1]` son las dos condiciones
  de completabilidad de un vértice de déficit `0` y de déficit `k−ℓ+1`, la ventana del vértice
  nuevo (`0 ≤ d_y ≤ k−ℓ`) y la de las anclas (`d_a' ≤ k−ℓ−1`) son las correctas, y la condición
  terminal (`d_a = d_b = 0`, `c[2] = nlow`) es exactamente `compat_slice`. Todo contrastado
  contra `2^27` configuraciones enumeradas.
- **`P_ℓ` es una sub-probabilidad** (se podan los estados localmente inviables) y eso **no**
  sesga los promedios: los podados tienen `M_ℓ = 0` y quedan fuera del condicionamiento igual.
  Verificado: mis `A_ℓ` por conteo directo coinciden 6/6.
- **`R_ℓ` es el del enunciado**: `F_ℓ(1)F_ℓ(M2)/F_ℓ(M)² = ⟨M2⟩/⟨M⟩²` (el factor de conteo cancela
  entre los tres términos). Verificado numéricamente.
- **El conjunto de promediado de `torre`/`arbol`** (`a_w>0`) coincide con el tipo-admisible por
  monotonía; verificado a `k = 6`.
- **El filtro de paridad**: `(k−1)(q+1)` par ⟺ `q(k−3)+k−1` par (difieren en `2q`). La nota y el
  código dicen lo mismo.

## 6. Etiquetas después del gate

```
 DP del modelo producto (aritmética)                 VERIFICADO por fuerza bruta 2^27, 0 fallas
 torre, invariancia de escala                        VERIFICADO (3 normalizaciones, 1e-12)
 x_w = (ℓ+2+log₂R)/2 con anclas                      CORRECTO (|S_T| = ℓ+2, calza con e(S) ≤ 2^s m^{-1+2η})
 x_w en --noab                                       ✘ BLOQUEANTE: debe ser (ℓ+log₂R)/2
 x_top/k → 0,7925  (κ = log₂(3/2))                   RESPALDADO por el ajuste teórico (κ libre = 0,594)
 «el peor nodo del árbol es el tope» (k=22, --noab)   ✘ REFUTADO POR MEDICION: d=3 da 0,834909 vs tope 0,834886
 «el peor nodo del árbol es el tope» (con anclas)     los datos apuntan a lo contrario (d=2 ya en 0,8203 > 0,7925)
 «el peor camino por nivel es la torre»               ✘ sólo en la rebanada central
 «árbol completo, 255 / 1023 nodos»                   ✘ es un subárbol: faltan las semillas 1_{𝒯*_ℓ}
 «todas las rebanadas»                                ✘ es un solo q (las 4 combinaciones (p_a,p_b))
 §5.3 (cierre o(1), c < 0,631, η ≤ 0,0405)            ✘ su premisa está refutada; con el máximo medido
                                                      con anclas (0,8203): c < 0,6095 y η ≤ 0,0260 (T2)
 Teorema C «PROBADO módulo §6.1»                      la hipótesis cuantifica sobre W entero y el nodo que
                                                      la satura ya no es el tope ⟹ §6.1 hay que enunciarlo
                                                      sobre la TORRE, no sobre la masa admisible
 Teorema B / la vara (exponente −0,086+η)             NO SE TOCA: sólo consume la cadena puro-a, que sí está
                                                      dominada por el tope (medido, k ≤ 16)
```

## 7. Qué habría que correr

0. **`k = 24` sin anclas quedó LANZADO al cerrar este gate** →
   `codigo/resultados_funsearch/iteracion_mw/gateB_torre_noab_k24.log` (el programa imprime todo
   al final, así que el log queda en 0 bytes hasta que termina; arrancó 13:27 del 04/09).
   Es el número que distingue **cruce** de **tangencia** en `k = 22`: si a `k = 24` el `d = 3`
   se despega del tope, §5.3 se reescribe; si quedan pegados, los dos convergen al mismo
   `(1+κ)/2` y el cierre sigue siendo el del tope (recalculado).
1. **`--noab` a `k = 26` (y `torre_noab_k24.log` del repo sigue vacío)**: con `k = 22` ya cruzado,
   estos dos puntos dicen si la torre se despega del tope o si se quedan pegados en el mismo
   `(1+κ)/2`. Es lo que decide si §5.3 se recalcula o se reescribe. Lo más barato y lo más caro
   en consecuencias.
2. `d = 2, 3` **con anclas** a `k = 17, 18` — para ver el cruce en el modelo de verdad. La brecha
   con anclas a `k=16` es `0,0896` y su `brecha·k` recién arrancó a caer.
3. El árbol con las semillas `1_{𝒯*_ℓ}` a `k = 8, 10, 12` — para saber si el máximo global sigue
   siendo el tope cuando `𝒲` está entero (a `k=6` sí lo es, medido acá).
4. `--noab` con el `+2` corregido, y **no** mezclarlo con la serie con anclas.
5. Una rebanada de `q` extremo (`q ≈ k−1`) a `k = 12, 14` para ver si su `x_top/k` converge al
   mismo `(1+κ)/2` o se queda arriba.

---

*Artefactos: `codigo/gate_iteracion_mw_b.py` (fuerza bruta + árbol `𝒲` completo a `k=6`),
`codigo/gate_iteracion_mw_b_fit.py` (ajustes),
`codigo/resultados_funsearch/iteracion_mw/gateB_bruta_k6.log`, `gateB_bruta_k6.json`,
`gateB_jl_k6_301.log`, `gateB_arbol_rebanadas_k8_k10.log`, `gateB_arbol_rebanadas_k10.log`,
`gateB_torre_serie_ab.log`, `gateB_torre_serie_noab.log`, `gateB_k13_rebanadas.log`.*
