# Encargo 22 · Tabla de umbrales: Part008 y Part009 (lector a)

24/12/2026. Un agente (`claude-fable-5-2`), sin subagentes. **Sin gate.** Tanda 3, objetivo `17442acd`.
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura; nada editado ni recompilado). No abrí ningún otro
informe `2x_…`/`3x_…`. Todo es lectura de código: nada de esto es un teorema. Sin cómputo: no hay script.

**Conteo.** `grep -c "∀ᶠ"`: Part008 = 28, Part009 = 11, total 39. **Coincide** con lo esperado. La tabla tiene 39 filas.

## Convenciones

- `L = log n` (leído: Part017:547–550, `Post.parameters` se evalúa en `log (n:ℝ)`). Todos los filtros del rango
  corren sobre `L : ℝ in atTop`; ninguno corre sobre `n`, `k` u otra variable.
- Alturas de los parámetros: las de la tabla §1 del informe 16, columna «02 + 03»: `1/ξ`, `u`, `T` altura 1;
  `m`, `1/δ`, `1/α`, `g`, `e^T`, `1/η`, `1/σ_w`, `1/ρ` altura 2. `A ≍ C` y `D` son polinomios en `C` (altura 0, `≤ O(X)`);
  `spaceRate D = 2D log 2` (leído, Part014:1498). `N` es absoluto: `ScaleCB.choose … m 7` (Part014:1541) y de ahí
  `N+1`, `N+3`… en las llamadas internas.
- Regla de traducción: «`L ≥ poly(Q)·polylog`» con `Q` de altura `k` da `n` de altura `k+1`; «`log L ≥ Q`» da `k+2`.
  «`≤ exp₂`» incluye los umbrales con constantes absolutas o polinomios en `C`.
- Los filtros genéricos (`log_power`, `tilt_window`, …) no tienen altura propia: la fila da el **máximo sobre las
  llamadas que encontré con `grep -w` en Part000–036**, y dice cuál llamada lo alcanza.
- «Primitivo» = la prueba termina en `eventually_ge_atTop`, `raw_tendsto`, `tendsto_log_atTop`,
  `log_power_large`, `senders_tendsto` o `tendsto_exp_div_pow_atTop`. Donde el límite es no constructivo
  (`raw_tendsto p`: `L/(log L)^p ≥ X`) leo la escala mínima `L ≍ X·(log X)^p`, que no cambia la altura.
- **Camino a `target`:** `ScaleCB.choose` (Part009:1899) ← `Post.parameters` (Part014:1541) ← `construct_sample`
  (Part017:550). El tramo `construct_sample → target` (Part036:261) lo tomo del informe 16; no lo rehice.

## Primero lo malo

**Filas `> exp₄` (con los recortes 02 y 03 aplicados): ninguna.**

**Filas SIN DECIDIR: ninguna.**

**Salvedad que no es una fila, pero hay que decirla:** el código compilado en `~/howe82` trae el `choose_sparse`
original (Part009:1142–1160, leído: `d = 4000A/δ`, `α = δ/(20000d)`, o sea `T = 2δ/α = 1,6·10⁸·A/δ`). Con ese
`α`, `e^T` es de altura 3 y las filas 36, 37 y 39 (`parameter_window`, `uniform`, `choose`, por `tilt_window` con
`η = δ/(800A(e^T+g))`) piden `log L ≥ 6A/η`, es decir `n ≥ exp₅`. La clasificación `exp₄` de esas tres filas **vale
sólo con el recorte 02**, como pide el encargo; coincide con la columna «solo 03» del informe 16.

**Filas en `exp₄` (8), todas en el camino a `target`.** Son dos cuellos primitivos y sus derivados:

| Cuello | Filas | Cuenta |
|---|---|---|
| `tilt_window` (P008:1033) llamado con `η` | 7, 36, 37, 39 | filtro `log_power_large 56 (6A/η)` = `log L ≥ max(6A/η, 1)` (Part003:994–998); `1/η = 800A(e^T+g)/δ`, altura 2 ⇒ `n ≥ exp₂(altura 2) = exp₄`. También con `ρ` desde `envelope` (Part013:28), fuera de mi rango. |
| `sender_log_small` (P008:946) con `C = u+1`, `ε = δ/200` | 6, 20, 21, 29, 37, 39 | filtro `log L ≥ max(2C/ε, 1) = 400(u+1)/δ`; `(u+1)/δ` altura 2 ⇒ `exp₄`. |

