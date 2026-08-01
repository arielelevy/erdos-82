# Refutación del marco del cruce modular — 2026-07-30

> # ⚠ PARCIALMENTE RETRACTADO — 2026-07-31
>
> **Lo que sobrevive**: la identidad `M_q ≥ F` y `M_{q*} = F` (§2), y la falsedad del cruce
> afilado `F ≥ min(q, M_q)` (§3). Ambos verificados de nuevo.
>
> **Lo que se retracta**: la conclusión de que el marco es inútil. La refutación estaba
> **sobregirada** porque evaluó sólo la cota cumulativa. La minimalidad de `k*` regala
> información: `M_{2^{k*−1}} > 2^{k*−1}`, y de ahí sale una **segunda** cota
>
>     (B2)  F = M_{2^{k*}} ≥ M_{2^{k*−1}}/C > 2^{k*−1}/C
>
> que necesita una hipótesis de **cociente** `M_{2q} ≥ M_q/C`, no una densidad absoluta.
> La misma desigualdad en forma absoluta da `O(1)`; en forma de cociente da `f ≥ √n/4`.
> El contraejemplo de §3.1 falla el cruce afilado por **exactamente un nivel de pérdida** y
> **satisface** (B2).
>
> **§4.2 es incorrecta**: pérdida polylog por nivel **sí alcanza** (`f ≥ 2^{Θ(log n/loglog n)}`);
> el umbral exacto es `C ≤ 2^{√(log₂ n)}`; y las constantes están al revés — `O(n^{2/3})`
> fuerza `C ≥ √2` y `O(√n)` fuerza `C ≥ 2`. El presupuesto correcto, en forma cerrada y
> verificado contra `F` por fuerza bruta en 63 grafos (n=12,14,16) con 0 violaciones:
>
>     log₂ f ≥ (N − x − x²)/(1+x),   C = 2^x,  N = log₂ n
>
> **§5 (el objetivo `W_q` con cap `|U| ≤ q+3`) es más fuerte de lo necesario**: el cap existe
> sólo para mantener la pérdida en 1, y la pérdida puede ser polylog. Ver CLAUDE.md §4 para el
> objetivo vigente: el **gap del cruce** `C*(n) = max_G max{M_q/F : q diádico, q ≥ F/2}`,
> con `f(n) ≥ Θ(√(n/C*))` bajo MD. Reformulación equivalente y elemental: un grafo de orden `m`
> cuyo conjunto de grados tiene tamaño `k` cumple `F ≥ m/g(k)` — el criterio terminal es `k=1`.
>
> Origen de la retractación: mismo run `wf_5a72f711-463`, agente `audit:loss-budget`, veredicto
> `WRONG` con confianza alta. Cotas inferiores de `C*` medidas y certificadas:
> 2.86 (n=20), 2.36 (26), 2.46 (32), 3.33 (40), 3.00 (48) — sin crecimiento polinomial.
> Código: `codigo/cstar_search.py`.

> **Estado del documento original: cerrado y verificado dos veces.** Registra la refutación del
> encuadre central del ataque del cruce modular, el objetivo que lo reemplaza, y los
> números que sostienen cada afirmación. Todo lo anterior que dependa del "diccionario"
> `f(n) ≥ n^{1/(1+log₂C)}` queda inválido y está marcado como tal en
> `writeup_crossover_attack_EN.md` y en `README.md`.
> ⚠ Esa última frase también se retracta: **el diccionario NO estaba refutado** — es el caso
> atado de `f(n) ≥ Θ(n^{1/(1+β)}·C*^{−β/(1+β)})`.
>
> Origen: auditoría adversarial `erdos82-blindspot-audit` (run `wf_5a72f711-463`,
> agente `audit:loss-budget`), verificada de forma independiente por
> `codigo/verify_crossover_identity.py` (implementación sin código compartido).

---

## 1. El resultado, en una línea

`M_q(G) ≥ F(G)` para todo `q`. Por lo tanto el corolario del cruce no es una cota
inferior sino una **identidad sin holgura**, y acotar `M_q` por abajo no aporta
información sobre `F`.

⚠ **Retractado en parte (2026-07-31)**: la identidad es correcta, pero "acotar `M_q` por abajo
no aporta información sobre `F`" vale sólo para la forma **absoluta**. Una cota de **cociente**
`M_{2q} ≥ M_q/C` en el único nivel del cruce convierte la identidad en un teorema. Ver el bloque
de retractación al inicio.

## 2. La prueba [Probado]

Sea `U` un subgrafo inducido regular de tamaño máximo `F(G)`. Todos sus grados internos
son **iguales**, luego congruentes entre sí módulo cualquier `q`. Entonces `U` es
`q`-modular para todo `q`, y

