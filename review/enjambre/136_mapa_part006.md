# 136 · Mapa de `Part006.lean`

Autor: Claude Fable 5.2, un agente, **sin gate**. Es un mapa de lectura: no se compiló ni se modificó nada.
Fuente leída: `~/howe82/Conjectures/Erdos/P82/Part006.lean` (2146 líneas; **131 `theorem`**, 42 `def`/`structure`/`abbrev`).
Leído en la fuente: los enunciados citados abajo (con línea). No leído: la mayoría de las pruebas (sólo las de
`loss_bound`, `ratios`, `positive_control`, `comparison`, `concentration`, `tilt_*`, `restrict_fraction`).
Los usos en archivos posteriores salen de `grep` por nombre, sin leer el contexto salvo `Part010:1947`.

## 1. Qué hace el archivo

Es un archivo de **herramientas finitas**, sin asintótica: 18 secciones `Source…` independientes entre sí.
(a) Pérdida de la comparación binomial/Fourier por fila (`Angle.loss`, `rowError`) y paso de estimaciones «crudas» de
tests a la inversión de momentos. (b) Podas tipo Markov de conjuntos y familias (`trim_*`, `eligible_large`), y
álgebra de la norma de operador normalizada `NormLE` (restricción, suma, paso de `sign A` al grafo real).
(c) Condicionamiento sobre leyes finitas (`atom`, `posterior`, leyes iid por palabras, fibras/celdas).
(d) El **tilt exponencial**: optimizador `Optimizer`, ley inclinada, concentración de desviaciones bajo la función de
partición `Z`, y control de grados por fila (`row_bound`, `exception_bound`, `degree_control`).
(e) Empaquetado de familias de clases con norma chica (`ClassBudget`, `paired_families`, `norm_to_each_word`).

## 2. Definiciones y lemas principales (20)