En los dos la altura no es artefacto de la prueba: el enunciado mismo pide `(log L)^{56} ≳ A/η` y `(log L)^{23} ≳ C/ε`
(porque `tol/senders ≍ A/(log L)^{56}` y `senders ≍ L/(log L)^{24}`); la raíz 56-ésima o 23-ésima no baja la altura.

## Tabla (39 filas)

Columnas: nº · archivo:línea · lema · condición · umbral leído en la prueba · P/D (primitivo/derivado, con de quién)
· altura en `n` · camino a `target`.

### Part008 (28)

| # | Línea | Lema | Condición «para todo `L` grande» | Umbral leído (parámetros) | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|
| 1 | 885 | `log_power p X` | `X(log L)^p ≤ L` | `raw_tendsto p ≥ X`, `log L > 0`: `L ≳ X(log X)^p`. Mayor `X` llamado: `130/δ`, `64/σ_w` (P009:1780), `2/σ_f` (Part012:963–964), `4/δ` (Part013:218), `100/δ`, `64/δ` (P008:1995, 2057): altura 2 | P | `exp₃` | sí (filas 2, 3, 17, 26, 28, 33) |
| 2 | 892 | `cutoff_large A p X` | `X(log L)^p ≤ cutoff A L` | `log_power (p+325) (20·max(X,1))` en `A·L`; `L>0`; `log L ≥ 1`. Mayor `X`: `(u+1+N)/0,03` (fila 22), `20(u+1)+2` (fila 34): altura 1 | D (1) | `≤ exp₂` | sí |
| 3 | 916 | `senders_large p X` | `X(log L)^p + 3 ≤ senders L` | `log_power (p+24) (X+3)`, `log L ≥ 1`. Llamadas: `X = 5(2+N)`, `(N+3)/0,03`, `N` absoluto | D (1) | `≤ exp₂` | sí (10, 23) |
| 4 | 928 | `senders_upper` | `senders L ≤ L` | `raw L 24 ≥ 2`, `log L ≥ 2`, `L > 0`: absoluto | P | `≤ exp₂` | sí |
| 5 | 940 | `log_count A` | `2AL ≤ L²` | `L ≥ 2A` | P | `≤ exp₂` | sí (11, 23; Part012:282) |
| 6 | 946 | `sender_log_small C ε` | `senders L·(C log L) ≤ εL` | `raw L 24 ≥ 2`; **`log L ≥ max(2C/ε, 1)`**; `L>0`. Única llamada: fila 20, `C = u+1`, `ε = δ/200` ⇒ `log L ≥ 400(u+1)/δ` (altura 2) | P | **`exp₄`** | sí |
| 7 | 1033 | `tilt_window A η` | `∀h, |h − senders/2| ≤ 3tol ⇒ |2h/senders − 1| ≤ η` | `L>0`, `log L>0`, **`log L ≥ max(6A/η, 1)`**. Llamadas: `η` de `choose_width` (P009:1845, altura 2); `ρ` (Part013:28, altura 2); `η = 1/7680` y `1/2` (fila 8, absoluto) | P | **`exp₄`** | sí |
| 8 | 1049 | `moment_window A R` | `¼ ≤ h/senders ≤ ¾` y `240(|2h/senders−1| + 32/√senders) ≤ e^{−R}` | `tilt_window` con `η = e^{−R}/480` y con `½`; `senders ≥ (32/η)²`. Sólo se llama con `R = log 16` (filas 9, 14): `log L ≥ 46080A` | D (7) | `≤ exp₂` | sí (14) |
| 9 | 1073 | `M_pos_uniform A` | `‖Angle.M …‖ ≤ ((97/100)³)^l/16` | `moment_window (log 16)`, `senders ≥ 2` | D (8) | `≤ exp₂` | **no**: 0 usos en Part000–036 (`grep -w`) |
| 10 | 1086 | `normalizer N` | `36√senders·(4/5)^{senders−3} ≤ 1/L^N` | `senders_large 1 (5(2+N))`, `senders_upper`, `L ≥ 36`, `senders ≥ 3`; `N ∈ {1, 11}` | D (3, 4) | `≤ exp₂` | sí (11, 25) |
| 11 | 1108 | `norm_power A N` | `(1+x)^k ≤ 2` y `k·x·(1+x)^k·64 ≤ 1/L^N` para `k ≤ 2AL`, `x ≤` pérdida | `normalizer (N+3)`, `log_count A`, `L ≥ 128` | D (5, 10) | `≤ exp₂` | sí (13, 21, 23) |
| 12 | 1137 | `prior_window δ` | `e^{−√L} ≤ P ⇒ 0 < P ∧ P⁻¹ ≤ e^{δL/100}` | `L ≥ (100/δ)²` (altura 2) | P | `exp₃` | sí (29) |
| 13 | 1153 | `row_uniform A N` | `rowError (senders L) k u ≤ 1/L^N` | `norm_power A N` | D (11) | `≤ exp₂` | sí (29) |
| 14 | 1165 | `counts A` | cotas de fila con `1/16` | `moment_window (log 16)`, `senders > 0` | D (8) | `≤ exp₂` | sí (37) |
| 15 | 1177 | `demand_range A` | `|h−senders/2| ≤ 1+tol ⇒ ≤ 3tol` | `tol A L ≥ 1` (`raw_tendsto 80` en `A·L`): absoluto | P | `≤ exp₂` | sí (37) |
| 16 | 1188 | `sender_range g` | `12 ≤ senders` y `g < n`, `2(b+1+g) ≤ senders` | `senders L ≥ 12 + 2g`: `L ≳ g·(log g)^{24}` (altura 2) | P | `exp₃` | sí (37) |
| 17 | 1319 | `linear_log δ C` | `C log L ≤ δL` | `log_power 1 (C/δ)`; llamadas con `δ/2`, `δ/100`, `δ/4`, `C ≤ N` | D (1) | `exp₃` | sí (18, 19) |
| 18 | 1326 | `exp_linear δ N` | `e^{−δL} ≤ 1/L^N` | `linear_log δ N`, `L>0` | D (17) | `exp₃` | sí (21; Part013:218) |
| 19 | 1332 | `exp_senders δ` | `senders L + 1 ≤ e^{δL}` | `linear_log δ 2`, `senders_upper`, `L ≥ 2`; se llama con `δ/100` | D (4, 17) | `exp₃` | sí (21) |
| 20 | 1340 | `pattern_uniform δ C` | `v·d^n·v^s ≤ e^{δL/100}` para `v ≤ e^{δL/1000}`, `d ≤ L^C`, `n ≤ senders`, `s ≤ 3` | `sender_log_small C (δ/200)`, `L > 1`; `C = v = u+1` | D (6) | **`exp₄`** | sí (21) |
| 21 | 1356 | `restoration_uniform A δ N C` | término de restauración `≤ 1/L^N` | `pattern_uniform δ C`, `norm_power A N`, `δL ≥ 200`, `exp_senders (δ/100)`, `exp_linear (δ/2) N` | D (20, 11, 19, 18) | **`exp₄`** (por 20; el resto `exp₃`) | sí (29) |
| 22 | 1390 | `support_decay A C N` | `d·x^{cutoff} ≤ 1/L^N` para `d ≤ L^C`, `x ≤ 0,97` | `cutoff_large A 1 ((C+N)/0,03)`, `L>0`; `C = u+1` (altura 1) | D (2) | `≤ exp₂` | sí (23) |
| 23 | 1400 | `tail_uniform A N C` | cola de soporte `≤ 1/L^N` | `L ≥ 768`, `log_count`, `norm_power A N`, `senders_upper`, `senders_large 1 ((N+3)/0,03)`, `support_decay` ×2 | D (5, 11, 4, 3, 22) | `≤ exp₂` | sí (29) |
| 24 | 1948 | `many_regular C` | `C·L·log L ≤ n(log L)^{27}` si `senders ≤ n+3` | `L>0`, `log L>0`, `log L ≥ max(2C, 1)`, `senders ≥ 6`. Llamadas (fila 27): `C = 4 + 4·spaceRate D + δ` y `δ + 16A`: polinomio en `C` | P | `≤ exp₂` | sí (27) |
| 25 | 1965 | `arc_loss_small ε g` | `Arc.loss (senders L) d ≤ ε` para `d ≤ g+4` | `normalizer 1`, `L ≥ 2/ε`, `senders ≥ 2(432·384³ + 13824(g+4))/ε`; `ε = δ/(200A)`: `L ≳ (gA/δ)·polylog` (altura 2) | P (+10) | `exp₃` | sí (28) |
| 26 | 1992 | `near_uniform δ` | `radiusX … ≤ e^{−δL/4}` | `senders_upper`, `log_power 1 (100/δ)`, `L>0`, `log L ≥ 1`, `δL ≥ 20` | D (4, 1) | `exp₃` | sí (28) |
| 27 | 2013 | `mid_uniform A δ D` | `radiusY …·(5√senders)^k ≤ e^{−δL/4}` | `many_regular` ×2, `senders_upper`, `L ≥ 5`, `log L ≥ 4`; `D := spaceRate D` | D (24, 4) | `≤ exp₂` | sí (28) |
| 28 | 2046 | `integrated_uniform A δ D g N` | `(radiusX·e^{k·loss} + radiusY·…)/P ≤ 1/L^N` | `near_uniform δ`, `mid_uniform`, `arc_loss_small (δ/(200A)) g`, `δL ≥ 20`, `log_power 1 (8N/δ)`, `L>0` | D (26, 27, 25, 1) | `exp₃` | sí (29) |

