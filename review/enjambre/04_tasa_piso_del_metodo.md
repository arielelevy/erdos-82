# Encargo 04 · Tasa: el piso del método

> **Etiqueta aceptada: ver `review/enjambre/LEEME.md`; lo no revisado por otro agente es PARCIAL.**

24/12/2026. Sesión única, sin subagentes. **Sin gate.** Lean leído en `~/howe82/Conjectures/Erdos/P82/` (existe; no se
tocó ni se recompiló). Las líneas son `PartNNN:línea`.

## Respuesta corta

1. **El umbral no baja a `exp₃` con los tres recortes de `L_tasa_umbrales.md`: queda en `exp₄`.** Lo impide
   `prior_density` (Part013:235), que ninguno de los tres toca. L la había leído (la ubica en `exp₆`), pero no la contó
   al sumar los recortes. Hace falta un cuarto recorte para llegar a `exp₃`.
2. **El factorial es real y cuesta `n ≥ exp₃(Θ(C³ log⁴ C))`, pero no es el piso.**
   - No es el cuello en ningún escenario de los recortes.
   - Se puede sacar en papel: borrando siempre exactamente `p` coordenadas, alcanza un divisor de tamaño
     `exp(O(C⁸ log⁸ C))`. Con eso, ese bloque baja a `exp₂(O(C⁸ log⁸ C))`.
3. En Part028–030 no hay ningún umbral mayor que `exp₃`.

Todo lo que sigue sobre tasas es **lectura condicional de esta escritura de la prueba, no un teorema sobre `F(n)`**.

## Notación

- `C ≥ C₀` es la constante de la hipótesis `F ≤ C log n`, y `L = log n`.
- `exp_k` y `log_k` son iterados `k` veces.
- `X := C⁵ log⁶ C`.
- `Q ≍ C log C` acota los primos de los tipos (Part035:1754).
- `d_q` es la escala del primo `q`, `p_q = ⌊√(2d_q)⌋` su `priority` (Part033:438) y `b = b(L)` la escala binaria.
- `D = divisor`, `H = (4b+2s)·D·b⁵`, con `s` la cantidad de tipos fijos (Part029:342–345).
- Las constantes de `Θ`, `O`, `≍` son absolutas. Las escalas son las mínimas que admiten los lemas leídos.

## Qué queda probado

### 1. Tamaño de `fixedUnit` y `divisor` — PROBADO (cuenta)

`fixedUnit d = ∏_i (2 d_i)!` (Part034:481) y `divisor d = fixedUnit (splice d 1)` (Part035:1775). El producto recorre
sólo los tipos fijos (`none` interno y los primos `3 ≤ q ≤ Q`). La escala binaria no entra.

- `log d_q ≍ q³ log C`, así que `log max d = Θ(Q³ log C) = Θ(C³ log⁴ C)`. Hay un primo en `(Q/2, Q]` por Bertrand.
- `log D = Σ_i log (2d_i)! = Σ_i 2d_i log(2d_i)·(1+o(1))`, dominado por la mayor escala.

**`divisor = exp₂(Θ(C³ log⁴ C))`.** Además `b ≥ max d_q` (Part035:1786), o sea `b ≥ exp(Θ(C³ log⁴ C))`, y
`log H ≍ log D`.

### 2. Umbral de las condiciones `Tiny` — PROBADO (cuenta, caso `τ` fijo)

`Tiny f` pide `f(x) ≤ x^a` para todo `a > 0` y `x` grande (Part028:1507). Las clausuras sólo cuestan potencias.
Exponentes de `H`, sin los factores polinomiales en `C, 1/ρ, 1/τ, W`:

| Cantidad | Tamaño | Fuente |
|---|---|---|
| `J` | `H` | Part029:699 |
| `1/ε` | `H` | Part028:1758 |
| `1/rate` | `H²` | Part028:1755 |
| `tagFactor` | `H⁵` | Part029:789 |
| `Q_tags` | `H⁹` | Part029:752 |
| `R` | `H²(log L)²` | Part029:531 |
| `Y = RJ` | `H³(log L)²` | Part029:534 |
| `E` | `H⁴(log L)²` | Part029:534 |
| banco `F ≍ E·Q_tags·Y` | `H¹⁶(log L)⁴` | Part029:537 |

La condición más cara es `control_sizes` (Part029:607–615): `3F ≤ k^{1/128}` con `k = ⌈A L⌉`. Da

