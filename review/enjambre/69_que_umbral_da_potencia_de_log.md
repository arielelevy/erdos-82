# Encargo 69 · ¿Qué umbral haría falta para `(log n)^{1+c}`?

24/12/2026. Autor: frente 69 (`claude-opus-5-6`), un agente, sin subagentes; una sesión cortada y retomada. **Sin gate.**
Fuente: `~/howe82` (existe; sólo lectura). `PartNNN:línea` es relativo a `Conjectures/Erdos/P82/`. `L = log n`.

## Respuesta corta

1. **La respuesta esperada se confirma, y es exacta** (PROBADO, §1): `F(n) ≥ L^{1+c}` para `n` grande equivale a
   `N(C) ≤ exp(C^{1/c})` para `C` grande.
2. **No alcanza con que los parámetros sean polinomiales en `C`** (PROBADO, §2). Las escalas del Lean ganan potencias
   de `log L`, no de `L`. Con `A = L^c`, el predicado `numeric A L` es falso para todo `L` grande, para cualquier `ξ`,
   `δ` y `η`. Con las escalas escritas, el umbral es al menos `exp₂(κ·C^{1/16})`.
3. **Hacen falta tres cosas:** (a) constantes polinomiales en `C`; (b) escalas con `L^ε` donde hoy hay `(log L)^p`;
   (c) `A` y `H` por debajo de potencias muy chicas de `L`. Listas con línea en §3 y §4.
4. **Hoy son exponenciales o peores en el Lean de Howe:** `1/ξ`, `m`, `1/δ`, `g`, `e^T`, `1/η`, `1/ρ_env`, las escalas
   `d_q`, la escala binaria `b` y `divisor`. Los recortes 02, 03 y 40 vuelven polinomiales los siete primeros.
   **Los tres últimos siguen**: `log max d_q ≥ κ·C³·log⁴C` (PROBADO, §4).
5. **Aun con (a) y (b), la rama directa escrita obliga a `c ≤ 1/1279`** (PROBADO sobre los campos leídos, §5).

## 1. La conversión. PROBADO

Sea `C₀ ≥ 1` y sea `N(C)` tal que `F(n) ≥ C·log n` para todo `n ≥ N(C)`, `C ≥ C₀`. Sean `c > 0` y `K ≥ 1`.

- **(Ida)** Si `N(C) ≤ exp(K·C^{1/c})` para todo `C ≥ C₀`, entonces `F(n) ≥ K^{−c}·L^{1+c}` para todo `n` con
  `L ≥ K·C₀^{1/c}`. *Prueba.* Se toma `C = (L/K)^c ≥ C₀`. Entonces `K·C^{1/c} = L`, o sea `n ≥ N(C)`, y
  `F(n) ≥ C·L`. ∎ Con `K = 1` es el enunciado del encargo.
- **(Vuelta)** Si `F(n) ≥ L^{1+c}` para todo `n ≥ n₀`, sirve `N(C) = max(n₀, ⌈exp(C^{1/c})⌉)`. *Prueba.*
  `L ≥ C^{1/c}` da `L^{1+c} = L^c·L ≥ C·L`. ∎

Precisiones:
- `C` se elige después de `n`. Por eso hace falta la cota de `N(C)` para **todo** `C ≥ C₀`, con `C₀`, `K` y `c` fijos.
- Si `N(C) ≤ exp(P(C))` con `P` polinomial de grado `D`, sale cualquier `c < 1/D`, y `c = 1/D` con pérdida `K^{−c}`.
- Un solo nivel más lo arruina: `N(C) ≤ exp₂(K·C^a)` da sólo `F(n) ≥ L·((log L)/K)^{1/a}`, que es `L^{1+o(1)}`.
- Para `F(n) ≥ n^c` el umbral es `n^c ≥ C·log n`, o sea `N(C) = (C·log C)^{1/c}` salvo constante: polinomial en `C`.