### Part009 (11)

| # | Línea | Lema | Condición «para todo `L` grande» | Umbral leído (parámetros) | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|
| 29 | 653 | `total_uniform A δ B g v N` | `∀R ≥ 64(log L)^{27}`, `Total A δ B L R g v N` | `L ≥ 4`, `prior_window δ`, `integrated_uniform … g (N+1)`, `restoration_uniform … (N+1) v`, `tail_uniform`, `row_uniform` | D (12, 28, 21, 23, 13) | **`exp₄`** (por 21) | sí (37) |
| 30 | 1164 | `linear_exp ξ B` | `B·L ≤ e^{ξL/100}` | `ξL/100 > 0`; `e^y/y ≥ 100B/ξ` con `y = ξL/100` (`tendsto_exp_div_pow_atTop 1`): `L ≳ (100/ξ)·log(B/ξ)`. Llamada: `ξ/8`, `B = 2A+1` (altura 1) | P | `≤ exp₂` | sí (32) |
| 31 | 1176 | `eventually_poly A u` | `e(2AL+1)^u + 1 ≤ L^{u+1}` | `L ≥ 1`, `L ≥ e(2A+1)^u + 1`: exponencial de `u` (altura 1) ⇒ `L` de altura 2. El enunciado lo necesita: `L ≳ e(2A)^u` | P | `exp₃` | sí (32) |
| 32 | 1191 | `choose_budget` | `∃α u`, `Budget A ξ δ L g u ⌊αL⌋` | `L ≥ 1`, `L ≥ 2/α` (altura 2, con o sin 02), `linear_exp ξ (2A+1)`, `eventually_poly A u`; `u ≥ (12A+2ξ)/ξ` por `exists_nat_ge` | D (30, 31) + P | `exp₃` | sí (38) |
| 33 | 1760 | `dominates_log σ C p` | `C(log L)^p ≤ σL` | `log_power p (C/σ)`. Llamadas (fila 35): `(δ, 130, 27)`, `(σ_w, 64, 27)`: altura 2 | D (1) | `exp₃` | sí (35) |
| 34 | 1767 | `half_cutoff A C p` | `C(log L)^p ≤ ⌊cutoff/2⌋` | `cutoff_large A p (2C+2)`, `log L ≥ 1`. Llamadas: `(1300, 27)`, `(10(u+1), 1)`: altura 1 | D (2) | `≤ exp₂` | sí (35) |
| 35 | 1776 | `gap_window A δ σ u` | `20 ≤ δL`, `2(R₀+1) ≤ δL`, `R₀ ≤ σL`, `20(R₀+1) ≤ cutoff/2`, `L^u ≤ e^{(cutoff/2)/10}`; `R₀ = 64(log L)^{27}` | `dominates_log` ×2, `half_cutoff` ×2, `log L ≥ 1`, `L>0`; `σ = σ_w` | D (33, 34) | `exp₃` | sí (36) |
| 36 | 1834 | `parameter_window` | `∃T σ`, `innerRadius L ≤ σL ∧ Parameters …` | `gap_window A δ σ v`, **`tilt_window A η`** con `(T, σ, η)` de `choose_width` (1799–1802) | D (35, 7) | **`exp₄`** con 02 (`exp₅` sin 02, ver arriba) | sí (37) |
| 37 | 1890 | `uniform` | `∃W η₀`, `Ready A δ α B W η₀ L g v N` | `sender_range g`, `demand_range`, `counts`, `parameter_window`, `total_uniform` | D (16, 15, 14, 36, 29) | **`exp₄`** (por 36 y por 29) | sí (39) |
| 38 | 1902 | `choose`, primer filtro del enunciado | `Budget A ξ δ L m u ⌊αL⌋` | es `choose_budget` (1906) con `δ = ξ/100/(m+1)` | D (32) | `exp₃` | sí (Part014:1541, 1546 `hb`) |
| 39 | 1904 | `choose`, segundo filtro | `∀g > 0, ∃W η₀`, `Ready A δ α B W η₀ L g (u+1) N` | es `uniform … (u+1) N` (1907) | D (37) | **`exp₄`** | sí (Part014:1543, 1546 `hw`) |

