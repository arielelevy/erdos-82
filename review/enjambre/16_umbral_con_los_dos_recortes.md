# Encargo 16 · Umbral con los recortes de 02 y 03 juntos

24/12/2026. Autor: frente 16 del enjambre (`claude-fable-5-2`), un agente, sin subagentes. **Sin gate.**
Fuente: `~/howe82` (existe; sólo lectura; nada editado ni recompilado). Rutas relativas a `Conjectures/Erdos/P82/`.
`Flat03` y `Sparse02` son los archivos de `review/enjambre/_gate_lean/`. Todo es lectura: nada de esto es un teorema.

## Respuesta corta

1. **La suma `exp₇ → exp₄` se sostiene como lectura** (PARCIAL): con 02 y 03 a la vez, todo lo que entra a
   `Post.parameters` queda en `exp₂` y los umbrales más altos que leí piden `log L ≥ exp₂`, o sea `n ≥ exp₄`.
2. **Los cuellos en `exp₄` no son dos sino cuatro lugares, de tres tipos.** Además de `tilt_window` (dos llamadas:
   con `η` y, por `envelope`, con `ρ`) y de `prior_density` (tres llamadas), está **`pattern_uniform`
   (Part008:1339)**, que la tabla de la coordinadora y la de 04 no cuentan.
3. **REFUTADA la última fila de la tabla de 04** (`04_tasa_piso_del_metodo.md`, l. 103: «1, 2, 3 y un cuarto en
   `prior_density` → `exp₃`»): con esos cuatro recortes `pattern_uniform` sigue pidiendo `n ≥ exp₄`. Haría falta un
   quinto. 04 la daba como PARCIAL en el máximo, así que es una corrección de la lectura, no de una cuenta.
4. Los dos recortes son compatibles y no se pisan (§2). El de 01 **no baja nada** sumado a los otros dos (§3).
5. Tasa candidata: `F(n) ≥ c·log n·(log₄ n)^{1/5}/(log₅ n)^{6/5}` (§5), con las mismas salvedades de `GATE_L.md`.

Notación: `X := C⁵ log⁶ C`; `A ≍ C`; `H` es la constante absoluta de `Marton.exists_ggmt`; «altura `k`» quiere decir
`exp_k(O(X))`. Para `k ≥ 1`, potencias fijas y productos de cantidades de altura `k` siguen en altura `k`.

## 1. Tabla de alturas con 02 y 03 aplicados a la vez

Cada fila: línea de Lean leída por mí en esta sesión. La columna «solo 03» es lo que da el código de Howe con el
`ξ` de `Flat03` y el `choose_sparse` original.

| Cantidad | Definición leída | Dónde | solo 03 | 02 + 03 |
|---|---|---|---|---|
| `1/ξ` | `ξ = 1/(128·2^{2·depth})`, `depth = ⌈100·H·log 8/capL⌉`, `capL = min(1, σ/4096/(4D log 2))` | `Flat03`:305–309; cota `xi_inv_le`, 316–318 | 1 | 1 |
| `1/l` | `l = capRate ξ σ D = min(ξ/8, σ/4096)/(2(D+1) log 2)` | Part014:1501; uso 1524–1526 | 1 | 1 |
| `m` | `m = 2^{j+1}`, `j > (100H/l)·log(4·2D log 2/(ξ'/100))`, `ξ' = ξ/8` | Part013:397–401 (`prior_depth` con `ξ'/25`), Part013:252–253, Part008:417–421; llamada Part014:1540 | 2 | 2 |
| `1/δ` | `δ = ξ'/100/(m+1)` | Part009:1134–1136; llamada 1906 y Part014:1541 | 2 | 2 |
| `u` | `u ≥ (12A + 2ξ')/ξ'` | Part009:1193 | 1 | 1 |
| `1/α` | Howe: `α = δ²/(8·10⁷A)`. 02: `α = δ/(20000·log(1+4000A/δ))` | Part009:1145–1147; `Sparse02`:5–13 | 2 | 2 |
| `g` | `g = 2^{j'+1}`, `j' > (100H/l)·log(4·2D log 2/(δ/100))`; `log g ≍ (D/ξ)·log m` | Part014:1542; Part013:397–401 | 2 | 2 |
| `T` | `T = 2δ/α` | Part009:1799 | 2 | **1** (`40000·log(1+4000A/δ)`) |
| `e^T` | | Part009:1800 | 3 | **2** |
| `1/y`, `1/η`, `1/σ_w` | `y = δ/(200(e^T+g))`, `η = y/(4A)`, `σ_w = y²/(8A)` | Part009:1800–1802 | 3 | **2** |
| `1/ρ` | `ρ = σ_f/M`, `M = 2A + spaceRate D + ξ'`, `σ_f = min(ξ'/8, M/2, α_f η₀/(2048M), ξ'β/(48M))`, `α_f = ξ'/16`, `β = α_f η₀²/(1024²M²)`, con `η₀ = σ_w` | Part012:912–925 y 1080; quién es `η₀`: Part014:1543–1545, Part009:1891 y 1843 | 3 | **2** |
| `2^{d+1}` de `prior_cost` | `d` de `choose_depth` con `δ/4` | Part013:252–253, 273–280 | 2 | 2 |