**Criterio para leer el Lean.** Un filtro `∀ᶠ L` es compatible con `C = L^c` si su condición vale para `L ≥ C^{1/c}`:

| Condición del filtro | ¿Compatible con `C = L^c`? |
|---|---|
| `L ≥ P(C)`, `P` de grado `D` | sí, si `c·D < 1` |
| `L^ε ≥ P(C)` | sí, si `c·D < ε` |
| `(log L)^p ≥ P(C)`, con `P(C) ≥ C^a` y `a > 0` | **no**, para ningún `c > 0`: `L^{ca} > (log L)^p` para `L` grande |
| `L ≥ exp(C^a)` | **no**, para ningún `c > 0` |

La tercera fila es la que la respuesta esperada no muestra: un parámetro polinomial adentro de `log L ≥ ·` cuesta `exp₂`.

## 2. Las escalas polilogarítmicas bloquean toda potencia. PROBADO

**Enunciado.** Sean `A ≥ 1` y `L` con `log(AL) ≥ 2`, `raw L 24 ≥ 2` y `AL ≥ 2`. Si vale `numeric A L`
(Part003:1327), entonces

> `A² ≤ 8·(log(A·L))^{80}/(log L)^{48}`.

*Prueba.* `numeric` pide, para todo `k` con `|k − AL| ≤ tol A L` y todos los `α, β, H, η, ε, σ` admisibles (sirven todos
iguales a 0), que `k·(1 + tol A L) ≤ (senders L)²`. Como `tol A L = AL/(log(AL))^{80}` (Part003:619), hay que ver que
existe tal `k` natural.
- Si `tol ≥ 1`, se toma `k = ⌈AL⌉`. Entonces `k ≥ AL` y `A²L²/(log(AL))^{80} ≤ (senders L)²`.
- `senders L ≤ 2·raw L 24 = 2L/(log L)^{24}` (Part003:622 y `senders_high`). Sale la cota con 4 en lugar de 8.
- Si `tol < 1`, entonces `AL < (log(AL))^{80}`: `AL` está acotado por una constante absoluta. Ese caso se excluye
  tomando `L ≥ L₀`, con `L₀` absoluta. ∎ (La cota se usa sólo para `L ≥ L₀`.)

**Consecuencias, para `L ≥ L₀`.**
- Si `A ≤ L`, entonces `A ≤ 2^{41,5}·(log L)^{16}`.
- Para todo `c ∈ (0,1]` existe `L₁(c)` tal que `numeric (L^c) L` es falso para todo `L ≥ L₁(c)`.
- `numeric A L` es un campo de `Envelope` (`num`, Part013:12; `realize` lo usa como `z.env.num`,
  Part014:1570). Por eso **no hay `Parameters`** (Part014:1504) con `A = L^c`, cualquiera sea `ξ`.
- `exclude` toma `A = 4(C+1)` (Part001:1378). Con las escalas escritas, el umbral que da **esta prueba** de
  `SampleConstruction` cumple `log N ≥ exp(κ·C^{1/16})`, con `κ` absoluta (el enunciado podría valer antes). Hacer polinomial `1/ξ` no puede dar más que `L·(log L)^{16}` por esta vía.

**Alcance.** Es una obstrucción de las escalas escritas, no de `HasSample` ni de `F(n)`. Con `senders = L^{1−ε}` y
`tol = A·L^{1−ε'}`, la misma condición es `A² ≤ L^{ε'−2ε}`, que admite `A = L^c`.

## 3. Lista A: filtros con `log L`, que hay que pasar a potencias de `L`

En todos, el lado derecho es polinomial en `C` **aun con todos los recortes**. Leí cada línea en esta sesión.