**Resumen por altura (39 filas):** `exp₄` = 8 (filas 6, 7, 20, 21, 29, 36, 37, 39); `exp₃` = 14 (1, 12, 16, 17, 18,
19, 25, 26, 28, 31, 32, 33, 35, 38); `≤ exp₂` = 17 (2, 3, 4, 5, 8, 9, 10, 11, 13, 14, 15, 22, 23, 24, 27, 30, 34).
`8 + 14 + 17 = 39`. `> exp₄`: 0. SIN DECIDIR: 0. Fuera del camino a `target`: 1 (fila 9).

## Qué queda probado

Nada sube a PROBADO: es una tabla de lectura. Como **lectura hecha en la fuente** (enunciado y cuerpo de cada lema):

- Las 39 apariciones, sin saltear ninguna; para cada una el filtro primitivo del que sale.
- En mi rango hay exactamente dos primitivos que piden `log L ≥ (altura 2)`: `tilt_window` (1033) y
  `sender_log_small` (946). Todo otro primitivo del rango pide `L ≥ (a lo sumo altura 2)` o `log L ≥ poly(C)`.
- `M_pos_uniform` no tiene usos en el proyecto.
- `eventually_poly` es el único lugar del rango con una exponencial de un parámetro (`(2A+1)^u`), y `u` es de altura 1.

