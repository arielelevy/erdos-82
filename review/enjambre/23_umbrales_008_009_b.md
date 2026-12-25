# Encargo 23 · Tabla de umbrales: Part008 y Part009 (lector b)

24/12/2026. Autor: frente 23, lector b (`claude-opus-5-6`), un agente, sin subagentes. **Sin gate.** Objetivo `17442acd`.
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura, nada editado ni recompilado). No abrí ningún otro
informe `2x_…` o `3x_…`. Todo es lectura de definiciones y pruebas: **no es un teorema**.

## Primero lo malo

- **Filas `> exp₄`: ninguna**, con los recortes 02 y 03 aplicados.
- **Filas SIN DECIDIR: ninguna** en este rango, dadas las alturas de la tabla del informe 16.
- **Condición:** sin el recorte 02 (o sea, 03 con el `choose_sparse` de Howe), cuatro filas suben a `exp₅`: 008:1033,
  009:1834, 009:1890 y 009:1904. Todas por `tilt_window` con `η`. La cuenta está en «Cuellos».

## Conteo

`grep -c "∀ᶠ"` da **28** en Part008 y **11** en Part009: 39, como se esperaba. Hay una aparición por línea.

| Altura en `n` | Part008 | Part009 | Total |
|---|---|---|---|
| `≤ exp₂` (incluye umbrales absolutos) | 15 | 2 | 17 |
| `exp₃` | 9 | 5 | 14 |
| `exp₄` | 4 | 4 | 8 |
| `> exp₄` | 0 | 0 | 0 |
| SIN DECIDIR | 0 | 0 | 0 |

De las 39, 38 están en el camino a `target`. La otra es 008:1073 (`M_pos_uniform`), que no usa nadie.

## Convenciones

- **Variable.** En las 39 filas el filtro corre sobre `L : ℝ`, y `L = log n`: `Post.parameters` (Part014:1524) se usa en
  `construct_sample` (Part017:544–550) compuesto con `fun n => log n`. En los lemas genéricos (`log_power`) alguna
  llamada pone `A·L` en lugar de `L`; como `A ≍ C`, no cambia la altura.
- **Paso a `n`.** `L ≥` altura `k` da `n ≥ exp_{k+1}`; `log L ≥` altura `k` da `n ≥ exp_{k+2}`.
- **Altura del umbral de un lema genérico:** el máximo sobre todas sus llamadas en el proyecto, buscadas con `grep -w`.
- `ξ' = ξ/8`: es el `ξ` que reciben `ScaleCB.choose` y `Budget` (Part014:1541). `v = u+1`, `N = 7` y
  `B = spaceRate D = 2D log 2` (Part014:1519, 1529, 1541; Part009:1907).
- Alturas del informe 16 con 02 y 03: `A`, `D` altura 0 (`O(X)`); `1/ξ`, `u` altura 1; `m`, `1/δ`, `1/α`, `g`, `e^T`,
  `1/η`, `1/σ_w`, `1/ρ` altura 2. En `Ready` y `uniform`, `W` es `T` y `η₀` es `σ_w`.
- `senders L = 2⌈L/(2 log²⁴L)⌉`; `tol A L = AL/log⁸⁰(AL)`; `cutoff A L = ⌊AL/(10 log³²⁵(AL))⌋`.
- **Camino común (C):** `Total` y `Parameters` → `uniform` (009:1890) → `choose` (009:1902 y 1904) → Part014:1541 →
  Part017:550 → `limit_of_trials` (Part017:561) → Part027:9 → `target` (Part036). `target_flat` también pasa por
  `construct_sample`.

## Tabla: Part008 (28 filas)

P = primitivo, D = derivado. Los umbrales son los de la prueba, salvo donde digo otra cosa.