> `L ≥ H^{2048}`, salvo factores `(log L)^{512}` y polinomiales en las constantes.

Le siguen `Q_tags·Y + 2 ≤ k^{1/128}` (`H^{1536}`), `cycles_error` (Part028:1719, cerca de `H^{356}`) y `cycles_small`
(`H^{100}`). `probability_budget`, `mark_budget`, `selection_window` y `type_priority_cost` piden `H^{10}` o menos.

Entonces `log L ≥ 2048·log H·(1+o(1))`, es decir **`n ≥ exp₃(Θ(C³ log⁴ C))`**. El 2048 se absorbe en `Θ`.

### 3. Part028–030 no tiene umbrales mayores que `exp₃` — PROBADO para los `∀ᶠ` listados

Hice `grep` de `∀ᶠ` y `eventually` en los tres archivos. Todas las apariciones caen en:

- Part028:1507–2137, Part029:430–890 y Part030:61–660. Los enunciados y pruebas de esos tramos están leídos.
- Son de la forma `poly(H, log L) ≤ L^a` (con `a > 0` absoluto), `log L ≥ cte·poly` o `100 ≤ θH`. Ninguna pasa de
  `exp₃(Θ(C³ log⁴ C))`.
- Part029:430–437 elige la escala `d`, no `n`: ya está contada en `d_q`.

Del resto (Part028:1–1495, Part029:130–250 y 1080–1748, Part030:900–2189) leí sólo enunciados. Son lemas finitos, sin
`∀ᶠ`. Podrían tener hipótesis numéricas; las que se descargan en los tramos leídos están contadas.

### 4. Con los tres recortes queda `exp₄`, no `exp₃` — REFUTADO lo que decía L

La frase de L era: «Aun con las tres quedaría `exp₃` […] Ése sería el piso natural del método».

`prior_density` (Part013:235–245) usa `(log L)^4 ≥ 8·2^{d+1}·a/δ`. El exponente 4 viene de `K ≤ exp(aL/(log L)⁴)`.
Acá `d` es la profundidad de `choose_depth` (Part008:417), con `d ≍ (1/l)·log(D'/δ)`, `l ≍ ξ/D'` y `D' = C^{O(1)}`
(Part014:1501). Los tres recortes no tocan esos datos, salvo el tamaño de `1/ξ`.

- Con el recorte de `get_smalls`, `1/ξ = 128·4^{j₁} = exp(Θ(X))`.
- Entonces `d ≥ exp(Θ(X))` y `2^{d+1} = exp₂(Θ(X))`.
- La condición pide `log L ≥ exp₂(Θ(X))`, o sea **`n ≥ exp₄(Θ(X))`**.

En general, si `1/ξ = exp_e(Θ(X))`, los umbrales en `n` son:

| Recortes hechos | `tilt_window` | `prior_density` | Factorial | Máximo |
|---|---|---|---|---|
| ninguno | 7 | 6 | 3 | **`exp₇`** |
| 1 (`tilt_window`) | 6 | 6 | 3 | `exp₆` |
| 2 (`choose_width`) | 6 | 6 | 3 | `exp₆` |
| 1 y 2 | 5 | 6 | 3 | `exp₆` |
| 3 (`get_smalls`) | 5 | 4 | 3 | `exp₅` |
| 1 y 3, o 2 y 3 | 4 | 4 | 3 | `exp₄` |
| **1, 2 y 3** | 3 | **4** | 3 | **`exp₄`** |
| 1, 2, 3 y un cuarto en `prior_density` | 3 | 3 | 3 | `exp₃` |

- Las filas son **cotas inferiores** de los umbrales escritos: PROBADO como cuenta.
- Que el máximo sea exactamente ése es **PARCIAL**: depende de los `∀ᶠ` que nadie leyó.
- Lectura: mientras `prior_density` siga igual, el recorte 1 no ahorra nada si ya se hizo el 2, y al revés. Vale con
  el recorte 3 hecho o sin hacer.

El cuarto recorte sería que el banco dé `K ≤ exp(L^{1−c})` con `c > 0` fijo. No está probado que se pueda. Aun así
quedan varias condiciones de altura `exp₃(Θ(X))`, todas ajenas al factorial:

- `2^{d+1} + 2 ≤ senders L` (Part013:249);
- `log L ≥ 32/ξ` en `ratio_lean` (Part012:1665);
- `max(1, 64/ξ) ≤ log L` en `countWords_le` (Part012:1646);
- `tuningA` (Part014:1355).