| # | Línea | Nombre | Enunciado en una frase |
|---|---|---|---|
| 1 | 33 | `Angle.loss` | `loss t = 36·√t·(4/5)^(t−3)`. |
| 2 | 39 | `Angle.loss_bound` | Para `¼ ≤ p ≤ ¾`, `pt = h`, `u ≤ r ≤ 3`: `(2p)^u(2(1−p))^(r−u)(4/5)^(t−r)/(2B(p,t,h)) ≤ loss t`. |
| 3 | 18 | `Angle.fair_ratio` | `0 ≤ B(½,t−r,h−u)/B(½,t,h) ≤ 2^r`. |
| 4 | 71 | `Angle.prod_diff` | Si `‖f_j−g_j‖ ≤ δ`, `‖g_j‖ ≤ a_j`, `a_j ≥ 1`: `‖∏f − ∏g‖ ≤ |s|·δ·(1+δ)^{|s|}·∏a_j`. |
| 5 | 136/139 | `Fourier.rowError`, `ratios` | `rowError t k u = k·loss t·(1+loss t)^k·8^u`; un error por punto `≤ rowError` pasa al promedio bajo el prior con `|f| ≤ 1`. |
| 6 | 176/184 | `zero_control`, `positive_control` | `‖M p t h 0‖ ≤ 1+loss t` (`t ≥ 12`); si `240(|2p−1|+32/√t) ≤ 1/16` y `0<l≤t`, `‖M p t h l‖ ≤ (0,97³)^l/16`. |
| 7 | 208/234 | `Transform.RawBound`, `comparison` | Con cota cruda de denominador (`η<1`) y numerador (`loss`), la esperanza posterior del test difiere del prior×`testRatio` en `≤ η + loss`, y el evento tiene masa positiva. |
| 8 | 310 | `Moment.tests_to_inversion` | Estimaciones para todo test `τ` ⇒ masa del evento de conteos `= scale·(1±ε)` y la propiedad `Inversion`. |
| 9 | 416 | `Condition.eligible_large` | Si `χ=±1` balanceado a `|S|/4` y costo (banco + riesgo/θ) `≤ |S|/8`, los elegibles son una fracción constante de `S` (conclusión no leída entera). |
| 10 | 461 | `Condition.trim_family` | `|{x∈S: ∀i, risk_i x ≤ θ}| ≥ |S| − |I|·a/θ` si cada riesgo suma `≤ a`. |
| 11 | 547/565 | `Pool.normLE_of_sq`, `NormLE.actual` | Frobenius ⇒ `NormLE`; `NormLE (sign A) ε` y `MeanLE δ` ⇒ `NormLE (actualSign G) (ε + 2√δ)`. |
| 12 | 667/703 | `MeanLE.trim`, `ColLE.trim` | Podando a la mitad: error medio `δ` ⇒ error por columna `η ≥ 2δ`; `ColLE δ/8` ⇒ `RowLE δ ∧ ColLE δ` para `m ≤ 3` bloques. |
| 13 | 801 | `Condition.two_sides` | De la propiedad «todo `U ⊆ R` grande es `Ordinary`» más edición media `δ` y norma `ξ` salen `m` clases en `S` y `m` en `T`, todas contra todas con `NormLE … ε`; pide `2δ≤θ`, `2mθ≤v`, `ξ ≤ ηa/2`, `η+2√v ≤ ε`. |
| 14 | 949 | `Condition.mean_inverse_le` | `E[1/atom(palabra,total)] ≤ |S|` (número de totales). |
| 15 | 1095–1132 | `op.transpose`, `op.reweight`, `op.mixture` | Cota de operador ponderada: pasa a la traspuesta, cuesta `D` al reponderar con `μ' ≤ Dμ`, y se conserva bajo mezclas. |
| 16 | 1174/1181 | `Tilt.Optimizer`, `exists_optimizer` | Si `K ≥ 5`, `γ>0`, `Z base ≥ ⅓`, `Z ≤ e^K`: existe `μ ≤ e^d·base` con `d ≤ 2/γ`, `Z μ ≥ 1/6` y `Z ν ≤ 2·Z μ·e^{γK(r−d)}` para todo `ν` factible a nivel `r`. |
| 17 | 1296–1324 | `tilt_dom`, `tilt_feasible`, `tilt_lower`, `prod_tilt` | La ley inclinada con `|t| ≤ z` cumple `tilt ≤ e^z μ`, sube el nivel a `d+z`, y `∏μ·exp(tΣcen − |P|z²) ≤ ∏tilt` (`z ≤ 1`). |
| 18 | 1522 | `Tilt.concentration` | Con optimizador de `γ = δ/10000`, soporte `≤ 2K` puntos y `em(E) ≤ A·Z` para toda ley `≤ e^{δ/8}μ`: `em(E ∧ |dev| > δK/2) ≤ 4A·Z·exp(−δ²K(1/32 − 1/80000))`. |
| 19 | 1580/1618/1622/1676 | `row_bound`, `rowLoss`, `exception_bound`, `degree_control` | `Σ p·row(μ_j)² ≤ e^{2d}ε²`; masa de vértices excepcionales `≤ rowLoss = m·e^{2d}ε²/(δ/10)²`; no excepcional y no atípico ⇒ grado dentro de `δK` de `|P|/2`. |
| 20 | 1870/1885/2121/2136 | `ClassBudget`, `paired_families`, `restrict_fraction`, `norm_to_each_word` | Presupuesto de 12 desigualdades ⇒ `2N` clases disjuntas de tamaño `≥ (a/8)|Q_u|` con norma `E` dos a dos; restringir `NormLE ε` a fracciones `a,b` cuesta `1/√(ab)`; a una celda de palabra, `√(|W|/(a(1−δ)))`. |

Fuera de la tabla (cubiertos sólo por su firma): las ~110 auxiliares restantes (positividades, `sum_*`, `atom`,
`posterior`, `iid`/`words_*`, `cell_*`, `em_*`, `term_*`, `unif_*`, `merge_*`, `RankLE/NormLE.restrict/mono/add`).

## 3. Constantes y parámetros (línea)

- `loss`: 36, base `4/5`, corrimiento `t−3` (33). `loss_bound`: `r ≤ 3`, `p ∈ [¼,¾]`, factor `8 = 2³` (39–48).
- `rowError`: `8^u` y `(1+loss)^k` (136). `fair_ratio`: `2^r` (21).
- `zero_control`/`positive_control`: `t ≥ 12`; `240(|2p−1| + 32/√t) ≤ 1/16`; tasa `(97/100)³ ≥ 9/10`; factor `1/16`
  (176–186). A `p = ½` la hipótesis pide `√t ≥ 122 880`, o sea `t ≥ 1,51·10¹⁰` (cuenta mía, aritmética directa).
- Podas: `|S|/4` y `|S|/8` (419–421); mitades (`MeanLE.trim` 669, `trim_rows` 747, `trim_columns` 764);
  `ColLE δ/8`, `m ≤ 3` (703–704); `quarter_pair`: `16δ`, `4ε` (835); `NormLE.actual`: `2√δ` (566).
- `Optimizer`: `d ≤ 2/γ`, `Z μ ≥ 1/6`, factor `2` (1176–1178); `exists_optimizer`: `K ≥ 5`, `Z base ≥ 1/3` (1182–1183).
- Tilt: `normalizer ≤ e^{z²}` con `z ≤ 1` (1275); `|t| = δ/8`, soporte `≤ 2K`, umbral `δ²K/16`, ganancia `e^{−δ²K/32}`
  (1476–1480); atípico `δK/2` (1519); **`γ = δ/10000`**, dominación `e^{δ/8}`, exponente `1/32 − 1/80000` (1523–1529).
