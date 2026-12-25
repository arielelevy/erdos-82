# 62 · `choose_depth`: ¿la profundidad puede ser logarítmica?

Autor: un agente (Claude Fable 5.2), sin gate. Fuente leída: `~/howe82/Conjectures/Erdos/P82/Part008.lean:415–450`
y `Part013.lean:215–285` (proyecto compilado, sólo lectura). Informe provisorio, se actualiza.

## Qué queda probado

**(A) PROBADO (lectura línea por línea de `Part008:417–426`).** `choose_depth` enuncia
`∃ j : ℕ, 2·D·exp(−(1/(100C))·l·j) ≤ ε/2`, con `D, ε > 0`, `C ≥ 1`, `l > 0`. La prueba toma por `exists_nat_gt`
cualquier `j > −log(ε/2/(2D)) / (l/(100C)) = (100C/l)·ln(4D/ε)`. El enunciado **no da cota superior de `j`**
(es un `∃` desnudo), pero la desigualdad es equivalente a

    j ≥ (100C/l)·ln(4D/ε),

así que el menor testigo es `j* = ⌈(100C/l)·ln(4D/ε)⌉` (o `0` si `4D ≤ ε`). Cuenta: `2D·e^{−lj/(100C)} ≤ ε/2`
⟺ `e^{−lj/(100C)} ≤ ε/(4D)` ⟺ `lj/(100C) ≥ ln(4D/ε)`.

**(B) PROBADO (misma cuenta).** Con el testigo mínimo,

    2^{j*+1} ≤ 4·(4D/ε)^{(100·ln 2)·C/l},   y   2^{j*+1} ≥ 2·(4D/ε)^{(100·ln 2)·C/l}.

O sea: **`d` ya es `O(log(1/ε))` y `2^{d+1}` ya es polinomial en `1/ε`**, de exponente `100·ln2·C/l ≈ 69,3·C/l`.
La constante no es chica: depende de `C` (constante de `GGMT`) y de `l` (el `Cap`), y es `≥ 69,3` porque `C ≥ 1`,
`l ≤ 1` en los usos (`cb_moment`, `Part008:429`, pide `l ≤ 1`).

**(C) PROBADO (lectura de `Part013:249–262`).** El único uso que llega a `prior_density` es `prior_depth`
(`Part013:253`): llama `choose_depth` con `D' = 2D·ln 2` y `ε = δ/4`. Entonces el testigo mínimo es

    d* = ⌈(100C/l)·ln(32·D·ln2/δ)⌉,   2^{d*+1} ≤ 4·(32·D·ln2/δ)^{69,32·C/l}.

El otro uso (`cb_moment`, `Part008:439`) fija `g = 2^{j+1}` y `δ = ε/2/2^{j+1}`; no pasa por `prior_density`.

**(D) PROBADO, dentro de la desigualdad que usa el Lean: `d = O(log log)` o `d = o(log(1/δ))` NO sirve.**
`prior_depth` usa `hd` exactamente como `2D'·e^{−ld/(100C)} ≤ δ/8` (línea 260–262, `linarith only [h1,h2,hk …]`),
y por (A) eso **equivale** a `d ≥ (100C/l)·ln(32 D ln2/δ)`. Con la tasa de decaimiento `e^{−lj/(100C)}` de
`cap_decay`/`moment_labels` (`Part008:398–410`) la profundidad logarítmica en `1/δ` es necesaria y suficiente; el
exponente `69,3·C/l` sólo baja si mejora la tasa de `cap_decay` (la constante `1/(100C)`), no tocando `choose_depth`.
Alcance: esto es una obstrucción a la **cuenta del Lean** (el término `R·e^{−ld/(100C)}` de `momentCost` con
`R = 2DL ln 2`), no un teorema de que ninguna otra prueba pueda usar menos profundidad.

**(E) PROBADO (lectura de `Part008:832–833`, `Part013:397–417`, `Part014:1498–1545`): quién usa `d` y con qué
parámetros.** `momentCost C l R K d = exp(2R·e^{−ld/(100C)} + 2^{d+1}·log K)`: `d` equilibra dos términos, el
primero pide `d` grande y el segundo (el de `prior_density`) `d` chico; no hay otro uso. Las tres llamadas:

| Llamada | `ε` de `choose_depth` | `2^{d+1}` |
|---|---|---|
| `eventually_row_bound` con `ξ' = ξ/8` (`Part014:1540`, por `Part013:401`) | `ξ/800` | `m` |
| `eventually_row_bound` con `δ` de `ScaleCB.choose … m 7` (`Part014:1541–1542`) | `δ/100` | `g` |
| `eventually_prior_bound` → `prior_cost` (`Part013:415`, 273) | `δ/4` | constante de `PriorBound` |