Como `X = C⁵ log⁶ C` supera a `C³ log⁴ C`, **ahí el cuello tampoco es el factorial**, sino `1/ξ`.

### 5. El factorial no es necesario — PROBADO en papel (sin gate, sin Lean)

**Dónde se usa.** Sólo en `layout_fits` (Part034:503–530): la longitud `a` de cada paquete de un tipo fijo tiene que
dividir a `D·b⁵`. Con eso `copies·a = N` exacto. La interfaz sólo sabe que `a ∈ [d_i, 2d_i]`, y por eso toma `(2d_i)!`.

**El mcm solo no alcanza.** Con esa interfaz, `D·b⁵` debe ser múltiplo de todo `a ∈ [d, 2d]`.

- Todo `k ≤ d` tiene un múltiplo en `(d, 2d]`, así que `mcm(d..2d) = mcm(1..2d)`.
- Vale `2^{2d−1} ≤ mcm(1..2d) ≤ 4^{2d}`. La cota inferior sale de `∫₀¹ x^{d−1}(1−x)^{d} dx`, que es un racional
  positivo de denominador divisor de `mcm(1..2d)` y mide a lo sumo `4^{−(d−1)}`; eso da `4^{d−1}`, y alcanza para el
  orden. La constante `2^{2d−1}` es la de Nair, citada de memoria y sólo controlada numéricamente.
- Queda `exp₂(Θ(C³ log⁴ C))`: el mcm ahorra un factor `log d` en `log D` y **ningún nivel de exponencial**. Corrige la
  idea de `E_tasa.md` («ahorraría a lo sumo un logaritmo iterado»).

**Lo que sí alcanza: borrar siempre exactamente `p` coordenadas.** El paquete sale de un bloque `I` al que se le
borran, a lo sumo `n` veces, conjuntos `T` con `|T| ≤ p` (`Cut`, Part027:622; `stuck_bound`, Part027:722).

> **Lema (borrado exacto).** Sean `d ≥ p ≥ 1`, `n ≥ 1`, `|I| = d + (n−1)p` y `Λ = {d + kp : 0 ≤ k < n}`.
> `survivor_bound` (Part027:882) vale, con las mismas constantes `δ, D, n`, si en `success` se pide además `|S| ∈ Λ` y
> si las familias se podan sólo con cortes de tamaño exactamente `p`. El control resultante vale para todo corte de
> tamaño `≤ p`.

*Prueba.*
1. **El control exacto da el corto.** Sean `|S| ≥ p`, `c` un corte en `T₀ ⊆ S` con `|T₀| ≤ p`, y `T₀ ⊆ T ⊆ S` con
   `|T| = p`. El evento `c` es la unión disjunta de los cortes `c'` en `T` que extienden sus etiquetas. Si
   `P(B ∧ c') ≤ D·P(c')·P(B)` para cada `c'`, sumando queda `P(B ∧ c) ≤ D·P(c)·P(B)`. Hace falta `|S| ≥ p`, y se
   cumple porque `|S| ≥ d ≥ p`.
2. **La poda no cambia.** `exists_pruned` (Part027:559) vale para cualquier familia de eventos `V_k`. Se la aplica a
   los cortes de tamaño `p`.
3. **La recursión.** `miss` pasa a pedir que ningún `U ⊆ S` con `|U| ∈ Λ` tenga a `x` en su familia. Se prueba, por
   inducción en `m`, que `P(stuck S a) ≤ budget^m` si `|S| = d + (m−1)p` y `1 ≤ m ≤ n`; el caso `m = 0` es trivial.
   Ahí `|S| ∈ Λ`, así que sobre `stuck` la familia de `S` es vacía, que es lo que usa Part027:763. Tras un corte
   exacto, `|S∖T| = d + (m−2)p`, que es el caso `m−1`. La independencia y el costo son los mismos.
4. **El resto.** En `success_or_small_or_stuck` el `S` que aparece cumple `|S| ∈ Λ` por la definición nueva de `miss`.
   Los otros dos términos de `survivor_bound` suman sobre menos conjuntos. ∎

**Encaje con el resto.**
- La prueba pide `n ≥ 32(A log(2d+1) + 2)`. Con `n` mínimo, `select_bounds` (Part035:443) da `(n−1)p < d`, y entonces
  `|I| ≤ 2d` y `Λ ⊆ [d, 2d]`: la interfaz de longitudes sigue valiendo.
