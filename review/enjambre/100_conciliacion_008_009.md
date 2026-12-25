# Encargo 100 · Conciliación de las dos tablas de umbrales de Part008 y Part009

24/12/2026. Un agente (`claude-fable-5-2`), sin subagentes. **Sin gate.** Tandas 5 a 8, objetivo `17442acd`.
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura). Estaban las dos tablas: `22_…_a.md` (lector a,
`claude-fable-5-2`) y `23_…_b.md` (lector b, `claude-opus-5-6`). Todo es lectura de código: **no es un teorema**.
Sin cómputo: no hay script. Ya existe una conciliación global (`45_conciliacion_de_umbrales.md`); no la usé para
decidir nada y no la contradigo en este rango (su última línea: ninguna fila con altura supera `exp₄`).

## Primero lo malo

- **Filas `> exp₄` (con los recortes 02 y 03): ninguna.** Las dos tablas coinciden y lo releí en el Lean para los
  dos cuellos.
- **Filas SIN DECIDIR: ninguna** en ninguna de las dos tablas, y ninguna después de conciliar.
- **Condición que sostiene lo anterior (no es una fila):** el proyecto compilado en `~/howe82` trae el
  `choose_sparse` **original** (leído, Part009:1142–1160: `d = 4000A/δ`, `α = δ/(20000d)`). Con ese `α`,
  `T = 2δ/α = 40000d = 1,6·10⁸·A/δ` (Part009:1799), de altura 2, y cuatro filas son `exp₅`: 008:1033 (por su peor
  llamada), 009:1834, 009:1890 y 009:1904. Los dos lectores lo dicen; la altura `exp₄` de esas filas **vale sólo
  con el recorte 02**, que no está en `~/howe82` (no hay ahí `Sparse02` ni `Flat03`). En la segunda pasada leí el
  recorte en `review/enjambre/_gate_lean/Sparse02.lean` (§3bis): da `T = 40000·log(1+4000A/δ)`, de altura 1.

## 1. Conteo

| | Part008 | Part009 | Total |
|---|---|---|---|
| `grep -c "∀ᶠ"` (corrido por mí) | 28 | 11 | 39 |
| filas de la tabla a | 28 | 11 | 39 |
| filas de la tabla b | 28 | 11 | 39 |

Coinciden. Hay una aparición por línea (cotejé las 39 líneas del `grep -n` contra las dos tablas: mismas líneas,
mismos lemas). Las líneas 1902 y 1904 son dos filtros del mismo enunciado (`choose`); las dos tablas las separan.

## 2. Discrepancias de altura

**Ninguna.** Las 39 filas tienen la misma altura en a y en b: 8 en `exp₄`, 14 en `exp₃`, 17 en `≤ exp₂`. También
coinciden el P/D de cada fila y la única fila fuera del camino a `target` (008:1073, `M_pos_uniform`: `grep -w`
mío en Part000–036 da 0 usos fuera de su declaración).

Diferencias que **no** son de altura, decididas con el Lean:

| Punto | a | b | Decisión (leído) |
|---|---|---|---|
| Filas que suben a `exp₅` sin 02 | tres (1834, 1890, 1904) | cuatro (más 008:1033) | **Cuatro**, con la convención que usan los dos (altura de un lema genérico = máximo sobre sus llamadas): la llamada de Part009:1845 pasa el `η` de `choose_width`. Es conteo, no altura. |
| Último campo de `gap_window` | `L^u` | `L^{u+1}` | El enunciado dice `L^u` con `u` parámetro local (1776–1781); `parameter_window` lo llama con `v` (1845) y `choose` con `v = u+1` (1907). Los dos dicen lo mismo; `half_cutoff (10·u) 1` local es `10(u+1)` global. Altura 1 en ambos casos. |
| `X` de `cutoff_large` en `support_decay` | `(u+1+N)/0,03` | `(u+12)/0,03` | Línea 1392: `(C+N)/(1−97/100)`, con `C = u+1` y `N ∈ {N'+1, N'+3}` (línea 1408). Mismo objeto; altura 1. |
| `linear_exp` dentro o fuera de `choose_budget` | fila propia, `≤ exp₂` | ídem, y nota la diferencia con 16 | Coinciden entre sí. |

## 3. Relectura propia de las filas que deciden

No había filas SIN DECIDIR. Releí en el Lean las que fijan el máximo y las tres que el lector a marcó como dudosas.