$$M_q(G) \;\ge\; F(G) \qquad \text{para todo } q \ge 2. \tag{2.1}$$

De (2.1):

- Si `M_q ≤ q` entonces `F ≤ M_q ≤ q`, luego **`q* ≥ F(G)` siempre**, donde
  `q* = min{q : M_q ≤ q}`.
- El criterio terminal (Prop. 3.1 del writeup) da `F ≥ M_{q*}`.
- Combinando con (2.1) evaluada en `q*`: **`M_{q*} = F(G)` exactamente.** ∎

El corolario devuelve `F` sólo si ya se conoce `q*`. Y (2.1) dice que las cotas
inferiores sobre `M_q` son compatibles con **cualquier** valor de `F`, así que no
restringen `F` en absoluto.

### Verificación independiente

`codigo/verify_crossover_identity.py`, implementación propia de `F`, `M_q` y `q*` por
fuerza bruta sobre subconjuntos, sin código compartido con el auditor:

| conjunto | grafos | fallas de `M_q ≥ F` | fallas de `q* ≥ F` | fallas de `M_{q*} = F` |
|---|---|---|---|---|
| exhaustivo etiquetado n = 3..6 | 33 864 | 0 | 0 | 0 |
| aleatorios n = 8,10,12,14, p ∈ {0.2, 0.5, 0.8} | 720 | 0 | 0 | 0 |
| hosts de dos clases de grado | ~150 | 0 | 0 | 0 |
| **total** | **34 584** | **0** | **0** | **0** |

El auditor reporta además 33 792 exhaustivos (n ≤ 6) + 1 610 aleatorios con 0 fallas.

## 3. El cruce afilado es falso [Refutado]

La forma que el diccionario necesitaba en realidad es

$$F(G) \;\ge\; \min(q,\, M_q(G)) \quad \text{para todo } q, \tag{3.1}$$

equivalente a `q* ≤ F + 1`. **Es falsa.** Tres contraejemplos, cada uno verificado por
enumeración exhaustiva con dos implementaciones independientes. Matrices de adyacencia
como máscaras de bits en `codigo/verify_crossover_identity.py`.

| caso | n | grados | `M_q` | `F` | `min(q,M_q)` | `q*` | `q* − F` |
|---|---|---|---|---|---|---|---|
| A | 14 | 1⁴, 8¹⁰ | `M₇ = 14` | 6 | 7 | 8 | 2 |
| B | 14 | 4¹², 12² | `M₈ = 14` | 7 | 8 | 7 | 0 |
| C | 16 | 4¹², 13⁴ | `M₉ = 16` | 8 | 9 | 10 | 2 |

En los tres, `M_{q*} = F` y `q* ≥ F` se cumplen — la identidad de §2 no se viola nunca.
Lo que falla es (3.1).

### 3.1 El caso B es el testigo que hay que citar

Escalera modular completa del grafo B (n = 14, grados 4¹² 12²), calculada por
enumeración exhaustiva:

```
M_2 = 14   M_3 =  8   M_4 = 14   M_5 = 7   M_6 = 7
M_7 =  7   M_8 = 14   M_9 =  7   M_10 = 7  M_11 = 7  M_12 = 7
F = 7      q* = 7
```

`M₂ = M₄ = M₈ = 14 = n`. **Densidad modular perfecta —pérdida cero— en tres niveles
diádicos consecutivos, y `F = 7`.** El teorema que el programa perseguía, logrado en su
forma más fuerte posible, no entrega nada.

### 3.2 El mecanismo exacto de la falla: `M_q` no es monótona

En B: `M₇ = 7` pero `M₈ = 14`. `M_q` es no creciente **sólo cuando `q | q'`**
(un conjunto `2q`-modular es `q`-modular). Para `q` general no hay monotonía, luego
`{q : M_q ≤ q}` **no es cerrado hacia arriba** y `max_q min(q, M_q)` puede realizarse en
un `q` *posterior* a `q*` — en B se realiza en `q = 8 > q* = 7`, con valor 8 > F = 7.

El error del diccionario es precisamente ese: identifica `q*` con el cruce de la curva de
cotas inferiores asumida, y esas dos cosas son distintas.

Contraejemplo verificado a la monotonía general: el grafo de 14 vértices con grados
4¹²12² tiene `M₇ = 7` y `M₈ = 14`.

## 4. Lo que queda inválido