## Qué no

- **Dado por bueno, no releído:** las alturas de los parámetros (informe 16 §1), en particular que `u`, `1/ξ` son de
  altura 1 y `m`, `g`, `1/δ`, `1/α`, `1/η`, `1/σ_w`, `1/ρ` de altura 2; que `A` y `D` son `O(X)`; el recorte 02 (no leí
  `Sparse02`) y el 03; el tramo `construct_sample → target`.
- Los parámetros `m`, `g`, `u`, `ρ` salen de existenciales (`eventually_row_bound`, `exists_nat_ge`,
  `eventually_sampling`); las alturas suponen la elección mínima, como en 16.
- Las llamadas a `log_power`, `cutoff_large`, `tilt_window`, `exp_linear`, `senders_upper`, `log_count` desde
  Part012–014 las vi con `grep` (argumentos en la línea de llamada), no leí esos cuerpos enteros. Si alguna de esas
  llamadas pasa un argumento de altura mayor que 2, la fila genérica correspondiente (1, 2, 7, 18) sube; con lo
  que vi (`20000A/ξ`, `24/ξ`, `2/σ_f`, `4/δ`, `ρ`, `(0, 3)`) no pasa.
- No es un teorema que el umbral real del lema sea el del filtro: para los dos cuellos argumenté que el enunciado
  lo necesita salvo raíz; para el resto sólo di la cota superior que da la prueba.

## Primer paso que falla o falta

Ninguna fila del rango falla contra `exp₄` **con el recorte 02 aplicado**. Lo que falta es externo al rango: (a) el
proyecto compilado no tiene 02, y sin él las filas 36, 37, 39 son `exp₅`; (b) las alturas de entrada vienen de 16.

## Siguiente paso concreto

1. Comparar fila por fila con el lector b; los puntos donde espero diferencia: fila 31 (`exp₃` por `(2A+1)^u`),
   fila 24 (`≤ exp₂` sólo si `spaceRate D = O(X)`), y si las filas genéricas 1, 2, 7 se clasifican por su peor llamada.
2. Verificar en `Sparse02` que `T = 2δ/α` queda de altura 1, que es lo único que sostiene las filas 36, 37, 39 en `exp₄`.
3. Los dos cuellos del rango (`tilt_window` con `η`; `sender_log_small` con `(u+1)/δ`) son los de 16; para bajar de
   `exp₄` hay que tocar los dos (más `prior_density` y `tilt_window` con `ρ`, fuera del rango).

ESTADO: PARCIAL — 39 filas leídas (coincide el conteo); con los recortes 02 y 03, 8 quedan en `exp₄` (dos cuellos primitivos: `tilt_window` y `sender_log_small`, y sus derivados), 14 en `exp₃`, 17 en `≤ exp₂`, 0 por encima de `exp₄` y 0 SIN DECIDIR; sin 02, las filas 36, 37 y 39 serían `exp₅`.