Umbrales en `n` (`L = log n`). Los cuatro primeros son el cuello:

| Umbral | Condición leída | Dónde | solo 03 | 02 + 03 |
|---|---|---|---|---|
| `tilt_window` con `η` | `log L ≥ max(6A/η, 1)` (el filtro es `log_power_large 56`, que pide eso y no la raíz 56-ésima) | Part008:1032–1037, Part003:994–998; llamada Part009:1845 | 5 | **4** |
| `tilt_window` con `ρ` (`envelope`) | `log L ≥ max(6A/ρ, 1)` | Part013:21–28; llamada Part014:1546 | 5 | **4** |
| `prior_density`, tres llamadas | `log L ≥ max(8·2^{d+1}·a/δ*, 1)`, con `(2^{d+1}, δ*)` = `(m, ξ'/25)`, `(g, δ/25)`, `(2^{d+1}, δ)`; `a = expandedBound C_b + 2`, `C_b` absoluta | Part013:235–238; sitio único Part013:256, en `prior_depth`; llega desde 401 (dos veces, Part014:1540 y 1542) y desde 415 por `prior_cost` (273); `a`: Part017:550, Part004:1475 | 4 | **4** |
| `pattern_uniform` | `log L ≥ max(400(u+1)/δ, 1)` (`sender_log_small` con `C = u+1`, `ε = δ/200`) | Part008:1339–1343 y 945–948; llega por `restoration_uniform` (1361), `total_uniform` (Part009:651–655), `uniform` (1891–1894) con `v = u+1` (1907) | 4 | **4** |
| `gap_window` | `σ_w·L ≥ 64(log L)^27`, `δL ≥ 130(log L)^27`, `L^{u+1} ≤ exp(cutoff/20)` | Part009:1775–1789 | 4 | 3 |
| `far_global_cost` | `σ_f L ≥ (log L)^27+1`, `βL ≥ 1`, `αL ≥ 2` | Part012:1068–1086, 942–961 | 4 | 3 |
| `choose_budget` | `L ≥ 2/α`; `L ≥ e(2A+1)^u + 1`; `(2A+1)L ≤ e^{ξ'L/100}` | Part009:1189–1196, 1175–1177 | 3 | 3 |
| `sender_range`, `arc_loss_small`, `prior_depth` | `senders L ≥ 12+2g`; `senders L ≥ c·gA/δ`; `senders L ≥ 2^{d+1}+2` | Part008:1187–1190, 1964–1968; Part013:256 | 3 | 3 |
| `prior_scalar_pow`, `prior_window` | `L ≥ (4/δ)(log L)^{1099}`; `L ≥ (100/δ)²` | Part013:215–218; Part008:1136–1138 | 3 | 3 |
| `ratio_lean`, `countWords_le`, `tuningA` | `log L ≥ 32/ξ`, `log L ≥ 64/ξ`, `log n ≥ 2 log 2/ξ` | Part012:1665–1668, 1646–1649; Part014:1357 | 3 | 3 |