- **008:946 `sender_log_small C ε`** (cuello). Filtro leído (949): `log L ≥ max(2C/ε, 1)`, `raw L 24 ≥ 2`, `L > 0`.
  Única llamada (1343): `C = (C:ℕ)`, `ε = δ/200`; en el camino `C = v = u+1`. Cuenta: `log L ≥ 400(u+1)/δ`;
  `u` altura 1, `1/δ` altura 2 ⇒ el producto es de altura 2 ⇒ `L ≥ exp(altura 2)` = altura 3 ⇒ `n = e^L ≥ exp₄`.
- **008:1033 `tilt_window A η`** (cuello). Filtro leído (1039): `log_power_large 56 (6A/η)`, que es
  `log L ≥ max(6A/η, 1)` (Part003:994–998). Llamadas (`grep -w`): 008:1054 (`η = e^{−R}/480` con `R = log 16`, y
  `η = 1/2`: absolutas), 009:1845 (`η` de `choose_width`), Part013:28 (`ρ`). Cuenta con `choose_width` (1799–1802):
  `y = δ/(200(e^T+g))`, `η = y/(4A)`, así que `6A/η = 4800·A²·(e^T+g)/δ`. Con 02 (`T` altura 1, dado por bueno de
  16 y del gate 48): `e^T`, `g`, `1/δ` altura 2 ⇒ `6A/η` altura 2 ⇒ `n ≥ exp₄`. Sin 02: `e^T` altura 3 ⇒ `exp₅`.
- **009:1176 `eventually_poly A u`**. Filtro leído (1178–1179): `L ≥ 1` y `L ≥ e(2A+1)^u + 1`. `u` altura 1 ⇒
  `(2A+1)^u` altura 2 ⇒ `n ≥ exp₃`. Compara con `L`, no con `log L`: no llega a `exp₄`.
- **008:1948 `many_regular C`**. Filtro leído (1951–1952): `log L ≥ max(2C, 1)`, `senders ≥ 6`. Llamadas (2018):
  `C` de `mid_uniform` (= `4 + 4B + δ` según las dos tablas; no releí esa línea del cuerpo) y `δ + 16A`. `δ` entra
  sumando; `A`, `B` son polinomios en `C` (altura 0) ⇒ `log L ≥ poly(C)` ⇒ `≤ exp₂`.
- **008:885, 892, 916, 928, 940; 009:1164**: releídos enteros; los umbrales son los que dan las dos tablas.
  Llamadas a `log_power` fuera del rango vistas por `grep -w`: Part012:233 (`20000A/ξ`, altura 1), 282 (`24/ξ`),
  963–964 (`2/σ`), Part013:218 (`4/δ`): ninguna pasa de altura 2 con las alturas de 16.

## 3bis. Segunda pasada (tras el corte de la sesión): el resto de las filas y el recorte 02

Releí en el Lean el enunciado y la línea `filter_upwards` de **las 39 filas** (antes eran 12). Cada una usa
exactamente los filtros que listan las dos tablas; no apareció ningún filtro que alguna omitiera. Lo que cambia de
«dado por bueno» a «leído»:

- 008:1049 `moment_window`: `η = e^{−R}/480`, `tilt_window` con `η` y con `1/2`, `senders ≥ (32/η)²` (1052–1056).
  Sus dos llamadas (1076, 1169) usan `R = log 16`: absoluto.
- 008:1086 `normalizer`: `senders_large 1 ((2+N)/(1−4/5))`, `senders_upper`, `L ≥ 36`, `senders ≥ 3`.
  008:1108 `norm_power`: `normalizer (2+(N+1))`, `log_count`, `L ≥ 128`. Sin parámetros de altura > 0.
- 008:1137 `prior_window`: `L ≥ (100/δ)²` (1138). 008:1188 `sender_range`: `senders ≥ 12+2g` (1190).
  008:1177 `demand_range`: `tol A L ≥ 1`. 008:1153, 1165: un solo filtro cada una (`norm_power`, `moment_window`).
- 008:1319 `linear_log`: `log_power 1 (C/δ)`; 1326 y 1332 lo llaman con `N` y con `2`. 008:1340: `sender_log_small`
  con `ε = δ/200` y `L > 1`. 008:1356: `pattern_uniform`, `norm_power`, `δL ≥ 200`, `exp_senders (δ/100)`,
  `exp_linear (δ/2) N`.
- 008:1390: `cutoff_large hA 1 ((C+N)/(1−97/100))`. 008:1400: `L ≥ 768`, `log_count`, `norm_power`,
  `senders_upper`, `senders_large 1 ((2+(N+1))/0,03)`, `support_decay` dos veces.