- Filas: excepción `δ/10` (1615); `rowLoss = m·e^{d}·ε²·e^{d}/(δ/10)²` (1618); `degree_control`: excepcionales `≤ δK/2`,
  `δ/20` por coordenada (1678, 1681); `coeff = ∏w(n_i)·2^{Σn_i}` (1349).
- `ClassBudget` (1870–1882): `s ≤ size/8`, `32η ≤ θ`, `2Nθ ≤ v`, `4ε ≤ ξ·a/2`, `ξ + 2√v ≤ E`; salida `a/8` (1896).
- `unif_atom`: tamaño `≥ e^L` ⇒ átomo `≤ e^{−L}` (1799). `norm_to_each_word`: `ε ≤ η√(a(1−δ)/|W|)` (2139).

## 4. `∀ᶠ`

**Ninguno.** `grep` de `∀ᶠ`, `atTop`, `Eventually`, `Tendsto`, `filter_upwards` en el archivo: 0 apariciones. Todos los
enunciados son a parámetros finitos con hipótesis explícitas; los umbrales asintóticos que los alimentan están en los
archivos que los usan (p. ej. `Part008:1072 M_pos_uniform`, que es la versión `∀ᶠ` de `positive_control`).

## 5. Dependencias

**Hacia atrás** (por definición localizada con `grep`): importa `Part005` (y por transitividad todo lo anterior).
Usa de `Part000`: `NormLE`, `MeanLE`, `RowLE`, `ColLE`, `RankLE`, `Ordinary`, `RefSplit`, `actualSign`, `Numerator`,
`Law`, `Z`, `ok`, `mass`, `compare_post`, `positive_mass`; de `Part001`: `Angle.B`, `rowValue`, `cond_prior`;
de `Part004`: `Trace.Flat`, `Trace.uniform`, `Spectrum.joint`; de `Part005`: `Angle.M`, `M_pos` (2129), `M_zero`,
`testRatio`, `MarkedQC.Query`, `numerator_relabel`. (`Inversion` no apareció con mi patrón en 000–005: sin localizar.)

**Hacia adelante** (`grep` por nombre en `Part0*.lean`; sólo lo importa directamente `Part007`):

| Lema | Usado en |
|---|---|
| `Tilt.concentration`, `exists_optimizer`, `degree_control`, `exception_bound`, `rowLoss` | `Part010` (l. 1459, 1493, 1507, 1947) |
| `Angle.loss` / `rowError` | `Part008`, `Part009`, `Part010`, `Part029`, `Part035` |
| `prod_diff`, `positive_control`, `ratios`, `op.mixture` | `Part009` |
| `tests_to_inversion` | `Part007`, `Part013` |
| `eligible_large`, `mean_inverse_le`, `words_event`, `given_pair` | `Part007` |
| `tilt_inputs`, `ClassBudget` | `Part012` (y `ClassBudget` en `Part013`) |
| `paired_families`, `norm_to_each_word`, `query_estimate` | `Part013` |
| `row_bound` | `Part013`, `Part014` |
| `Transform.comparison`, `two_sides`, `trim_family` | sin uso externo por nombre (¿sólo internos o vía otro lema?; no verificado) |

Los tres principales para la tasa: **`concentration`+`exists_optimizer` → `Part010`**, **`rowError`/`loss` → `Part008–010`**,
**`paired_families`/`norm_to_each_word` → `Part013`** (el archivo de `prior_density`, uno de los cuellos de `exp₄`).

## 6. Dónde se pierde cuantitativamente

1. **`e^{2d}` con `d ≤ 2/γ = 20000/δ`** (1176, 1523, 1618; instanciado en `Part010:1950` como
   `Feasible base μ (2/(δ/10000))`). `rowLoss = m·e^{2d}ε²·100/δ²` obliga a `ε ≲ δ·e^{−20000/δ}/√m`: una
   **exponencial en `1/δ`** sobre la norma de operador exigida. Es la pérdida más cara del archivo y es la que
   alimenta el lado «tilt» (PARCIAL: no seguí la cadena hasta `CBS.tilt_window`, sólo vi que `Part008:1032` existe).
2. **`8^u·(1+loss)^k`** en `rowError` (136): exponencial en `u = |T|` (filas del test). Para que `rowError → 0` hace
   falta `(4/5)^t·8^u·k ≪ 1`, o sea `t ≳ 9,32·u + 4,48·ln k` (cuenta mía: `ln 8/ln(5/4) = 9,32`).