| Filtro | Línea | Condición escrita | Qué tendría que ser |
|---|---|---|---|
| `count_tolerance` | Part003:1028 | `4A² ≤ (log L)^{32}` | `A² ≲ L^{ε'−2ε}` |
| `budget_strict` | Part003:1093 | además `(log L)^8 ≥ 512A/c²` | ancho `L^{1−ε}` |
| `tilt_window`, con `η` y con `ρ_env` | Part008:1032; Part013:21 | `(log L)^{56} ≥ 6A/η` (el filtro pide `log L ≥ max(·,1)`, Part003:994) | `L^ε ≥ 6A/η` |
| `sender_log_small`, en `pattern_uniform` | Part008:945, 1339 | `(log L)^{23} ≥ 400(u+1)/δ` | `L^ε ≥ (u+1)·log L/δ` |
| `many_regular` | Part008:1947 | `(log L)^2 ≥ 2C'`, con `C' ≍ A + spaceRate D` | corte `L^{ε}` en lugar de `(log L)^{27}` |
| `prior_density`, tres llamadas | Part013:235 | `(log L)^4 ≥ 8·2^{d+1}·a/δ` | banco de `≤ L^{1−ε}` vértices |
| `countWords_le` | Part012:1646 | `(log L)^8 ≥ 64/ξ` | ancho `L^{1−ε}` |
| `ratio_lean` | Part012:1665 | `log L ≥ 32/ξ` | densidad `exp(−L^{1−ε})` en lugar de `exp(−L/log L)` (Part000:555, 1378) |

Las escalas que fijan esos exponentes:
- `senders`: 24 (Part003:622); `width`: 8 (Part003:635); `tol`: 80 (Part003:619).
- `cutoff`: 325 (Part008:881); banco: 4 (Part014:704–708).
- Bloques ordinarios: `(log L)^{83}` (Part012:1147), y `M = 1100`, `B = 83` (Part001:1369–1382).

**No molestan**, porque ya son `L ≥ P(·)` salvo logaritmos. Son compatibles si sus constantes son polinomiales:
- `gap_window` (Part009:1775) y `sender_range` (Part008:1187).
- `arc_loss_small` (Part008:1964) y `prior_scalar_pow` (Part013:215).
- El error `exp(−(log L)^M)` con `M > 1`: es menor que toda potencia `L^{−a}`.

**`eventually_poly` (Part009:1175) es exponencial por escritura, y se arregla.** Pide `L ≥ e(2A+1)^u + 1` con
`u ≥ 12A/ξ' + 2` (Part009:1125, 1193): exponencial en `C` aunque `u` sea polinomial.
- *Reemplazo (PROBADO en papel):* si `L ≥ 2` y `2AL + 1 ≤ L²`, entonces `e·(2AL+1)^u + 1 ≤ L^{2u+2}` para todo `u`.
  *Prueba.* El lado izquierdo es `≤ e·L^{2u} + 1 ≤ (e+1)·L^{2u} ≤ L²·L^{2u}`, porque `e + 1 < 4 ≤ L²`. ∎
- El campo `poly` (Part009:1130) pasaría de `u+1` a `2u+2`. Los consumidores reciben ese exponente como natural
  (`pattern_uniform`, Part008:1339). **No lo compilé.**

## 4. Lista B: parámetros que tienen que ser polinomiales en `C`

«Hoy» es el Lean de Howe. «Con recortes» es 02 + 03 + 40 (`_gate40/Todo40.lean`). Que esos archivos compilan lo tomo de 40.
Las alturas de «hoy» son las de `L_contraste.md` y del informe 16; las líneas de elección las leí.