- `(u+1)/δ`, `g/δ` y `1/ρ` son de altura 2 con argumento `O(X)`: `log(1/ρ) ≍ log g ≍ (D/ξ)²·log(D/ξ)` y
  `log(D/ξ) = O(D/σ)`. Los cuatro cuellos piden `log₄ n ≥ O(D/σ)`.
- **Qué di por bueno, sin releer:** `D/σ ≍ C⁵ log⁶ C` (`L_contraste.md`; en `Flat03`, `D = D_split·(1+log(2048/σ))`,
  l. 349–357, con `D_split` de `SplitLemma`); la rama `SplitLemma` y el factorial en `exp₃` (03 §3, 04 §2–3);
  `get_ordinary` y `reassembly_budget` en `exp₂` (01 §5, 03); la lectura con escalas mínimas de Part035:1733, 1753, 1846.

## 2. Compatibilidad de 02 y 03

**PROBADO (lectura de interfaces):** no se pisan.

- 02 cambia sólo el cuerpo de `Support82.choose_sparse` (Part009:1142–1160). El enunciado queda igual y su único
  consumidor es `choose_budget` (Part009:1192; el `choose_sparse` de Part014:16 es otro lema, de otro espacio de
  nombres). Sus hipótesis son `0 < A` y `0 < δ`: no supone nada sobre el tamaño de `δ`, que es lo único que 03 le cambia.
- 03 agrega un archivo que importa `Part036` y reemplaza `pool_lemma` por `pool_lemma_flat : PoolLemma`
  (`Flat03`:566–569). No menciona `choose_sparse`, `Support82`, `ScaleCB` ni `Post` (búsqueda de texto: 0 apariciones).
  Lo que entrega aguas abajo es el par `(D, ξ)` de `PoolLemma`, que `construct_sample` (Part017:544–550) recibe como
  argumentos universales.
- Como los dos enunciados reemplazados son idénticos a los originales, aplicar ambos no puede romper nada aguas
  abajo. **No está compilado:** cada archivo compiló solo contra el proyecto sin parchear (`_gate_lean/*.log`, rc 0).
  El proyecto con Part009 parcheado y `target_flat` encima no lo compiló nadie; yo tampoco (exige recompilar
  Part009–036). El parche de 02 necesita descartar el conjunto extra de `choose_sparse_log` (`⟨α, hα, -, hs⟩`).

**En alturas:** 03 baja `1/ξ` y con él `m`, `δ`, `g`; 02 baja `e^T` de «exponencial de `1/δ`» a «polinomio de
`1/δ`». La ganancia de 02 es un nivel en `tilt_window`, con o sin 03. Encima de 03 baja el máximo de `exp₅` a
`exp₄` porque `tilt_window` era ahí el único umbral de altura 5. Ninguno de los dos toca `prior_density` ni
`pattern_uniform`.

## 3. El recorte de 01 (`b = b(C)`) sumado a los otros dos

**PARCIAL (lectura): se puede sumar, y no baja el umbral.**

- Con 02 y 03, `1/min(η, ρ)` es de altura 2, así que `b = 24 + ⌈log(6A/min(η,ρ))⌉` es de altura 1 y los umbrales en
  `b` que leyó 01 (`log L ≥ O(b log b)`) dan `n ≥ exp₃`. Las dos llamadas a `tilt_window` bajarían de 4 a 3.
- **Quedan en `exp₄` `prior_density` y `pattern_uniform`**, que no dependen de `b`: el `(log L)⁴` sale de
  `K ≤ exp(aL/(log L)⁴)` (Part013:236) y el `(log L)^{23}` de `senders L = 2⌈L/(2 log²⁴L)⌉` (Part003:622,
  Part008:945–958). 01 deja fijos los emisores (24) y el ancho (8).