| afirmación | dónde | estado |
|---|---|---|
| `f(n) ≥ n^{1/(1+log₂C)}` (el diccionario) | writeup §8, §8bis; README §"diccionario" | **Refutado** |
| MD ⟹ `f(n) = Θ(√n)` | writeup §9(b); README; CLAUDE.md | **Refutado** |
| Dyson–McKay fuerza `C ≥ 2` | writeup §8bis (tabla) | **Refutado** |
| `C = √2` reproduce el `n^{2/3}` de KSW | writeup §8bis (tabla) | **Coincidencia de exponentes** |
| MD-weak: cualquier decaimiento sub-exponencial en `q` alcanza | writeup §9(f) | **Refutado** |
| El corolario del cruce es una cota inferior útil | writeup §3, Cor. 3.2 | **Es una identidad** |
| El piso libre es `log₂ n` | varios | **Corregido a `½ log₂ n`** (`n < R(k+1,k+1) ≤ 4^k`) |

La consecuencia rigurosa de MD tal como está enunciada, aplicada en `q = n`, es
`F ≥ cn/n = c`, es decir `f(n) ≥ O(1)`. Nada más.

### 4.1 La calibración con KSW estaba mal

En `G(n,1/2)` vale `F = Θ(n^{2/3})` [KSW]. Por §2, `q* ≥ F = Θ(n^{2/3}) ≫ √n`.
Metiendo el `q*` verdadero en MD sale `F ≥ cn/q* = O(n^{1/3})`; el diccionario afirmaba
`√n`; la verdad es `n^{2/3}`. **Tres exponentes distintos: 1/3 < 1/2 < 2/3.**

Perfil real medido por el auditor: `M_q(G(n,1/2)) ~ max(e·n/q, n^{2/3})`, es decir
`C = 2` hasta `q = n^{1/3}` y después plano (`C = 1`). Ningún `C` uniforme lo describe.
Y `C = √2` afirmaría `M₄ ≥ n/2.83`, que es falso (`M₄ ~ n/4`).

### 4.2 El presupuesto de pérdida se invierte — ⚠ SECCIÓN INCORRECTA, RETRACTADA 2026-07-31

> Todo lo que sigue en esta subsección es erróneo: usa la fórmula **sólo-cumulativa**
> `n^{1−log₂C}` en lugar de `min_k max(B1, B2)`. Correcto: `log₂ f ≥ (N − x − x²)/(1+x)`;
> polylog por nivel **alcanza**; el umbral es `C ≤ 2^{√(log₂n)}`; `O(n^{2/3})` fuerza `C ≥ √2`
> y `O(√n)` fuerza `C ≥ 2`. Se conserva el texto para trazabilidad.

En el único marco que queda probado (`M_q ≥ n/s(q)` aplicado a un subgrafo inducido de
orden `min(n,q)`, donde `M_q ≤ orden ≤ q` vale automáticamente, dando `F ≥ n/s(n)`):

- pérdida **polylog por nivel es inservible**: da `n^{1−A log₂log n} → 0`.
  A `log₂ n = 1000` con `C = (log n)³` sale `log₂ F = −28868`.
- lo necesario es **constante** `C < 2 − Θ(log log n / log n)` sostenida hasta `q ~ n`.
- para `f = Θ(√n)` hace falta `C ≤ √2`, y la cota superior `O(√n)` fuerza `C ≥ √2`
  (no `C ≥ 2`).

Por lo tanto la frase de `extraccion_lema_2_5_FK.md` §5 —"una versión con pérdida
constante sería más fuerte de lo necesario"— **está al revés**: pérdida constante por
debajo de 2 es exactamente lo necesario, y pérdida polylog por nivel no vale nada.

## 5. El objetivo que lo reemplaza [Abierto]

El criterio terminal consume conjuntos `q`-modulares de tamaño **`≤ q + 3`** (probado a
mano para `|U| = q+1, q+2, q+3`; empíricamente aguanta hasta `q+5` con 0 violaciones en
exhaustivo n ≤ 6 más ~1150 aleatorios n = 8..14; se rompe cerca de `1.75q`–`2q`).

Entonces **maximizar `|U|` es contraproducente**: un conjunto modular de tamaño
`n/polylog` con `q = polylog` no se puede alimentar al criterio. El funcional correcto es
acotado por arriba, no un máximo global:

$$\boxed{\;W_q(G) \;=\; \max\{|U| : U \text{ es } q\text{-modular},\ |U| \le q+3\},
\qquad F(G) \;\ge\; \min(W_q,\, q+1).\;}$$

y **#82 es equivalente a: `W_q(G) = ω(log n)` para un solo `q = ω(log n)`.**
(Equivalente, no más débil: un testigo regular de tamaño `F` es `q`-modular para todo
`q`, y cae en la ventana en cuanto `q ≥ F − 3`, luego
`max_q min(W_q, q+1) = F ± 2`.)

Es un **problema de testigo chico, no de densidad.** Tres razones por las que es mejor
terreno que `M_q`:

1. **El primer momento es abundante.** La cantidad esperada de conjuntos `q`-modulares de
   tamaño `m ~ q ~ polylog` es `(n/q²)^q ≫ 1`, contra el umbral apretado `e·n/q` de los
   conjuntos de tamaño lineal. Estamos lejos del filo, no encima.
2. **La barrera de dilución no transfiere.** La reducción de las 21 copias escala el
   funcional de tamaño lineal `M₄` por exactamente 21; sobre `W_q` no dice nada.
3. **Explica el atascamiento.** El programa maximizaba el funcional equivocado, y el
   éxito máximo en ese funcional (`M₄ = n`, caso B) es compatible con `F` chico.

### 5.1 Sub-pregunta abierta

¿Puede `q*/F` ser super-constante? Déficits `q* − F` verificados: 2, 0, 2 en los casos
A, B, C. Un cálculo de densidades dice que un host de dos clases de grado con separación
`q` necesita densidades de clase que difieran en `~2q/n`, así que para `q ~ n/3` un host
quasi-aleatorio de dos clases es factible y su `F` de primer momento sería `~n^{2/3} ≪ q`,
dando déficit `~n/3 − n^{2/3}`. Esa separación recién empieza en `n > 27` y necesita
`n ≥ 64` para verse — fuera de fuerza bruta (`C(64,21)` subconjuntos).

Para zanjarlo: tomar un grafo aleatorio uniforme con secuencia de grados
`(d^{n/2}, (d+q)^{n/2})` a `n = 64, q = 21` y certificar por ILP que no hay subgrafo
inducido regular con ≥ 21 vértices; o hacer la cota superior de primer momento
analíticamente para ese modelo.

## 6. Lo que sobrevive intacto

- **Criterio terminal** (Prop. 3.1): `U` `q`-modular con `|U| ≤ q` ⟹ `G[U]` regular.
  Probado, y es el motor del nuevo funcional `W_q`.
- **Extensión de la ventana a `q+3`**: probado a mano.
- **Invariancia por complemento** `M_q(G) = M_q(Ḡ)`.
- **Gallai** `M₂ ≥ n/2` y Ferber–Krivelevich. Siguen siendo teoremas; lo que cae es su
  utilidad *vía el cruce*.
- **Monotonía diádica**: `2q`-modular ⟹ `q`-modular, luego `M_{q'} ≤ M_q` cuando `q | q'`.
  Verificado, 0 fallas. Es sólo diádica, no general (§3.2).
- Todos los valores pequeños de `f(n)` vía Dyson–McKay, y la separación `f(n)` vs `F(G)`.
- El aparato computacional: solver, escalera, verificadores.

## 7. Rutas cerradas por medición — lista actualizada

Se suman a las 13 herramientas clásicas y a los cuatro ataques a L1:

5. **Fourier L1 sobre Z₄^V** (`CORRECT_BUT_VACUOUS`). El criterio ponderado de
   `extraccion_lema_2_5_FK.md` §5.7 es cierto y su hipótesis es **falsa** para todo host
   todo-par de orden ≥ 7 y todo `z > 0`: `E ≥ 11.10` en n = 7 y `E ~ 1.41^n` a `z = 1`.
   Techo unconditional del criterio: `ρ·n ≤ 0.097` vértices. Y el "Lema inverso de
   carácter grande" tiene hipótesis que cumple **todo** host, luego es equivalente al
   objetivo completo, no una reducción: la dicotomía de §5.7 tiene una sola rama.
6. **Lift de Gallai de Z/2 a Z/4 dentro del coset** (`codigo/gallai_lift_corank.py`,
   `gallai_lift_scaling.py`). La condición de Gallai es exactamente `(A+D)y = d` sobre
   F₂ y su conjunto de soluciones es el coset `y⁰ + ker(A+D)`. Medido:
   `corank(A+D)` tiene mediana **2** y máximo 5, plano en `n` hasta 1024, en las tres
   densidades — el coset tiene O(1) elementos, o sea la partición de Gallai es
   esencialmente única. Y el déficit de acarreo a corregir es **`≈ n/4`**
   (`déficit/n = 0.219 → 0.244` de n = 32 a 1024, 336 instancias, **ninguna con déficit
   cero**), que coincide con la predicción de bits iid justos
   `m/2 − √(m/2π)` incluido el término de fluctuación. Libertad O(1) contra déficit
   Θ(n): cerrado por conteo de dimensiones. Nota estructural: el corank **sí** es grande
   en `K_n` (n−1) y en el hipercubo `Q_k` (n/2 exacto), que son regulares y donde
   `M₄ = n` gratis — la libertad existe exactamente donde no hace falta.

---

*Verificado con `codigo/verify_crossover_identity.py`, `codigo/gallai_lift_corank.py`,
`codigo/gallai_lift_scaling.py`. Datos en `codigo/resultados_funsearch/`.*