- `|I| = 2d` se usa en `select_packet` y `finish` (Part035:179, Part034:2090) sólo como cota superior o para
  positividad. Las ventanas de `SelectionWindow` son para todo `N ≤ H`.
- El resto de los usos del divisor pide `D ≥ 1` (`length_bounds`, `many_copies`). El tipo binario no necesita que su
  longitud divida a `D`: `fixedVolume` ya lo compensa con relleno.

**Tamaño.** Basta `D* = ∏_i mcm(Λ_i)`, con `|Λ_i| = n_i = O(C log d_i)` y elementos `≤ 2d_i`:

`log D* ≤ Σ_i n_i log(2d_i) = O(C·Σ_{q≤Q} q⁶ log² C) = O(C·(Q⁷/log Q)·log² C) = O(C⁸ log⁸ C)`.

**`D* = exp(O(C⁸ log⁸ C))`**, de la forma `exp(C^{O(1)})` que pedía el encargo. Entonces
`log H = O(C⁸ log⁸ C)` y el bloque `Tiny` pide `n ≥ exp₂(O(C⁸ log⁸ C))`. No puede bajar de `exp₂(Θ(C³ log⁴ C))`,
porque `H ≥ b⁶`.

### 6. Tasas por escenario — lectura condicional

Un umbral `exp_k(O(C^u log^v C))` se invierte como `C ≍ (log_k n)^{1/u}/(log_{k+1} n)^{v/u}`. Forma:
`F(n) ≥ c·log n·g(n)`, con `c > 0` sin calcular.

| Escenario | Umbral | `g(n)` |
|---|---|---|
| Prueba tal cual (L) | `exp₇(O(X))` | `(log₇ n)^{1/5}/(log₈ n)^{6/5}` |
| Sólo sacar el factorial | `exp₇(O(X))` | la misma: no cambia nada |
| Sólo el factorial, como si fuera el único umbral | `exp₃(O(C³ log⁴ C))` | `(log₃ n)^{1/3}/(log₄ n)^{4/3}` |
| **Los tres recortes de L** | `exp₄(O(X))` | **`(log₄ n)^{1/5}/(log₅ n)^{6/5}`** |
| Los tres más el cuarto | `exp₃(O(X))` | `(log₃ n)^{1/5}/(log₄ n)^{6/5}` |
| Bloque `Tiny` solo, con `D*` | `exp₂(O(C⁸ log⁸ C))` | `(log₂ n)^{1/8}/log₃ n` |

- La inversión es PROBADA.
- Ninguna fila es un teorema: que esos sean los únicos umbrales es **PARCIAL**, y los recortes 1 a 4 son **ABIERTOS**.
- La tercera y la última fila ignoran toda la cadena de `ξ`. Son el aporte de un bloque, no tasas alcanzables.

## Qué no

- **ABIERTO:** si alguno de los recortes 1, 2, 3 o 4 se puede hacer.
- **PARCIAL:** el máximo exacto en cada escenario. Falta la tabla de los `∀ᶠ` no leídos, que no era tarea.
- **PARCIAL:** el caso `τ = (log log n)^{−b'}`. Agrega factores `(log L)^{O(b')}`, que no cambian la altura, pero no
  rehice los exponentes con ellos.
- **Sin formalizar:** el lema de borrado exacto y su encaje. Lo contrasté con el código leyéndolo, no compilándolo.
- No hay ningún piso demostrado para «el método»: sólo para los umbrales escritos.

## Primer paso que falla o falta

Falla la frase de L sobre los tres recortes, y el primer lema que la rompe es **`prior_density` (Part013:235)**: su
pérdida está en potencias de `log L`, así que `2^{d+1}/δ` se paga en `log log n`.

## Siguiente paso concreto

1. Corregir en `L_tasa_umbrales.md` (sección de recortes) el `exp₃` por `exp₄`, y agregar `prior_density` como cuarto
   recorte. No lo edité: el encargo lo prohíbe.
2. Ver de dónde sale el `(log L)⁴` de `K` y si el banco admite `K ≤ exp(L^{1−c})`. Sin eso, los recortes 1 y 2 juntos
   no rinden más que uno solo.
3. No gastar esfuerzo en el factorial mientras `1/ξ` siga siendo exponencial en `X`: sacarlo no mejora la tasa.
4. Si interesa conservar el lema de borrado exacto, un gate de otra sesión sobre la sección 5.