- El exponente de los emisores no tiene margen: `pattern_uniform` pide `senders·(u+1)·log L ≤ δL/200` y
  `many_regular` (Part008:1947, usado en `mid_uniform`, 2012–2019) pide `senders·log²⁷L ≥ c·L·log L`. Entre las dos
  queda `(log L)^{O(1)} ≳ (u+1)/δ` para cualquier elección de `senders`. No estudié cambiar el 27.
- Salvedad de encaje: 01 necesita `∃ D ξ` antes de `∀ M B`. En `Flat03`, `D` sale de `split … M …` (`const_split`,
  l. 349–354, vía `local_splits`, Part014:1143–1148), así que en el término depende de `M`. Que no dependa con
  escalas mínimas es la lectura de 01 §4, que no rehíce. Sigue faltando lo que 01 declara: `Update.Trials` uniforme en `(M, b)`.

Resultado con 01 + 02 + 03: **`exp₄`**, igual que con 02 + 03. Coincide con la fila «1, 2 y 3» de 04, con un cuello más.

## 4. Otros `∀ᶠ` que podrían superar `exp₄`

Las constantes de altura 2 (`m`, `δ`, `α`, `g`, `e^T`, `η`, `σ_w`, `ρ`) nacen y mueren dentro de `Post.parameters`
(Part014:1524–1553). `construct_sample` (Part017:544–550) usa otros dos filtros, `bank_preparation` y
`eventually_matrix`, que sólo reciben `ξ`, `D`, `σ`, `ρ_rich` y constantes absolutas. Para pasar de `exp₄` hace falta
`log L ≥ exp(·)` de una cantidad de altura 2, o una doble exponencial de `1/ξ`. Candidatos, uno por uno:

| Candidato | Qué pide | Veredicto |
|---|---|---|
| `eventually_poly u` (Part009:1175) | `L ≥ e(2A+1)^u+1`: exponencial de `u`, altura 1 | descartado: `exp₃` |
| `gap_window`, `L^{u+1} ≤ exp(cutoff/20)` (Part009:1779) | `cutoff ≥ 10(u+1)·log L` | descartado: `exp₂` |
| `support_decay`, `tail_uniform` con `C = u+1` (Part008:1389, 1398) | `cutoff ≥ c(u+N)·log L` | descartado: `exp₂` |
| `arc_loss_small g` (Part008:1964) | lineal en `g`: `senders ≥ c·gA/δ` | descartado: `exp₃` |
| `prior_depth`, `sender_range` | `senders ≥ 2^{d+1}+2`, `≥ 12+2g` | descartado: `exp₃` |
| `far_global_cost` / `far_constants` (Part012:912) | `d = 1024M/η₀` es altura 2, pero sólo entra por `β = αη₀/(1024Md)`; ningún `e^{d}` llega a un umbral | descartado: `exp₃` |
| `far_grid`, `⌈exp(4X)⌉` (Part012:978) | `X = σ_f·L`: depende de `L`, no es constante | descartado |
| `prior_scalar_pow` (Part013:215) | `L ≥ (4/δ)(log L)^{1099}` | descartado: `exp₃` |
| `mid_uniform` (Part008:2012) | `many_regular` con `4+4·spaceRate D+δ` y `δ+16A`: `log L ≥ O(D)` | descartado: `exp₂` |
| `counts` / `moment_window` (Part008:1164, 1048) | se llama con `R = log 16`, absoluto | descartado |
| `tilt_window` ×2, `prior_density` ×3, `pattern_uniform` | §1 | **confirmados en `exp₄`**, ninguno más alto |
| `eventually_select` con `e = ξ/(4A)` (Part012:189) | recibe sólo `ξ` (altura 1) | **no decidido**: no leí `eventually_room` |
| `eventually_matrix`, `eventually_condition`, `eventually_prepare` (Part014:1632, 1418) | reciben sólo `ξ`, `D`, `σ` | **no decidido** en detalle: leí los filtros con `ξ` de Part012–014 (búsqueda de texto) y son `log L ≥ c/ξ` o `L ≥ c/ξ`; no leí cada cuerpo |