| Parámetro | Línea de elección | Hoy | Con recortes |
|---|---|---|---|
| `K`, `1/σ`, `1/ρ` | Part001:1214, 1286–1304 | polinomial: `C log C`, `C² log C` | igual |
| `A` | `4(C+1)`: Part001:1378 y Part014:1149 | polinomial | igual |
| `1/ξ` | Part014:1930, Part015:1539 | `exp₃` | polinomial (`xi_inv_le`, `Todo40`:984) |
| `1/l` | `capRate`, Part014:1501 | `exp₃` | polinomial |
| `m`, `g = 2^{j+1}` | Part008:417, Part013:397 | `exp₄` | polinomial (`fastDepth_pow`, `Todo40`:148) |
| `1/δ = 100(m+1)/ξ'` | Part009:1134 | `exp₄` | polinomial |
| `1/α` | Part009:1145 | `exp₄` | polinomial |
| `e^T`, `T = 2δ/α` | Part009:1799–1800 | `exp₅` | polinomial, sólo con 02 |
| `1/η`, `1/σ_w`, `1/ρ_env` | Part009:1801–1802; Part012:912–925 | `exp₅` | polinomial |
| `u ≍ A/ξ'` | Part009:1193 | `exp₃` | polinomial |
| **`d_q`**, primos `3 ≤ q ≤ Q` | Part034:116; Part035:1733 | `exp₁` | **`exp₁`** |
| **`b`**, escala binaria | Part035:1795 (`hdom`), Part034:590 (`hmax`) | `exp₁` | **`exp₁`** |
| **`divisor = ∏(2d_q)!`** | Part034:481, Part035:1775 | `exp₂` | **`exp₂`** |

### Las tres últimas filas: cota inferior de `d_q`. PROBADO

El gate 34 dejó sin decidir `log d_q ≍ q³·log C` por falta de una línea citada. La mitad inferior sale así:

1. `eventual_fixed_test` filtra por `d^{−α/2} ≤ σ` (Part034:113–116). `prefix_packet` usa lo mismo, con `τ = σ`
   (Part033:577). Entonces `log d_q ≥ (2/α_q)·log(1/σ)`.
2. `α = −log(1−eps)/log 2` (Part033:250), con `eps = 1/(100·M)` y `M = 100(C_q+1)` (Part005:600–608), y
   `C_q = 64q³` (Part034:220). Como `−log(1−x) ≤ 2x` para `0 ≤ x ≤ ½`,
   **`2/α_q ≥ log 2·10⁴·(64q³+1)`**. Para `q = 3` ya es `1,2·10⁷`.
3. `Q = 2·radius(A,d₁)+1` (Part035:1754), con `radius ≥ 2(A+4)·log(2d₁+1)` (Part033:434–438). `ScaleOK.small`
   (Part034:699) pide `radius ≤ (β/100)·priority(d₁)`, con `β = ρ/10` y `priority(d₁) ≤ √(2d₁)`. De ahí
   `log d₁ ≥ 2·log(1/ρ) ≥ κ·log C`, y `Q ≥ κ·C·log C`.
4. Por el postulado de Bertrand hay un primo en `(Q/2, Q]`. Con 1 y 2, **`log max d_q ≥ κ·C³·log⁴C`**. ∎

`κ > 0` es absoluta y puede cambiar de línea a línea. Vale para todo `d` que pase **el filtro escrito**, no para el
menor `d` que cumpla la conclusión del lema. No probé acá la cota superior.

**Consecuencia. PROBADO, con el filtro escrito.** Como `b ≥ max d_q` y `H = (4b+2s)·D·b⁵ ≥ b⁶` (Part029:342–345), y
`Scheduled` obliga a `H ≤ k^{1/512}` (§5), vale `L ≥ exp(κ·C³·log⁴C)`. **La rama directa pide `n ≥ exp₂(κ·C³·log⁴C)`
aun sin el factorial.** Con el factorial, `H ≥ divisor ≥ (2·max d_q)!` y sube a `exp₃`.

**Qué habría que cambiar:**
- Que `α_q` no dependa de `q` (una constante de tipo Marton uniforme en el módulo), para que `d_q ≤ C^{O(1)}`.
- Que `divisor` no sea un producto sobre los tipos. Con `d_q` polinomial, `∏(2d_q)!` sigue siendo exponencial en `C`,
  y la cota del borrado exacto de 04 §5 también lo es: multiplica `≍ Q/log Q` factores.