| Línea | Lema | Condición garantizada para `L` grande | Umbral, parámetros y llamadas | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|
| 885 | `log_power p X` | `X·(log L)^p ≤ L` | `L ≥ O_p(X·log^p X)`. Peores llamadas: `64/σ_w` (vía 009:1760), `4/δ` con `p = 1099` (013:218), `2/σ_f` (012:963–964), `100/δ` (008:1995). Altura 2 | P, por `raw_tendsto` | `exp₃` | sí |
| 892 | `cutoff_large p X` | `X·(log L)^p ≤ cutoff A L` | `AL ≥ 20·max(X,1)·log^{p+325}(AL)`. Peores llamadas: `X = (u+12)/0,03` (008:1392) y `X = 20(u+1)+2` (009:1768). Altura 1 | D de 885 en `A·L`, y `log L ≥ 1` | `≤ exp₂` | sí |
| 916 | `senders_large p X` | `X·(log L)^p + 3 ≤ senders L` | `L ≥ (X+3)·log^{p+24}L`. Llamadas sólo con `p = 1` y `X` absoluta (008:1088, 1407) | D de 885, y `log L ≥ 1` | `≤ exp₂` (absoluto) | sí |
| 928 | `senders_upper` | `senders L ≤ L` | `L/log²⁴L ≥ 2`, `log L ≥ 2`: sin parámetros | P | `≤ exp₂` (absoluto) | sí |
| 940 | `log_count` | `2AL ≤ L²` | `L ≥ 2A` | P | `≤ exp₂` (en rigor `exp₁`) | sí |
| 946 | `sender_log_small C ε` | `senders L·(C log L) ≤ εL` | `log L ≥ max(2C/ε, 1)`. Única llamada (008:1343): `C = u+1`, `ε = δ/200`, o sea `400(u+1)/δ`, altura 2 | P | **`exp₄`** | sí, vía 1340 |
| 1033 | `tilt_window A η` | `∀ h, \|h − senders/2\| ≤ 3·tol ⇒ \|2h/senders − 1\| ≤ η` | `log L ≥ max(6A/η, 1)`. Llamadas: `η` de `choose_width` (009:1845) y `ρ` (013:28), altura 2; y `1/7680`, `1/2` (008:1054), que dan `log L ≥ O(A)` | P, por `log_power_large 56` | **`exp₄`** | sí |
| 1049 | `moment_window A R` | en esa ventana, `h/senders ∈ [1/4, 3/4]` y `240(\|2h/senders−1\| + 32/√senders) ≤ e^{−R}` | `R = log 16` en las dos llamadas (1076, 1169): `log L ≥ 6A·7680` y `senders ≥ (32·7680)²` | D de 1033 (dos veces) y `senders → ∞` | `≤ exp₂` | sí, vía 1165 |
| 1073 | `M_pos_uniform` | `‖Angle.M …‖ ≤ (0,97³)^l/16` para `0 < l ≤ senders` | el de 1049, y `senders ≥ 2` | D de 1049 | `≤ exp₂` | **no**: sin usos |
| 1086 | `normalizer N` | `36√senders·(4/5)^{senders−3} ≤ L^{−N}` | `senders ≥ 5(2+N)·log L + 3`, `L ≥ 36`. `N = 11` (desde 1111) o `1` (1967): absoluto | D de 916 y 928, más `L ≥ 36`, `senders ≥ 3` | `≤ exp₂` (absoluto) | sí |
| 1108 | `norm_power A N` | `k ≤ 2AL`, `x ≤` cota de 1086 `⇒ (1+x)^k ≤ 2` y `kx(1+x)^k·64 ≤ L^{−N}` | `L ≥ 2A`, `L ≥ 128`; `N = 8` | D de 1086 y 940 | `≤ exp₂` | sí |
| 1137 | `prior_window δ` | `P ≥ e^{−√L} ⇒ P > 0` y `P⁻¹ ≤ e^{δL/100}` | `L ≥ (100/δ)²` | P | `exp₃` | sí, vía 009:653 |
| 1153 | `row_uniform A N` | `rowError(senders, k, u) ≤ L^{−N}` si `k ≤ 2AL`, `u ≤ 2` | el de 1108, `N = 8`. Este `u ≤ 2` es local, no el de `Budget` | D de 1108 | `≤ exp₂` | sí, vía 009:653 |
| 1165 | `counts A` | los tres datos de `rows` con cota `1/16` | el de 1049 con `R = log 16` | D de 1049 y `senders > 0` | `≤ exp₂` | sí, vía 009:1890 |
| 1177 | `demand_range A` | `\|h − senders/2\| ≤ 1 + tol ⇒ ≤ 3·tol` | `tol A L ≥ 1`, o sea `AL ≥ log⁸⁰(AL)`; como `A ≥ 1`, basta `L` absoluto | P | `≤ exp₂` (absoluto) | sí, vía 009:1890 |
| 1188 | `sender_range g` | `senders ≥ 12`, y `n+b = senders`, `b ≤ 3 ⇒ g < n`, `2(b+1+g) ≤ senders` | `senders L ≥ 12 + 2g`, `g` de altura 2 | P | `exp₃` | sí, vía 009:1890 |
| 1319 | `linear_log δ C` | `C log L ≤ δL` | `L/log L ≥ C/δ`. Peor llamada: `2/(δ/100)` (008:1333) | D de 885 | `exp₃` | sí |
| 1326 | `exp_linear δ N` | `e^{−δL} ≤ L^{−N}` | `δL ≥ N log L`; llamadas con `δ/2`, `N = 8` (1363) y `δ/4`, `N = 7` (013:218) | D de 1319 | `exp₃` | sí |
| 1332 | `exp_senders δ` | `senders + 1 ≤ e^{δL}` | llamada con `δ/100`: `L/log L ≥ 200/δ` | D de 1319 y 928, más `L ≥ 2` | `exp₃` | sí, vía 1356 |
| 1340 | `pattern_uniform δ C` | `v ≤ e^{δL/1000}`, `d ≤ L^C`, `n ≤ senders`, `s ≤ 3 ⇒ v·d^n·v^s ≤ e^{δL/100}` | `log L ≥ max(400C/δ, 1)`, `C = u+1` | D de 946 y `L > 1` | **`exp₄`** | sí, vía 1356 |
| 1356 | `restoration_uniform` | `(n+1)e^{−δL}M/D·(v d^n v^s (1+loss)^k) ≤ L^{−N}` | máximo de sus filtros; manda 1340. Los otros: `δL ≥ 200`, 1326 y 1332 (`exp₃`), 1108 (`exp₂`) | D de 1340, 1108, 1332, 1326 | **`exp₄`** | sí, vía 009:653 |
| 1390 | `support_decay A C N` | `d ≤ L^C`, `0 ≤ x ≤ 0,97 ⇒ d·x^{cutoff} ≤ L^{−N}` | `cutoff ≥ (C+N)/0,03·log L`, `C = u+1`, `N ∈ {9, 11}`: lineal en `u`, altura 1 | D de 892 | `≤ exp₂` | sí, vía 1400 |
| 1400 | `tail_uniform A N C` | el término de cola de `assignmentError` es `≤ L^{−N}` | `L ≥ 768`, `L ≥ 2A`, y 1390 con `C = u+1` | D de 940, 1108, 928, 916 y 1390 (dos veces) | `≤ exp₂` | sí, vía 009:653 |
| 1948 | `many_regular C` | `senders ≤ n+3 ⇒ C·L·log L ≤ n·log²⁷L` | `log L ≥ max(2C, 1)`, `senders ≥ 6`. Llamadas (2018): `C = 4+4B+δ` y `C = δ+16A`. Este `C` es real, de altura 0 | P | `≤ exp₂` | sí, vía 2013 |
| 1965 | `arc_loss_small ε g` | `d ≤ g+4 ⇒ Arc.loss(senders, d) ≤ ε` | `L ≥ 2/ε`; `senders ≥ 2(432·384³ + 13824(g+4))/ε`, con `ε = δ/(200A)` (2055). Lineal en `g` y en `1/δ` | P, con 1086 (`N = 1`) | `exp₃` | sí, vía 2046 |
| 1992 | `near_uniform δ` | `R ≥ 64 log²⁷L`, `n ≤ senders ⇒ radiusX(…) ≤ e^{−δL/4}` | `L/log L ≥ 100/δ`, `δL ≥ 20`, `log L ≥ 1` | D de 928 y 885 | `exp₃` | sí, vía 2046 |
| 2013 | `mid_uniform A δ B` | `radiusY(…)·(5√senders)^k ≤ e^{−δL/4}` | `log L ≥ 2(4+4B+δ)`, `log L ≥ 2(δ+16A)`, `log L ≥ 4`, `L ≥ 5`. `δ` entra **sumando**, no dividiendo | D de 1948 (dos veces) y 928 | `≤ exp₂` | sí, vía 2046 |
| 2046 | `integrated_uniform` | `(radiusX·e^{k·loss} + radiusY·(5√senders)^k)/P ≤ L^{−N}` | máximo de sus filtros; mandan 1965, 1992, `δL ≥ 20` y `L/log L ≥ 8N/δ`, `N = 8` | D de 1992, 2013, 1965 y 885 | `exp₃` | sí, vía 009:653 |