- 008:1965 `arc_loss_small`: `normalizer 1`, `L ≥ 2/ε`, `senders ≥ 2C/ε` con `C = 432·384³ + 13824(g+4)`.
  008:1992: `senders_upper`, `log_power 1 (100/δ)`, `log L ≥ 1`, `δL ≥ 20`. 008:2013: `C := 4 + 4D + δ`,
  `many_regular C`, `many_regular (δ+16A)`, `senders_upper`, `L ≥ 5`, `log L ≥ 4` (confirma lo que en §3 no había
  releído). 008:2046: `near_uniform`, `mid_uniform`, `arc_loss_small (δ/(200A)) g`, `δL ≥ 20`, `log_power 1 (8N/δ)`.
- 009:653: `L ≥ 4`, `prior_window`, `integrated_uniform … g (N+1)`, `restoration_uniform … (N+1) v`,
  `tail_uniform (N+1) v`, `row_uniform (N+1)`. 009:1760: `log_power p (C/σ)`. 009:1767: `cutoff_large hA p (2C+2)`.
  009:1890: `sender_range g`, `demand_range`, `counts`, `parameter_window`, `total_uniform`. 009:1902/1904:
  `choose_budget` y `uniform … (u+1) N`, sin filtro propio.

**Recorte 02, leído** (`review/enjambre/_gate_lean/Sparse02.lean`, líneas 5–15, `choose_sparse_log`):
`d = log(1 + 4000A/δ)`, `α = δ/(20000d)`, y la línea 15 prueba `2δ/α = 40000·d`. Cuenta: `1/δ` altura 2 ⇒ `d` altura
1 ⇒ `T = 2δ/α = 40000·log(1+4000A/δ)` altura 1 ⇒ `e^T = (1+4000A/δ)^{40000}` altura 2 (polinomio en `1/δ`), como dice
el lector b. Entonces `6A/η = 4800A²(e^T+g)/δ` es de altura 2 y 008:1033, 009:1834, 1890 y 1904 quedan en `exp₄`.
Que ese recorte compila hasta el teorema final lo dicen los informes 15 y 38 (última línea de cada uno, leída); no
lo recompilé. `1/α = 20000d/δ` sigue de altura 2, así que `L ≥ 2/α` en 009:1191 no cambia (`exp₃`).

## 4. Tabla única del rango (39 filas)

«Los dos» = a y b dan la misma altura. «+ yo» = releí el filtro en la primera pasada con la cuenta escrita (§3).
Tras la segunda pasada (§3bis) las 39 filas tienen además el filtro releído por mí. Alturas en `n`, con los
recortes 02 y 03 y las alturas de parámetros del informe 16 (gate 48).

| Archivo:línea | Lema | Altura acordada | Decidió | Camino |
|---|---|---|---|---|
| 008:885 | `log_power` | `exp₃` | los dos + yo | sí |
| 008:892 | `cutoff_large` | `≤ exp₂` | los dos + yo | sí |
| 008:916 | `senders_large` | `≤ exp₂` | los dos + yo | sí |
| 008:928 | `senders_upper` | `≤ exp₂` | los dos + yo | sí |
| 008:940 | `log_count` | `≤ exp₂` | los dos + yo | sí |
| 008:946 | `sender_log_small` | **`exp₄`** | los dos + yo | sí |
| 008:1033 | `tilt_window` | **`exp₄`** (`exp₅` sin 02) | los dos + yo | sí |
| 008:1049 | `moment_window` | `≤ exp₂` | los dos | sí |
| 008:1073 | `M_pos_uniform` | `≤ exp₂` | los dos | **no** (0 usos) |
| 008:1086 | `normalizer` | `≤ exp₂` | los dos | sí |
| 008:1108 | `norm_power` | `≤ exp₂` | los dos | sí |
| 008:1137 | `prior_window` | `exp₃` | los dos | sí |
| 008:1153 | `row_uniform` | `≤ exp₂` | los dos | sí |
| 008:1165 | `counts` | `≤ exp₂` | los dos | sí |
| 008:1177 | `demand_range` | `≤ exp₂` | los dos | sí |
| 008:1188 | `sender_range` | `exp₃` | los dos | sí |
| 008:1319 | `linear_log` | `exp₃` | los dos | sí |
| 008:1326 | `exp_linear` | `exp₃` | los dos | sí |
| 008:1332 | `exp_senders` | `exp₃` | los dos | sí |
| 008:1340 | `pattern_uniform` | **`exp₄`** | los dos + yo (por 946) | sí |
| 008:1356 | `restoration_uniform` | **`exp₄`** | los dos | sí |
| 008:1390 | `support_decay` | `≤ exp₂` | los dos | sí |
| 008:1400 | `tail_uniform` | `≤ exp₂` | los dos | sí |
| 008:1948 | `many_regular` | `≤ exp₂` | los dos + yo | sí |
| 008:1965 | `arc_loss_small` | `exp₃` | los dos | sí |
| 008:1992 | `near_uniform` | `exp₃` | los dos | sí |
| 008:2013 | `mid_uniform` | `≤ exp₂` | los dos | sí |
| 008:2046 | `integrated_uniform` | `exp₃` | los dos | sí |
| 009:653 | `total_uniform` | **`exp₄`** | los dos | sí |
| 009:1164 | `linear_exp` | `≤ exp₂` | los dos + yo | sí |
| 009:1176 | `eventually_poly` | `exp₃` | los dos + yo | sí |
| 009:1191 | `choose_budget` | `exp₃` | los dos | sí |
| 009:1760 | `dominates_log` | `exp₃` | los dos | sí |
| 009:1767 | `half_cutoff` | `≤ exp₂` | los dos | sí |
| 009:1776 | `gap_window` | `exp₃` | los dos | sí |
| 009:1834 | `parameter_window` | **`exp₄`** (`exp₅` sin 02) | los dos + yo (por 1033) | sí |
| 009:1890 | `uniform` | **`exp₄`** (`exp₅` sin 02) | los dos | sí |
| 009:1902 | `choose`, filtro de `Budget` | `exp₃` | los dos | sí |
| 009:1904 | `choose`, filtro de `Ready` | **`exp₄`** (`exp₅` sin 02) | los dos | sí |