- Las dos cosas son **ABIERTAS**. No busqué en la literatura.

## 5. Techo de `c` en la rama directa escrita. PROBADO sobre los campos leídos

Supongamos que todo lo anterior está arreglado. Sean `Choices` y `Scheduled` (Part029:622–640, 820–828) con
`θ = ρ/100`, `k = ⌈A·L⌉`, `0 < τ ≤ 1` y `w ≥ 0`.

- `margin : 100 ≤ θH` da `H ≥ 10⁴/ρ`.
- `charge : 4k ≤ J·L/(4096·τ^{−1}·H·(w+1))` da `J ≥ 2^{14}·A·H/τ`.
- `rows` da `R ≥ 1`; `correction_size` da `E ≥ H·R·J`; `tags` da `Q_tag ≥ H`.
- `bank_size` da `f ≥ 400·E·Q_tag·R·J ≥ 400·H²·J²`.
- `bank_small : 3f ≤ k^{1/128}` da entonces

> `1200·2^{28}·A²·H⁴/τ² ≤ k^{1/128}`; en particular `H ≤ k^{1/512}`.

`Rich.scales` (Part001:1286–1304) da `1/ρ ≥ κ·C²·log C`, y `A ≥ 4C`. Queda `κ·C^{10} ≤ (A·L)^{1/128}`. Con `A ≍ C`
(`A = 4(2C+1)`), resulta `C^{10 − 1/128} ≤ κ'·L^{1/128}`:

> **`C ≤ κ''·L^{1/1279}`**, o sea `c ≤ 1/1279` con los exponentes y la elección de `ρ` escritos.

- Es más restrictivo que `1/63` (05, T5) y que `1/600` (05, D1). Es una condición necesaria: no dice que `1/1279` se alcance.
- Los exponentes `1/128` y la elección `ρ ≍ C^{−2}` son de la escritura. No probé que no se puedan mejorar.
- Aun con `ρ ≍ 1/C`, el orden que 05 (R2, sin gate) da como mínimo para ese argumento, quedaría `c ≤ 1/767`.

**Acople con la lista A.** Para tener `L^{ε'}` bloques ordinarios hay que pedir `τ = L^{−ε}` en `SplitLemma`, que hoy
sólo admite `τ` constante o `(log L)^{−b}` (Part000:543–547).
- La escala binaria es `⌈D·τ^{−2/α₂}⌉` (Part033:390), con `2/α₂ ≥ 3,5·10⁶` por el paso 2 de §4 (vale `7,1·10⁶`).
- `H ≥ b⁶` y `H ≤ k^{1/512} ≤ L^{1/256}` (si `A ≤ L`) dan `6·3,5·10⁶·ε ≤ 1/256`, o sea **`ε ≤ 1,9·10^{−10}`**. PROBADO,
  condicionado a mantener `lengthScale` y los campos de `Scheduled`.
- Conclusión: con esas constantes, un `c > 0` de esta arquitectura sería positivo pero ínfimo. **Que exista alguno es ABIERTO.**

## 6. Control numérico

Python 3, biblioteca estándar, menos de un segundo, sin fallas. No prueba nada asintótico.
- Equivalencia de §1 en 24 casos.
- `e(2AL+1)^u + 1 ≤ L^{2u+2}` en el borde `2AL+1 = L²`, con `L = 2, 3, 10, 1000` y `u < 40`.
- `2/α_q ≥ log 2·10⁴(64q³+1)` para `q = 2, 3, 5, 61, 1001`; `2/α₂ = 7,11·10⁶`.
- Con `A = L^c`, la desigualdad de §2 falla desde `log L ≈ 1,6·10⁴` (`c = 0,01`) y desde `2,6·10⁵` (`c = 1/1279`).