## Tabla: Part009 (11 filas)

| Línea | Lema | Condición garantizada para `L` grande | Umbral, parámetros y llamadas | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|
| 653 | `total_uniform` | `∀ R ≥ 64 log²⁷L`, `Total A δ B L R g v N` | máximo de sus filtros; manda 008:1356 con `C = v = u+1` | D de 008:1137, 2046, 1356, 1400 y 1153, más `L ≥ 4` | **`exp₄`** | sí (C) |
| 1164 | `linear_exp ξ B` | `BL ≤ e^{ξL/100}` | con `y = ξ'L/100`: `e^y/y ≥ 100B/ξ'`, o sea `L ≥ (100/ξ')·O(log(B/ξ'))`. Única llamada: `B = 2A+1`, `ξ'` (1196). Altura 1 | P | `≤ exp₂` | sí, vía 1191 |
| 1176 | `eventually_poly A u` | `e(2AL+1)^u + 1 ≤ L^{u+1}` | `L ≥ e(2A+1)^u + 1`: **exponencial de `u`**, que es de altura 1; umbral de altura 2 | P | `exp₃` | sí, vía 1191 |
| 1191 | `choose_budget` | `Budget A ξ' δ L m u ⌊αL⌋` | `L ≥ 2/α` (altura 2), 1164 y 1176. Los demás campos no dependen de `L` o valen para todo `L ≥ 0` | D de 1164 y 1176, más `L ≥ 1`, `L ≥ 2/α` | `exp₃` | sí (C) |
| 1760 | `dominates_log σ C p` | `C(log L)^p ≤ σL` | `L/log²⁷L ≥ 130/δ` y `≥ 64/σ_w` (1780). Altura 2 | D de 008:885 | `exp₃` | sí, vía 1776 |
| 1767 | `half_cutoff A C p` | `C(log L)^p ≤ ⌊cutoff/2⌋` | llamadas `(1300, 27)` y `(10(u+1), 1)`. Altura 1 | D de 008:892 y `log L ≥ 1` | `≤ exp₂` | sí, vía 1776 |
| 1776 | `gap_window` | `20 ≤ δL`; `2(r+1) ≤ δL`; `r ≤ σ_w L`; `20(r+1) ≤ ⌊cutoff/2⌋`; `L^{u+1} ≤ e^{⌊cutoff/2⌋/10}`, con `r = 64 log²⁷L` | máximo de sus filtros; mandan `64/σ_w` y `130/δ` | D de 1760 (dos veces) y 1767 (dos veces) | `exp₃` | sí, vía 1834 |
| 1834 | `parameter_window` | `r ≤ σ_w L` y `Arc.Parameters …` para todo `h` en la ventana | manda `tilt_window` con `η = y/(4A)`: `log L ≥ 6A/η = 24A²/y` | D de 1776 y 008:1033 | **`exp₄`** | sí (C) |
| 1890 | `uniform` | `Ready A δ α B W η₀ L g v N` | máximo de sus filtros; mandan 1834 y 653. Los parámetros se eligen **antes** del filtro | D de 008:1188, 1177 y 1165, y de 1834 y 653 | **`exp₄`** | sí (C) |
| 1902 | `choose`, primera parte | `Budget A ξ' δ L m u ⌊αL⌋` | el de 1191 | D de 1191 | `exp₃` | sí (C) |
| 1904 | `choose`, segunda parte | `∀ g > 0 ∃ W η₀`, `Ready … g (u+1) N` | el de 1890. El `∀ g` está **fuera** del filtro: se instancia en el `g` de Part014:1542, altura 2 | D de 1890 | **`exp₄`** | sí (C) |