3. **`√|W|`** en `norm_to_each_word` (2139) y `1/√(ab)` en `restrict_fraction` (2125): restringir la norma de operador
   a una celda de palabra cuesta la raíz del **número de palabras**, exponencial en la longitud de la palabra.
4. **Raíz cuadrada edición→norma**: `2√δ` (566) y, encadenado en `ClassBudget`, `E ≥ ξ + 2√v` con `v ≥ 2Nθ ≥ 64Nη`:
   `η ≲ E²/(256N)`; y `ε ≤ ξa/8`. Pérdidas polinomiales en `N`, `a`, `E`.
5. **`|S|`** en `mean_inverse_le` (949): factor igual al número de totales posibles.
6. **`2^{Σ n_i}`** en `coeff` (1349), absorbido por `w` (no seguí dónde se fija `w`: `Part010`).
7. Umbral absoluto `t ≥ 1,5·10¹⁰` implícito en `positive_control` (186): constante, no orden.

No hay factoriales ni potencias altas de logaritmo en este archivo (`grep` de `factorial`/`!`/`log`: sólo
`log_nonneg`, `log_le` como nombres de campo).

## 7. Tres cambios baratos (candidatos; ninguno compilado)

1. **`γ = δ/10000` → `γ = δ/8`** (1523, y `Part010:1948–1950`). La prueba (1540–1541) sólo usa
   `−δ²K/32 + γK·δ/8 < 0`, es decir `γ < δ/4`. Con `γ = δ/8` el exponente queda `δ²K/64` (la mitad) y
   `d ≤ 16/δ` en lugar de `20000/δ`: `e^{2d}` baja de `e^{40000/δ}` a `e^{32/δ}`. PARCIAL: es un cambio de
   constante dentro de la exponencial, **no baja un nivel de `exp`**; falta ver si aguas abajo algo usa el
   `1/32 − 1/80000` literal (`grep` de `80000` fuera de Part006: ninguna aparición) y si `Part010` tolera la mitad
   de exponente.
2. **`8^u` en `rowError`**: sale de `fair_ratio ≤ 2^r` con `r ≤ 3` (21, 44–48), cota del peor caso. En la ventana
   `|h − t/2| = O(√t)` el cociente `2^r·C(t−r,h−u)/C(t,h)` es `1 + O(r/√t)` (ABIERTO: no lo escribí; es la
   afirmación estándar de razón de binomiales centrales y habría que probarla con la ventana de `Part008`). Daría
   `(1+o(1))^u` y relajaría `t ≳ 9,3u` a `t ≳ 4,5 ln k`.
3. **`normalizer ≤ e^{z²}`** (1275): para `f ∈ [0,1]` Hoeffding da `e^{t²/8}`. En `tail_ratio` el costo `|P|z² ≤ δ²K/32`
   bajaría a `δ²K/256`, y la ganancia neta de `δ²K/32` a `≈ 7δ²K/128` (factor 1,75 en el exponente). PARCIAL: mejora
   de constante solamente; requiere el lema de Hoeffding en Mathlib o a mano.

Juicio (mío, sin gate): **ninguno de los tres cambia el orden de la torre**; el 1 es el único puramente local y casi
gratis. La pérdida estructural es la de §6.1 (`d ~ 1/γ ~ 1/δ` dentro de una exponencial), y para bajarla habría que
cambiar el esquema del optimizador (`exists_optimizer`), no sus constantes.

## Qué queda probado
Nada nuevo: es lectura. Verificado por `grep`: 0 `∀ᶠ` en el archivo; la tabla de usos de §5.

## Qué no
No leí las pruebas de ~115 de los 131 teoremas; no seguí `δ`, `K`, `ε` hasta sus valores en función de `L`
(están en `Part008`, `Part010`, `Part013`); los tres cambios de §7 no se compilaron.

## Primer paso que falla o falta
Seguir `rowLoss` desde `Part010:1459` hasta el `∀ᶠ` que fija `δ` y `ε` como funciones de `L`: sin eso no se sabe
cuánto de `e^{40000/δ}` llega a la tasa.

## Siguiente paso concreto
En una copia, cambiar `10000 → 8` y `80000 → 64` en `concentration` (l. 1523, 1529, 1534, 1540–1541) y en
`Part010:1948–1950`, recompilar, y leer qué desigualdad de `Part010` deja de cerrar.

ESTADO: PARCIAL — mapa de lectura: 20 entradas (unos 35 lemas y definiciones por firma y enunciado) de 131 teoremas y 42 definiciones; sin `∀ᶠ` en el archivo; la pérdida dominante es `e^{2d}` con `d ≤ 20000/δ` en el tilt.