```python
from math import log, log1p, e
for c in (.01,.1,.5,.9):                       # lL = log L
    for lL in (5,50,500):
        for f in (.99,1.01):
            lC=c*lL*f; assert (lL*(1+c) >= lC+lL) == (lL >= lC/c)
for c in (.01,.001,1/1279):
    g=lambda l: log(8)+80*log((1+c)*l)-48*log(l)
    l=10.
    while 2*c*l <= g(l): l*=1.01
    print(c, l)
    for j in range(700): l*=1.01; assert 2*c*l > g(l)
for L in (2,3,10,1000):
    A=(L*L-1)/(2*L)
    for u in range(40): assert e*(2*A*L+1)**u+1 <= float(L)**(2*u+2)*(1+1e-9)
for q in (2,3,5,61,1001):
    al=-log1p(-1/(1e4*(64*q**3+1)))/log(2)
    assert 2/al >= log(2)*1e4*(64*q**3+1); print(q, 2/al)
```

## Qué queda probado

- La equivalencia de §1, con constantes.
- §2: `numeric (L^c) L` es falso para `L` grande. Polinomializar las constantes sin tocar las escalas no da ninguna potencia.
- §3: el reemplazo de `eventually_poly`, como desigualdad en papel.
- §4: `log max d_q ≥ κ·C³·log⁴C` para el filtro escrito. Es la mitad inferior que faltaba en 04 y en el gate 34.
- §5: `c ≤ 1/1279` y `ε ≤ 1,9·10^{−10}`, como condiciones necesarias sobre `Choices` y `Scheduled`.

## Qué no

- **No hay prueba de `F(n) ≥ L^{1+c}` para ningún `c`**, ni de que la arquitectura modificada funcione.
- **PARCIAL:** las listas de §3 y §4. Cubren los filtros que leí, no los 249 renglones con `∀ᶠ`. En particular no cotejé
  uno por uno los de Part015, Part030–032 ni Part036.
- **Dado por bueno, sin rehacer:** las alturas «hoy» de §4 (`L_contraste.md`, 16), que `Todo40.lean` compila (40) y que
  `D/σ` es polinomial en `C`. Esto último es compatible con `d_q` exponencial porque sólo entra `log D`
  (`packet_rank_bound`, Part033:551).
- Sin Lean propio: nada de este informe está compilado.

## Primer paso que falla o falta

Hay uno por rama, y son independientes:
- **Muestra:** con `C = L^c`, el primer filtro que falla es `count_tolerance` (Part003:1028), `4A² ≤ (log L)^{32}`. No
  depende de `ξ`, así que ningún recorte de `ξ` lo toca.
- **Directa:** `d_q^{−α_q/2} ≤ σ` (Part034:116) con `α_q ≍ q^{−3}` y `q` hasta `κ·C·log C`. Fuerza una exponencial de `C`.

## Siguiente paso concreto

1. Gate de §2 y §4, que son cortos: releer `numeric` y `Envelope`, y Part005:600–608, Part033:250, Part034:116.
2. Rama directa: decidir si hace falta un `d_q` por cada primo hasta `Q`, o si `α_q` admite una cota uniforme en `q`. Es lo
   que más rinde: también fija el piso `exp₂` de la tasa que queda con los recortes.
3. Rama de la muestra: escribir `Scale` con `senders = L^{1−a}`, `width = L^{1−b}`, `tol = A·L^{1−t}` y buscar `(a,b,t)`
   compatibles con `moment_ratio` (Part003:1048), `count_tolerance`, `many_regular` y el banco. El informe 39 ya da la
   ventana para el caso con logaritmos.

ESTADO: PARCIAL — la equivalencia con `N(C) ≤ exp(C^{1/c})` queda probada, y también que no basta con constantes polinomiales (las escalas en `log L` y los `d_q` exponenciales lo impiden); la lista contra el Lean cubre los filtros leídos, no todos.