## Cuellos en `exp₄`: la cuenta

Las ocho filas de altura 4 salen de **dos** condiciones primitivas.

1. **`tilt_window` (008:1033)** alimenta 1834, 1890 y 1904.
   - Con 02: `e^T = (1+4000A/δ)^{40000}`, `y = δ/(200(e^T+g))`, `η = y/(4A)`. Entonces
     `log(1/η) = O(log(A/δ) + log g)`, de altura 1, y `6A/η` es de altura 2. De `log L ≥ 6A/η` sale `n ≥ exp₄`.
   - Sin 02: `T = 2δ/α = 1,6·10⁸·A/δ` ya es de altura 2, `1/η` pasa a altura 3 y sale `n ≥ exp₅`.
2. **`sender_log_small` (008:946)** alimenta 1340, 1356, 009:653, 1890 y 1904. Pide `log L ≥ 400(u+1)/δ`, de altura 2.

**No es holgura de la prueba:** los enunciados, con esos parámetros, también piden altura 4.

- `tilt_window`: con `h = senders/2 + 3·tol` hace falta `6·tol/senders ≤ η`. Como `senders ≤ 2L/log²⁴L` y, para
  `L ≥ A`, `log(AL) ≤ 2 log L`, queda `(log L)^{56} ≥ 3A/(2⁸⁰η)`. La raíz 56-ésima de algo de altura 2 sigue en altura 2.