En las tres `C = H` (constante de `GGMT 2 H`), `D' = 2D ln 2` y `l = capRate ξ σ D = min(ξ/8, σ/4096)/(2(D+1) ln 2)`
(`Part014:1501`). Sustituyendo en (B):

    2^{d*+1} ≤ 4·(4·D'/ε)^{E},   E = 100·ln2·H/l = 200·(ln 2)²·H·(D+1)/min(ξ/8, σ/4096) ≈ 96,1·H(D+1)/min(ξ/8, σ/4096).

**Conclusión de (A)–(E).** La respuesta a la pregunta del encargo es: `d = O(log(1/δ))` **ya es lo que hace el
Lean** (el testigo de `exists_nat_gt` se puede tomar a menos de 1 del mínimo), y `2^{d+1}` ya es polinomial en
`1/δ`. Lo que no es chico es el **exponente** `E ≍ H·D/min(ξ, σ)`: viene de la tasa `l/(100C)` de `cap_decay`, no
de `choose_depth`. Recortar `choose_depth` gana a lo sumo el factor 2 del redondeo. Con `d = O(log log(1/δ))` la
hipótesis `hd` es falsa para `δ` chico (por la equivalencia de (A)).

## Qué no

- ABIERTO acá (no lo seguí hasta el teorema final): si `ξ`, `σ`, `D`, `H` son absolutas en la instancia final o
  alguna depende de otro parámetro. El informe 16 da altura 2 a `2^{d+1}` y a `g` (`log g ≍ (D/ξ)·log m`), lo que
  es coherente con (E): `m = poly(1/ξ)^{E}` es una exponencial de `E·log(1/ξ)`, y `g` usa un `δ` que ya depende de
  `m`. **No recalculé esas alturas.** Lo que sí queda: la altura de `8·2^{d+1}·a/δ` **no baja tocando
  `choose_depth`**; bajaría sólo (i) mejorando la tasa `e^{−l j/(100C)}` de `cap_decay` (`Part008:398`), o
  (ii) haciendo que el `δ` de `ScaleCB.choose` no dependa de `m` exponencialmente (no leído), o
  (iii) subiendo el `(log L)^4` de la hipótesis `K ≤ exp(aL/(log L)^4)`, que es de `Trace.Prepared`
  (`Part013:387`) y no de este lema.
- PARCIAL: (D) es una obstrucción a la cuenta del Lean (el término `2R·e^{−ld/(100C)}` con `R = 2DL ln 2` debe
  quedar `≤ δL/8`), no una cota inferior para toda prueba. No probé que la tasa de `cap_decay` sea óptima.
- No compilé nada: no hay recorte que compilar, el lema ya da la profundidad logarítmica.

## Primer paso que falla o falta

Nada falla en `choose_depth`. La premisa implícita del encargo («`d` podría ser más grande que logarítmico») es
falsa: el desperdicio no está ahí. Lo que falta es la cadena `ξ, σ, D, H → l → E → m → δ → g` hasta el teorema
final, para decir cuál de esos eslabones pone la altura 2.

## Siguiente paso concreto

Leer `ScaleCB.choose` (llamado en `Part014:1541`) y anotar cómo depende su `δ` de `m`; y `cap_decay`
(`Part008`, antes de 398) para ver si `1/(100C)` y la linealidad en `l` son esenciales. Si `δ ≍ 1/poly(m)`,
entonces `g ≈ m^{E}·poly` y el cuello de la segunda llamada es `E² · log(1/ξ)` en el exponente: el parámetro
a atacar es `l` (el `Cap`), no la profundidad.

Control (aritmética, no prueba): con `H = 1`, `D = 1`, `ξ = σ = 1/8` queda `l = (1/32768)/(4 ln 2) ≈ 1,10·10⁻⁵`
y `E = 100 ln2/l ≈ 6,3·10⁶`; o sea `2^{d+1} ≈ (D'/ε)^{6,3·10⁶}` aun con parámetros de orden 1.

ESTADO: PARCIAL — cotejado línea por línea que `choose_depth` ya da `d = ⌈(100C/l)·ln(4D/ε)⌉` (logarítmico en `1/δ`, `2^{d+1}` polinomial de exponente `≈ 69,3·C/l`) y que `O(log log)` contradice la hipótesis que usa `prior_depth`; el tamaño viene de `l = capRate` y no se siguió la cadena de constantes hasta el teorema final.
