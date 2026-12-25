# Encargo 66 · Los parámetros del banco: `u`, `b`, `T`, `g`

24/12/2026. Frente 66 (`claude-fable-5-2`), un agente, sin subagentes. **Sin gate.** La sesión se cortó una vez y
el trabajo útil cupo en unos 20 minutos. Fuente: `~/howe82` (existe; sólo lectura). Rutas relativas a
`Conjectures/Erdos/P82/`. Sin cómputo.

## Respuesta corta

- **La elección de Howe no es la óptima** dentro de las desigualdades que leí: `T` puede bajar de `Θ(A/δ)` a
  `Θ(log(A/δ))`, y no más. Es el recorte del frente 02, que queda a un factor 2 en `T` del ínfimo.
- `u` y la partición de `y` en `(η, σ)` sí son óptimos, salvo constantes absolutas (≤ 200 en `η`).
- `b` **no se elige**: es una variable universal con `b ≤ 3`.
- `g = 2^{j+1}` viene de `Ent.eventually_row_bound`; `j` es mínimo (salvo una unidad) dentro de `choose_depth` (§3 bis).
- Reajustando sólo `α, T, σ, η, u`, el umbral de `tilt_window` no baja de la altura de `max(g, poly(1/δ))/δ`.

## 1. Dónde se elige cada uno (leído en esta sesión)

Orden de elección, en `Post.parameters` (Part014:1524–1553):

1. `m` ← `Ent.eventually_row_bound … hξ'` (l. 1540), con `ξ' = ξ/8`.
2. `(δ, α, u)` ← `ScaleCB.choose hA hξ' hB m 7` (l. 1541; Part009:1898–1907):
   - `δ = ξ'/100/(m+1)`: `choose_delta`, Part009:1134–1136.
   - `α = δ/(20000·d)` con `d = 4000A/δ`, o sea `α = δ²/(8·10⁷A)`: `choose_sparse`, Part009:1145–1147.
   - `u` = cualquier natural `≥ (12A + 2ξ')/ξ'`: `choose_budget`, Part009:1193 (`exists_nat_ge`).
3. `g` ← `Ent.eventually_row_bound … hδ` (l. 1542): depende de `δ`, no de `α` ni de `u`.
4. `(W, η)` ← `hr g hg'` (l. 1543) = `ScaleCB.uniform` con `v = u+1`, `N = 7` (Part009:1887–1894, 1907), que llama a
   `Arc.parameter_window` (1833) y éste a `choose_width` (1791–1802): `T = 2δ/α`, `y = δ/(200(e^T + g))`,
   `σ = y²/(8A)`, `η = y/(4A)`. El `W` de `Post.Parameters` es este `T`.
5. `ρ` ← `Tilt.eventually_sampling … hη` (l. 1544).

**`b`:** en `parameter_window` (Part009:1836–1837) y en `Ready.many`/`Ready.params` (1868, 1878) aparece como
`∀ … b : ℕ, … b ≤ 3`. Ocupa el lugar `u` de `Arc.Parameters q r s g u d` (Part009:942; instanciado en 1839 como
`Parameters … ⌊αL⌋₊ (cutoff A L / 2) g b d`). No hay elección: es una cota. El `b = 24 + ⌈log(6A/min(η,ρ))⌉` que
cita el informe 16 §3 (del frente 01) es otro objeto; **no lo localicé** (`grep "24 +"` en Part000–Part099: nada).

## 2. Desigualdades que los atan (lista de lo leído, con línea)

`Support82.Budget A ξ' δ L m u r`, con `r = ⌊αL⌋₊` (Part009:1119–1130):

| # | Campo | Desigualdad | Ata |
|---|---|---|---|
| B1 | `δsmall` | `δ ≤ ξ'/100` | `δ` |
| B2 | `moment` | `m·δ ≤ ξ'/100` | `δ`, `m` |
| B3 | `many` | `12A + 2ξ' ≤ u·ξ'` | `u` |
| B4 | `cutoff` | `2 ≤ ⌊αL⌋₊` (umbral `L ≥ 2/α`, l. 1195) | `α` |
| B5 | `sparse` | `∃ d ≥ 0, 2AL·e^{−d} + 10⌊αL⌋₊·d ≤ δL/1000` | `α`, `δ` |
| B6 | `linear` | `2AL + L ≤ exp(ξ'L/100)` | sólo `L` |
| B7 | `poly` | `e·(2AL+1)^u + 1 ≤ L^{u+1}` (umbral `L ≥ e(2A+1)^u + 1`, l. 1175–1177) | `u` |

`Arc.tune` (Part009:1010–1018), con `X = δL`, `r = ⌊αL⌋₊`, `s = cutoff/2`, `R = innerRadius L`, `S = σL`:

| # | Hipótesis | Desigualdad | De dónde sale |
|---|---|---|---|
| T1 | `hX` | `20 ≤ δL` | `gap_window`, 1775 |
| T2 | `hr` | `2δL ≤ (⌊αL⌋₊+1)·T` | `choose_width`, 1797 |
| T3 | `hu` | `b ≤ 3` | hipótesis |
| T4 | `hS` | `e^T·width q (σL) ≤ δL/4` | `choose_width`, 1798 |
| T5 | `hR` | `g·width q R ≤ δL/200` | `choose_width`, 1799, con `R ≤ σL` |
| T6 | `hg` | `1 ≤ g` | hipótesis |
| T7 | `hXR` | `2(R+1) ≤ δL` | `gap_window` |
| T8 | `hs` | `20(R+1) ≤ cutoff/2` | `gap_window` |
| T9 | `hd` | `d ≤ exp(s/10)`, con `d ≤ L^v`, `v = u+1` | `gap_window … v`, 1779 |
| T10 | `hv` | `countShort J r ≤ exp(δL/1000)` | `budget.short_count`, 1853 (usa B5) |

Con `width q S = Σ|2q_j − 1| + √(|J|·S)` (Part009:934–935), `|J| ≤ 2AL` y `Σ|2q_j−1| ≤ |J|·η` por `tilt_window hA hη`
(1845–1850). Además `Ready.many` (1868–1869): `g < n` y `2(b+1+g) ≤ senders L` para `n + b = senders L`.
Umbrales que reciben estos parámetros: `tilt_window` con `η` (1845), `gap_window` con `δ, σ, v` (1845),
`sender_range g` y `total_uniform … g v N` (1892–1893).

**No leído:** el cuerpo de `total_uniform`, `sender_range`, `Ent.eventually_row_bound` ni `Tilt.eventually_sampling`.
La lista es completa para `Budget` y `tune`; **no** para todo lo que usa `g` y `u` aguas abajo.

## 3. La elección óptima dentro de B1–B7 y T1–T10

**(a) `T ≥ 2δ/α`. PROBADO** (dentro del enunciado de `choose_width`, que pide T2 para todo `L ≥ 0`): T2 es
`T ≥ 2δL/(⌊αL⌋₊+1)` y el supremo sobre `L` del lado derecho es `2δ/α` (tomar `αL → k⁻` con `k → ∞`). Howe toma el ínfimo.

**(b) `α ≤ δ/(10⁴·log(2000A/δ))`, si `δ < 2000A`. PROBADO** a partir de B5 para todo `L` grande: el primer sumando
da `2A·e^{−d} ≤ δ/1000`, o sea `d ≥ log(2000A/δ)`; el segundo, `10⌊αL⌋₊·log(2000A/δ) ≤ δL/1000`; dividir por `L`
y `L → ∞`. Recíproco: `α = δ/(20000·log(1+4000A/δ))` cumple B5 (es el `Sparse02` del frente 02, compilado según
el gate 15; no lo rehíce).

**(c) Consecuencia. PROBADO** (de (a) y (b)): toda elección admisible tiene `T ≥ 2·10⁴·log(2000A/δ)`, es decir
`e^T ≥ (2000A/δ)^{20000}`. Howe: `T = 1,6·10⁸·A/δ`. 02: `T = 40000·log(1+4000A/δ)`. **Howe no es óptimo en `T`;
02 está a un factor ≈ 2 del ínfimo en `T`**, que es una potencia en `e^T` y no cambia la altura.

**(d) `η ≤ min(δ/(8A·e^T), δ/(400A·g))`. PROBADO** dentro del enunciado de `choose_width`: tomar `k = 2AL`,
`w = kη`, `R = 0` en T4 y T5. Ese mínimo es `≤ δ/(4A(e^T+g)) = 200·η_Howe`. Howe reparte `y` en mitades entre `η`
y `√σ`, y usa una sola `y` para T4 y T5 (T4 le queda con holgura 50). **Óptimo salvo un factor absoluto ≤ 200.**

**(e) `u`: PROBADO** que B3 fuerza `u ≥ 12A/ξ' + 2`; B7, T9 y `pattern_uniform` (según 16, sin releer) empeoran con
`u`. El mínimo es `⌈12A/ξ'⌉ + 2`. Howe toma «algún natural ≥»: con testigo mínimo es el óptimo. **No leí** dónde
se consume `many`, así que no sé si el 12 tiene holgura.

**(f) `δ`:** B1–B2 dan `δ ≤ ξ'/(100·max(m,1))`; Howe pierde el factor `(m+1)/m ≤ 2`. Óptimo salvo ese factor.
PARCIAL: no verifiqué que nada más acote `δ` por arriba, ni la monotonía de `g` en `δ`.

**(g) `g`:** en `Arc`/`ScaleCB` es dato (T5, `Ready.many`). Su elección está en §3 bis.