- `pattern_uniform`: con `v = 1`, `s = 0`, `n = senders`, `d = ⌊L^C⌋` hace falta `senders·log⌊L^C⌋ ≤ δL/100`, o sea
  `(log L)^{23} ≥ (100 − o(1))·C/δ`.

Esto vale para la elección de `δ`, `g`, `η` que hace el código. No dice que otra elección no pueda bajar.

## Lo que podía superar `exp₄` y no lo hace

- **1176, `(2A+1)^u`:** la única exponencial de un parámetro que crece con `C` y no pasa por `T`. Como `u` es de
  altura 1, queda en altura 2 en `L`.
- **1965 y 1188:** `g` (altura 2) entra lineal, comparado con `senders L` y no con `log L`.
- **1834:** `e^T` es la única exponencial de algo que dependía de `1/δ`; 02 la deja polinomial. El grado 40000 suma
  `log 40000` en el segundo logaritmo y no cambia la altura.
- **Umbrales absolutos:** son enormes, pero no dependen de `C`. Para `half_cutoff 1300 27` la condición suficiente
  de la prueba es `AL ≥ 20·2602·log³⁵²(AL)`, que pide `log(AL) ≥ 2805`, o sea
  `n ≥ exp(e^{2805}/A)`. Pesa en `n₀` y no en los exponentes de la tasa.

## Diferencias con la tabla del informe 16

1. 16 pone `(2A+1)L ≤ e^{ξ'L/100}` dentro de `choose_budget`, en altura 3. Por separado, `linear_exp` es `exp₂`. El
   máximo de `choose_budget` sigue en `exp₃`, por `2/α` y por `eventually_poly`.
2. `tilt_window` tiene además dos llamadas con `η` absoluta, dentro de `moment_window` (008:1054). Dan `exp₂`.
3. No encontré ningún cuello en este rango que 16 no tuviera.

## Control numérico (no prueba nada)

Modelo de juguete `H = 1`, `σ = 1/5`, `D = X`, `A = X^{1/5}`, `1/ξ = e^X`, con las definiciones del código y el recorte 02.
Columnas: `log₄ n` que piden `tilt_window` con `η` y `pattern_uniform`; `log₃ n` que piden `gap_window` (`σ_w`),
`arc_loss_small`, `eventually_poly` y `2/α`; y, sin 02, `log₅ n` que pide `tilt_window`.

| `X` | `tilt` (`log₄`) | `pattern` (`log₄`) | `gap` (`log₃`) | `arc_loss` (`log₃`) | `poly` (`log₃`) | `2/α` (`log₃`) | `tilt` sin 02 (`log₅`) |
|---|---|---|---|---|---|---|---|
| 20 | 62,8 | 33,1 | 63,5 | 62,8 | 25,6 | 33,1 | 33,1 |
| 50 | 125,3 | 64,7 | 126,0 | 125,3 | 55,9 | 64,7 | 64,7 |
| 100 | 227,2 | 116,0 | 227,9 | 227,2 | 106,1 | 116,0 | 116,0 |
| 200 | 429,3 | 217,3 | 430,0 | 429,3 | 206,3 | 217,3 | 217,3 |
| 300 | 630,5 | 318,1 | 631,1 | 630,5 | 306,4 | 318,1 | 318,1 |