Resumen: `exp₄` = 8, `exp₃` = 14, `≤ exp₂` = 17; `8 + 14 + 17 = 39`. `> exp₄` = 0. SIN DECIDIR = 0.

## Qué queda probado

Nada sube a teorema. Como lectura: (i) PROBADO en el sentido del criterio del encargo, y sólo en ese: las 39 filas
tienen altura acordada por dos lectores de modelos distintos que no se vieron, sin ninguna discrepancia de altura, y
ninguna supera `exp₄` con 02 y 03; (ii) los dos cuellos primitivos del rango son `tilt_window` (008:1033, con `η`) y
`sender_log_small` (008:946, con `(u+1)/δ`), filtros releídos por mí.

## Qué no

- **Dado por bueno:** las alturas de los parámetros `u`, `1/ξ`, `m`, `1/δ`, `g`, `1/ρ` y de `A`, `D` (informe 16;
  gate 48, de un agente); el recorte 03 (no leí `Flat03`); el tramo `construct_sample → target`; que 02 y 03
  compilan juntos (informes 15 y 38).
- **Leído por mí en la fuente:** enunciado y `filter_upwards` de las 39 filas; enteros, Part008:880–960, 1033–1046,
  1946–1960, Part009:1142–1200, 1774–1850, 1886–1909, Part003:994–998; `Sparse02.lean`:5–15; y las líneas de llamada
  que da `grep -w` de 20 lemas del rango en Part000–036. De las pruebas largas leí el filtro, no el cálculo: alcanza
  para la altura (el umbral es el filtro), no para auditar la prueba, que ya compila.
- Los dos lectores comparten convenciones y la tabla de alturas de 16: el acuerdo no es independiente en eso.
- Sin compilar con 02 y 03 juntos (eso es del encargo 38).

## Primer paso que falla o falta

En el rango no falla ninguno con 02 aplicado. **En el código tal como compila en `~/howe82` (sin 02), la primera
fila que supera `exp₄` es 008:1033 llamada desde 009:1845**, por `T = 1,6·10⁸·A/δ`.

## Siguiente paso concreto

Hecho en la segunda pasada: `Sparse02` deja `T` de altura 1 (§3bis). Queda, para bajar de `exp₄`, atacar a la vez `tilt_window` con `η` y
`sender_log_small` con `(u+1)/δ`: los dos piden `log L ≥` altura 2 y ninguno solo baja el rango.

ESTADO: PROBADO — 39 filas en las dos tablas y en el `grep` (28 + 11), 0 discrepancias de altura, 0 SIN DECIDIR y ninguna por encima de `exp₄` (8 en `exp₄`, 14 en `exp₃`, 17 en `≤ exp₂`), condicionado a los recortes 02 y 03 y a las alturas del informe 16; sin 02, cuatro filas (008:1033, 009:1834, 1890, 1904) son `exp₅`.