**Umbral resultante.** `tilt_window` pide `log L ≥ 6A/η` (16 §1, sin releer). Con (c) y (d):
`6A/η ≥ 48A²·max((2000A/δ)^{20000}, 50g)/δ` para toda elección admisible de `α, T, σ, η`. Howe da
`≈ 4800A²·(exp(1,6·10⁸A/δ) + g)/δ`: una exponencial de más en `1/δ`. Ese nivel es el que recupera 02.

## 3 bis. `g`, leído al final (reemplaza al «ABIERTO» de (g), en parte)

- `eventually_row_bound` (Part013:397–401): `g = 2^{j+1}`, con `j` de `CBS.prior_depth … (δ/25)`.
- `prior_depth` (Part013:246–253): `j` sale de `Ent.choose_depth hD' (δ/25/4)`, con `D' = 2D·log 2`.
- `choose_depth` (Part008:417–421): `∃ j, 2D'·exp(−(l/(100H))·j) ≤ ε/2`, y toma `j > (100H/l)·log(4D'/ε)`.
  Con `ε = δ/100`: `j > (100H/l)·log(800·D·log 2/δ)`.

**PROBADO** (sobre esa desigualdad): ése es el mínimo `j` admisible, salvo una unidad (`exists_nat_gt` da
estricto). Luego `g ≈ (800·D·log 2/δ)^{(100H·log 2)/l}`, con a lo sumo un factor 4 de más: polinomial en `1/δ`, de
exponente `≍ H/l`. **Howe es óptimo en `g` dentro de `choose_depth`.** El exponente `H/l` es lo que lo pone en
altura 2; bajarlo exige cambiar la tasa `exp(−l·d/(100H))` de `Ent.momentCost` o la relación `g = 2^{d+1}`, que
están fuera de estas desigualdades (**ABIERTO**, no leído: `momentCost`, `RowBound`).

Con esto, el piso de §3 queda: `6A/η ≥ 48A²·max((2000A/δ)^{20000}, 50·g)/δ`, con `g` polinomial en `1/δ`; como
`log(1/δ) ≍ log m ≍ (H/l)·log(D/ξ)`, todo es de altura 2 y `tilt_window` pide `n ≥ exp₄` para cualquier reajuste
de `α, T, σ, η, u, j` dentro de las desigualdades leídas (PARCIAL en la altura de `m`, tomada de 16).

## Qué queda probado
- La minimalidad de `j` (y de `g = 2^{j+1}`) dentro de `choose_depth`, §3 bis.
- (a)–(e) arriba, como cuentas sobre los enunciados de `Budget`, `choose_width` y `tune` leídos línea por línea.
- Que `b` no es un parámetro elegido en `Arc`/`ScaleCB`, sino una cota universal `b ≤ 3`.
- Que el piso de `1/η` dentro de estas desigualdades es polinomial en `1/δ` y lineal en `g`: reajustar
  `α, T, σ, η, u` no baja `tilt_window` por debajo de la altura de `δ` y `g`.

## Qué no
- Si la forma `g = 2^{d+1}` con tasa `l/(100H)` es forzada por `RowBound`/`momentCost` (no leídos). Lo mismo para `m`.
- Que la lista de §2 sea completa aguas abajo (`total_uniform`, `sender_range`, `eventually_sampling` sin leer).
- El `b` del frente 01: no localizado.
- Las cotas de (d) son sobre el enunciado de `choose_width` (peor caso `k = 2AL`, `w = kη`), no sobre lo que el
  argumento necesita de verdad: un enunciado más fino podría admitir `η` mayor.
- Alturas de `δ` y `g`, y la forma de `tilt_window`: tomadas de 16, sin releer.

## Primer paso que falla o falta
Leer `Ent.momentCost` y `RowBound` para saber si `g = 2^{d+1}` con tasa `l/(100H)` es forzado; y los cuerpos de
`total_uniform`, `sender_range` y `eventually_sampling`, para que la lista de §2 sea completa.

## Siguiente paso concreto
1. Escribir la desigualdad de `RowBound l D δ a L g` y ver si admite `g` con exponente menor que `H/l`.
2. Leer dónde se usa `Budget.many` para ver si el 12 de `u` tiene margen (afecta a `pattern_uniform`, cuello `exp₄`).
3. Localizar el `b` del frente 01 en su informe y confrontarlo con `b ≤ 3`.

ESTADO: PARCIAL — `T` de Howe no es óptimo (ínfimo `2·10⁴·log(2000A/δ)`, probado; 02 lo alcanza salvo factor 2), `u`, `η`, `σ` son óptimos salvo constantes, `g` es mínimo dentro de `choose_depth`, `b` no se elige; la lista de desigualdades no está completa aguas abajo.