En ese rango cada columna crece de forma aproximadamente lineal en `X`, que es lo que dice la tabla de alturas. El
modelo supone las alturas de `1/ξ` y `D`; no las comprueba. Script (Python 3, biblioteca estándar, menos de un segundo;
acá sin el encabezado que imprimía):

```python
from math import log,exp
def lse(*a):
    m=max(a); return m+log(sum(exp(x-m) for x in a))
for X in (20,50,100,200,300):
    A=X**.2; D=X; s=.2
    lx=X+log(8)                       # log 1/xi'
    ll=max(lx+log(8)-log(8),log(4096/s))+log(2*(D+1)*log(2))   # log 1/l
    depth=lambda leps: log(100)+ll+log(log(4*2*D*log(2))+leps) # log j
    ljm=depth(lx+log(100)); Lm=exp(ljm)*log(2)     # log m
    Ld=Lm+lx+log(100)                              # log 1/delta
    ljg=depth(Ld+log(100)); Lg=exp(ljg)*log(2)     # log g
    d=Ld+log(4000*A)
    T=40000*d
    Ly=log(200)+Ld+lse(T,Lg)                       # log 1/y
    Le=Ly+log(4*A); Lsw=2*Ly+log(8*A)              # log 1/eta, log 1/sigma_w
    tilt=log(Le+log(6*A))
    u=12*A*exp(lx)+2
    pat=log(log(400*(u+2))+Ld)
    gap=log(Lsw+log(64)); arc=log(Lg+Ld+log(200*A*2*13824))
    poly=log(1+u*log(2*A+1)); al=log(Ld+log(2*20000*d))
    lnT0=log(1.6e8*A)+Ld                           # log T sin 02
    print(X,"| %.1f %.1f | %.1f %.1f %.1f %.1f | log5 n=%.1f"%(tilt,pat,gap,arc,poly,al,log(lnT0)))
y=10.
for _ in range(500): y=352*log(y)+log(20*2602)
print("log(A L) minimo:",y)                        # 2805.507
```

## Qué queda probado

Nada sube de PARCIAL. Como lectura de un agente:

- El conteo (28 + 11 = 39) y la condición de cada fila, leídos en el enunciado y en la prueba.
- Las llamadas de cada lema, por `grep -w` en Part000–036, y que `M_pos_uniform` no se usa fuera de su definición.
- Que, dadas las alturas de los parámetros, el máximo del rango es `exp₄` y sale de `tilt_window` y `sender_log_small`.

## Qué no

- **Leído en la fuente:** Part008:417–426, 875–1193, 1312–1440 y 1941–2069; Part009:625–667, 1112–1204, 1749–1909;
  Part012:189–300, 905–975 y 1060–1170; Part013:1–45, 205–300 y 385–425; Part014:1455–1553; Part017:544–563; y las
  definiciones de Part003 que se usan. De `Sparse02` leí `choose_sparse_log`; de `Flat03`, `capL`, `depth`, `xi` y `xi_inv_le`.
- **Dado por bueno, del informe 16:** `D/σ ≍ X`; que `Flat03` entrega ese `D`; la constante `H`; y la lectura con
  escalas mínimas donde el código usa un existencial (`choose_depth`, `exists_nat_ge`). Si `1/ξ` tuviera altura 2 en
  vez de 1, `1/δ` subiría a 3 y estas mismas filas pasarían a `exp₅`.
- **Sin compilar:** el proyecto con 02 y 03 aplicados juntos.
- Leí `far_constants` y `far_global_cost` sólo para la altura de `ρ` y `σ_f`; sus `∀ᶠ` son de otro rango.

## Primer paso que falla o falta

En el rango no falla ningún paso. Falta lo que está fuera: que `1/ξ` sea de altura 1 y `D` de altura 0 en el término
compilado con los dos recortes, porque las ocho filas `exp₄` dependen de eso.

## Siguiente paso concreto

Comparar fila por fila con el lector a, empezando por las ocho `exp₄` y por las que tienen varias llamadas (008:885,
892, 1033, 1319; 009:1760): ahí la altura depende de no haber omitido ninguna llamada.

ESTADO: PARCIAL — 39 filas leídas (28 + 11): 8 en `exp₄`, 14 en `exp₃`, 17 en `≤ exp₂`, ninguna por encima de `exp₄` y 0 SIN DECIDIR, condicionado a las alturas del informe 16 con los recortes 02 y 03.