## Qué leí y qué doy por bueno

- **Leído en el código:** los tramos citados; también Part027:505–960, Part034:1086–1466 y 1985–2173, y
  Part035:1–212 y 320–455.
- **Dado por bueno de `L_tasa_umbrales.md` y `GATE_L.md`:** que `1/ξ` hoy es `exp₃` y que el exponente es `X`. La cadena
  de `tilt_window` la releí en sus lemas principales.
- **Búsqueda previa:** `MAPA.md`, `historia/`, `documentos/` y `review/`, por `factorial`, `prior_density`,
  `fixedUnit` y `mcm`. Sólo aparecen en L, E y sus contrastes, sin este análisis. No repite un entierro.

## Controles numéricos

No prueban órdenes ni asintótica. Corrieron en segundos, en un núcleo.

- **mcm:** para `d = 8, 32, 128, 512`, `mcm(d..2d) = mcm(1..2d)` y queda entre `2^{2d−1}` y `4^{2d}`.
- **Exponentes de `H`:** la propagación da `F = 16`, umbral `2048`, y `1536` para `Q_tags·Y`.
- **Borrado exacto, con `A = 5` de juguete:** `Λ ⊆ [d, 2d]` en los tres tamaños.

| `d` | `p` | `n` | `log mcm(Λ)` | `log (2d)!` |
|---|---|---|---|---|
| 16777216 | 5792 | 2837 | 20456 | 547899576 |
| 67108864 | 11585 | 3059 | 38305 | 2377663555 |
| 268435456 | 23170 | 3281 | 42820 | 10254915309 |

- **Paso 1 del lema:** 20 conjuntos al azar en `{0,1,2}⁵` con `p = 3`, en aritmética exacta. Ningún corte corto supera
  el máximo de los cortes exactos.

```python
from math import log, lgamma, gcd, isqrt, ceil
import itertools, random
from fractions import Fraction as Fr
def lcm(a, b): return a*b//gcd(a, b)

for d in (8, 32, 128, 512):
    L = M = 1
    for a in range(d, 2*d+1): L = lcm(L, a)
    for a in range(1, 2*d+1): M = lcm(M, a)
    print(d, L == M, L >= 2**(2*d-1), L <= 4**(2*d))

J = 1; eps = J; rate = J+1; tag = 2+1+2*eps; Q = 1+2+tag+eps
R = rate; Y = R+J; E = 1+Y; F = max(E+Q+Y, 1+Y)
print(F, 128*F, 128*(Q+Y))

for r3 in (0, 1):
    e = 1 if r3 else 3
    for r1, r2, r4 in itertools.product((0, 1), repeat=3):
        dep = e+1                      # 2^d, m, 1/delta
        eta = dep if r2 else dep+1     # e^T
        tilt = eta+(1 if r1 else 2)
        prior = dep+(1 if r4 else 2)
        print((r1, r2, r3, r4), tilt, prior, max(tilt, prior, 3))

A = 5; d = 2
while not A*log(2*d+1)+2 < d/(32*isqrt(2*d)): d *= 2
for d in (d, 4*d, 16*d):
    p = isqrt(2*d); n = ceil(32*(A*log(2*d+1)+2)); L = 1
    lens = [d+k*p for k in range(n)]
    for a in lens: L = lcm(L, a)
    print(d, p, n, lens[-1] <= 2*d, round(log(L)), round(lgamma(2*d+1)))

random.seed(1); bad = 0; m = 5; q = 3; p = 3
pts = list(itertools.product(range(q), repeat=m))
for _ in range(20):
    B = set(x for x in pts if random.random() < .4)
    def r(T, lab):
        c = sum(all(x[i] == l for i, l in zip(T, lab)) for x in B)
        return Fr(c*q**len(T), len(B))
    top = max(r(T, l) for T in itertools.combinations(range(m), p)
              for l in itertools.product(range(q), repeat=p))
    for s in range(p):
        for T in itertools.combinations(range(m), s):
            for l in itertools.product(range(q), repeat=s): bad += r(T, l) > top
print(bad)
```

ESTADO: PARCIAL — las cuentas de tamaño están probadas y con los tres recortes queda `exp₄`, no `exp₃` (por `prior_density`); el factorial se puede evitar en papel, y siguen abiertos los recortes y los `∀ᶠ` sin leer.