- Con `e^T` polinomial no queda en el tramo leído ninguna exponencial de una cantidad de altura 2.
- **No leí** Part016–036 ni Part000–002 para este punto: tomo de 03 y 04 que la rama `SplitLemma` y el factorial
  quedan en `exp₃` y no dependen de `ξ`. De los 249 renglones con `∀ᶠ` del proyecto leí los de las tablas.
- Para superar `exp₄`, los dos «no decididos» necesitarían una doble exponencial de `1/ξ`; lo que vi son potencias.

## 5. Tasa que resultaría

Si `N(C) ≤ exp₄(K₀·C⁵ log⁶ C)` para `C ≥ C₀`, tomando `C` con `K₀·C⁵log⁶C = log₄ n` queda

> `F(n) ≥ c·log n·(log₄ n)^{1/5}/(log₅ n)^{6/5}` para `n ≥ n₀` — **lectura candidata, PARCIAL, no teorema.**

Es la forma del encargo con `k = 4`, `a = 1/5`, `b = 6/5`. `c ≍ K₀^{−1/5}` salvo el factor del logaritmo, y `K₀` depende de:

- la constante de `D/σ ≍ C⁵ log⁶ C` (cubo de Marton `64q³`, `A = 4(2C+1)`, `1/σ`; `L_contraste.md`, sin rehacer);
- `H` de `Marton.exists_ggmt` y el factor `2 log 2·100·log 8·16384·log 2` de `xi_inv_le` (`Flat03`:317–318);
- un factor absoluto chico por los cuadrados de §1 (`log g ≍ (D/ξ)² log(D/ξ)`, `1/ρ ≍ y^{−O(1)}`);
- no depende del 40000 de 02 ni de `a`, que se pierden en `log₃`.

Nadie calculó `c` ni `n₀`. Hereda: escalas mínimas donde el código usa `.exists`, y que ningún `∀ᶠ` sin leer supere `exp₄`.

## Qué queda probado
- La tabla de §1, fila por fila, como lectura de definiciones y filtros (un agente).
- La compatibilidad de interfaces de §2.
- Que `pattern_uniform` pide `log L ≥ 400(u+1)/δ` y no lo toca ningún recorte propuesto (01, 02, 03, ni el «cuarto» de 04).

## Qué no
- **PARCIAL:** que el máximo sea `exp₄`. Faltan los dos «no decididos» de §4 y todo lo que tomo de 03 y 04.
- **Sin compilar:** el proyecto con los dos recortes aplicados juntos.
- **Sin verificar por mí:** las 582 líneas de `Flat03` (leí `capL`, `depth`, `xi`, `xi_inv_le`, `const_split` y los
  enunciados finales), `D/σ ≍ C⁵log⁶C`, y la independencia de `D` respecto de `M`.
- No hice cómputo: no hay script.

## Primer paso que falla o falta
Ningún paso de la suma falla. Lo primero que falta es leer `eventually_room` (Part012, vía `eventually_select`) y
los cuerpos de `eventually_condition`/`eventually_prepare` contra `exp₄`. Lo que sí cae es la fila de 04 citada arriba.

## Siguiente paso concreto
1. Compilar una copia con Part009:1145–1160 reemplazado por el cuerpo de `choose_sparse_log` y `Flat03` encima.
2. Corregir en `REVISION_coordinadora.md` y en la cabecera de `AGENTS.md` la lista de cuellos: `tilt_window` (dos
   llamadas), `prior_density` (tres) y `pattern_uniform`. No los edité: el encargo lo prohíbe.
3. Para bajar de `exp₄` hacen falta tres cambios a la vez: 01, la escala `K ≤ exp(aL/(log L)⁴)` del banco, y la
   ventana de `senders` entre `pattern_uniform` y `many_regular`. Cualquier subconjunto deja `exp₄`.

ESTADO: PARCIAL — lectura candidata con tabla verificada línea por línea: 02 + 03 dan `exp₄` y la tasa `(log₄ n)^{1/5}/(log₅ n)^{6/5}`; hay un cuello más, `pattern_uniform`, que refuta la fila «cuatro recortes → `exp₃`» de 04; falta compilar los dos juntos y leer dos filtros.
