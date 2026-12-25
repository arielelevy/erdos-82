# 134 · Mapa de `Part004.lean`

**Procedencia.** Claude Fable 5.2, un agente, sin gate. Segunda sesión (la primera se cortó sin dejar archivo).
Fuente: `~/howe82/Conjectures/Erdos/P82/Part004.lean`, 2218 líneas (existe `~/howe82`; sólo lectura, nada recompilado).
Leí el archivo entero, enunciados y pruebas, salvo que de las líneas 1838–2218 las pruebas las leí por arriba.
De los demás archivos sólo vi líneas sueltas por `grep` (se indica cuáles). Sin cómputo.

Todo lo de abajo es **lectura de código**: «dice» = leído en la fuente; «infiero» = no verificado.

## 1. Qué hace el archivo

1. Construye el **banco** (`Bank`): un `Design q S` (gadget de «slots») que cumple `Assembly.CanCorrect D m t`,
   armado con tres piezas —primarios `Fin q × Fin m`, banco de corrimientos y ayudantes— y con tamaño
   `≤ slotBound K h b t` (l. 616–638, `universal` l. 1303).
2. Prueba el insumo combinatorio del banco: un **cubrimiento** de la bola `ℓ²` de radio `2^h` en `ℤ^{2^h}` por
   combinaciones `{-1,0,1}` de `K·2^h·(h+1)` vectores chicos (`Shift.cover`, l. 1202), por redondeo
   desaleatorizado (`round_bound`, l. 1079) + acarreo de Walsh (`walsh_cover`, l. 972); de ahí `Transfers`.
3. Fija la **escala**: con `L` real grande, `q = width L`, `m = mult L`, `t = senders L` (definidos en Part003), el
   banco tiene `|S|·(log L)^5 ≤ C·L` y, tras repetir `trials L = ⌈2^648·log L⌉` ensayos, el índice agrandado
   `Enlarged L S` tiene `≤ expandedBound C · L/(log L)^4` elementos (`AtScale`, l. 1660; `scaled`, l. 1697).
4. Aparte, tres cajas de herramientas que usan otros archivos: `Control.dense_subset` (l. 1810, subconjunto casi
   regular en `L¹` por maximizar `densidad + r·log|S|`), `Trace.Flat` (l. 1867, equidistribución de trazas) y
   Walsh/Fourier sobre `I → Bool` (`flat_of_corr` l. 2063, `kernel_restriction` l. 2117, `degree_restriction` l. 2167).
5. No toca grafos salvo en `dense_subset`; no hay ninguna cota de `F(n)` acá. En Part014:1438 se usa con
   `L = log n` (dice: `let T := Fin (Bank.trials (log n))`).

## 2. Definiciones y lemas principales (20)

| # | Nombre | Línea | Enunciado en una frase |
|---|---|---|---|
| 1 | `sender_selection` | 131 | Si `z` es `Centered z R`, `4|Y| ≤ R²`, `Σz` par y `w` es `Rounded w m R`, hay `e` par con `|e| ≤ 6|Y|` y pasos `f` con `surplus(w y) f + e = z y` para todo `y`, y `|Σ_y surplus| ≤ |Y|`, par. |
| 2 | `Matching` / `matching_exists` | 160 / 173 | Estructura de dos involuciones sin puntos fijos y una marca balanceada; existe si `4 ∣ |S|`. |
| 3 | `intrinsic_zero`, `intrinsic_norm` | 205, 231 | Hay bits `f` que anulan la suma del residuo; y si `H² ≤ U` y `32(U+1) ≤ |S|` entonces `4·Σ residuo² ≤ |S|²`. |
| 4 | `primary` (def) | 371 | El `Design q (Fin q × Fin m)` de los primarios; `primary_gain` (401) y `primary_load` (408) dan su ganancia `= surplus` y su carga. |
| 5 | `shift_bank` | 522 | Para `t > 0` hay un diseño de tamaño `≤ (⌊log₂ 6t⌋+1)(10t+8)` que realiza todo corrimiento par `|e| ≤ 6t` (dígitos binarios, `binary_shifts` l. 487). |
| 6 | `primary_controls` | 558 | Con `Operates J b`, palabras balanceadas (`32(U+1) ≤ b`) y `|Y| ≤ b` par, hay estados de primarios y ayudantes con flujo de vuelta 0 y carga total `= d` en cada par. |
| 7 | `correct_all` | 592 | El ensamblado `whole (primary M B) E D J` cumple `CanCorrect … m t` si `b = m·q`, `t` par, `0 < t ≤ b`. |
| 8 | `slotBound` (def) | 616 | `37b + 6·K·2^h·(h+1)² + (⌊log₂ 6t⌋+1)(10t+8)`. |
| 9 | `specification` | 620 | Con `b = 2^h = q·m`, `h ≥ 2` y `Transfers K h`, existe diseño con `|S| ≤ slotBound K h b t` y `CanCorrect D m t`. |
| 10 | `block_cover` | 786 | De un cubrimiento de la bola de tamaño `n` sale uno de los bloques de suma cero por filas, de tamaño `k·n` (`|Y| = 2^k`): una mitad por nivel. |
| 11 | `transfer_of_cover` | 828 | Cubrimiento de tamaño `K·2^h·(h+1)` de la bola `⇒ Transfers K h R` para `|R| = 2·2^h` (tamaño `(h+1)·K·2^h·(h+1)`). |
| 12 | `walsh_cover` | 972 | Si `|I| = 2^h`, hay `W` con entradas `{-1,0,1}` tal que los `d` con `|⟨W_j,d⟩| ≤ m·2^h ∀j` se cubren con `(m+2h)·2^h` vectores chicos. |
| 13 | `round_bound` | 1079 | Redondeo desaleatorizado: `|I| = 2^h`, `|x_j|,|a_ij| ≤ 1`, `Σ_j a_ij² ≤ r` ⟹ hay `c ∈ {-1,0,1}^J` con `|Σ_j a_ij(x_j − c_j)| ≤ 2(h+1+r)` para todo `i`. |
| 14 | `Shift.cover` | 1202 | Dada `Z` (`N ≤ C·2^h(h+1)` columnas, entradas chicas, cota `ℓ¹` inferior y de operador superior) la bola `ℓ²` de radio `2^h` se cubre con `(m+a+2)·2^h·(h+1)` vectores, `a ≥ 2(1+C²)`, `m ≥ C`. |
| 15 | `transfers` / `controls` | 1278 / 1284 | Existe `K` absoluto con `Transfers K h R` para todo `h` (vía `Matrix82.exists_aux`); `controls` lo pasa a familias de aristas con `n ≤ K·2^h·(h+1)²`. |
| 16 | `universal` | 1303 | `∃ K, ∀ q m t h`: `h ≥ 2`, `q·m = 2^h`, `t` par, `0 < t ≤ q·m` ⟹ diseño con `|S| ≤ slotBound K h (q·m) t` y `CanCorrect D m t`. |
| 17 | `half_success` | 1445 | Si `|A|³·log(2|S|) ≤ |T|`, al menos la mitad de las ternas de transcripciones acierta la letra `b` en algún ensayo de cada slot. |
| 18 | `AtScale` / `scaled` | 1660 / 1697 | `∃ C > 0, ∀ᶠ L`: hay diseño sobre `width L` con `CanCorrect`, `|S|(log L)^5 ≤ CL`, `|Enlarged|(log L)^4 ≤ expandedBound C·L` y `trialFactor·log(2|S|) ≤ trials L`. |
| 19 | `dense_subset` | 1810 | Todo grafo finito tiene `U ≠ ∅` con `|V| ≤ |U|·e^{1/r}` y `Σ_{x∈U} |deg_U(x) − dens(U)|U|| ≤ (1 + r|U|)|U|`, para cualquier `r > 0`. |
| 20 | `flat_of_corr`, `kernel_restriction`, `degree_restriction` | 2063, 2117, 2167 | Correlaciones de Walsh `≤ ε|s|` ⟹ `Flat s f (2^{|I|}ε)`; versión `L²` para núcleos con pérdida `(2^{|I|})²`; el error cuadrático de grados al restringir a un evento se controla con ambas. |

Otros con nombre útil: `Flat.conditional` (1935, pasa `δ` a `4δ` al condicionar en una fibra, pide `δ ≤ ½`),
`Flat.marginal` (1899), `walsh_error` (2041), `test_restriction` (2071), `success_lower` (1384, Bernoulli),
`miss_bound` (1427), `trial_estimates` (1534), `Scale.slots` (1605), `size_total` (1580), `enlarged_sublinear` (1717),
`bernoulli_bound` (1010), `cond_exp` (1051), `residue` (1178), `Auxiliary` (1231), `ordinary` (1257).

## 3. Constantes y parámetros

| Línea | Qué fija |
|---|---|
| 97, 135 | corrección común `|e| ≤ 6|Y|`; de ahí el rango `6t` del banco de corrimientos (522–525, 595). |
| 96, 133 | hipótesis `4|Y| ≤ R²`. |
| 232, 563 | `32(U+1) ≤ |S|` (balance de palabras); reaparece en `AtScale.small` (1662): `32(⌊10·t·log q⌋+1) ≤ m·q`. |
| 457, 489, 524 | dígito de corrimiento de tamaño `4t+8+v`; banco `≤ (n+1)(10t+8)`, `n = ⌊log₂ 6t⌋`. |
| 561 | `|u|,|v| ≤ 4b`. |
| 616–617 | `slotBound = 37b + 6K·2^h(h+1)² + (⌊log₂ 6t⌋+1)(10t+8)`. |
| 831, 1208, 1259 | cubrimiento de la bola: `K·2^h·(h+1)`, con `K = m+a+2`, `m > C`, `a > 2(1+C²)` (1243–1245; `C` viene de `Matrix82.exists_aux`, Part002:345, **sin valor explícito**). |
| 974 | `walsh_cover`: `(m+2h)·2^h`. |
| 1083 | discrepancia `2(h+1+r)`; con `r = C²(h+1)` (1146). |
| 1421, 1674 | `|State × Bool| = 216`; `Enlarged` tiene `2q + 216·|S|·|T|` elementos. |
| 1469 | `trialFactor = 2^216·2^216·2^216 = 2^648` (= `|Letter|³`, l. 1681). |
| 1472 | `trials L = ⌈2^648·log L⌉`. |
| 1475 | `expandedBound C = 4 + 216·C·(2^648+1)`. |
| 1556 | `width·mult·(log L)^7 ≤ 80L` (usa `mult ≤ 40·log(width)`, l. 1563). |
| 1573 | `n+1 ≤ 3·log L` si `2^n ≤ L`. |
| 1585, 1610 | `C = 3068 + 4320·K` en `slots`; exponente 5 del logaritmo. |
| 1622, 1626 | `senders·(log L)^24 ≤ 2L`, usado sólo como `(log L)^6`. |
| 1513, 1667 | exponente 4 para `Enlarged` (se pierde un `log L` por los ensayos). |
| 1937 | `Flat.conditional`: `δ → 4δ`, con `δ ≤ ½`. |
| Part003:616–638 (dependencia) | `raw L p = L/(log L)^p`; `senders = 2⌈raw L 24/2⌉`; `width = dyadic(raw L 8)`; `mult = dyadic(20·log width)`. |

## 4. Cada `∀ᶠ`

Las cuatro son `∀ᶠ L : ℝ in atTop`. Abajo, el umbral que se lee en el `filter_upwards`.

| Línea | Lema | Condiciones pedidas | Altura del umbral en `L` |
|---|---|---|---|
| 1535 (filtro 1538–1540) | `trial_estimates` | `L > 0`; `log L ≥ max(1, 2C)`; `raw L 8 ≥ 1` | `L ≥ exp(2C)`: una exponencial de la constante `C`. |
| 1605 (filtro 1611–1616) | `Scale.slots` | `L > 0`; `log L ≥ 80`; `raw L 8 ≥ 1`; `raw L 24 ≥ 2`; `log(width L) ≥ 1`; `senders L ≥ 1` | `L ≥ e^80`; el resto es polilogarítmico. |
| 1697 (filtro 1702) | `scaled` | intersección de `Scale.bank 0` (Part003:795), `slots K` y `trial_estimates` con `C = 3068+4320K` | `L ≥ exp(2C)` más lo que pida `Scale.bank` (dice, Part003:802–803: `matrix`, `log(width) ≥ 32`, `senders ≥ 4`). `matrix` (Part003:751–760, leído el filtro): `log L ≥ 2`, `raw L 8 ≥ 1`, `raw L 24 ≥ 2`, positividades. |
| 1718 (filtro 1720–1721) | `enlarged_sublinear` | `log L ≥ max(1, expandedBound C/ε)` | `L ≥ exp(expandedBound C/ε)`, con `expandedBound C ≈ 216·2^648·C`. |

Con `L = log n` (Part014:1438), todas son umbrales de altura `exp₂` en `n` con constantes enormes pero fijas:
ninguna de las cuatro supera `exp₄`. **PARCIAL**: `K` y `C` no tienen valor numérico (salen de
`Matrix82.exists_aux` por `exists_nat_gt`), y de `Scale.bank`/`matrix` leí el filtro, no los `*_tendsto` que invoca. `enlarged_sublinear` no aparece usada fuera del archivo (`grep` vacío).

## 5. Dependencias

**De antes** (por `grep` de las definiciones; no leí esos archivos):
- Part000: `Word`, `Step`, `step_sum` (354), `Rounded` (413), `Centered`, `Balanced`, `Design`, `gain`, `loadAt`,
  `Assembly.CanCorrect` (637), `join`, `Wire`, `whole`.
- Part001: `Matrix82.cube` (2069), usado en `cover` l. 1218.
- Part002: `Matrix82.exists_aux` (345), la matriz auxiliar; de ahí sale `K`.
- Part003: `Scale.raw/senders/width/mult` (616–638), `Scale.bank` (795), `mixed` (1400), `block_exists` (1737),
  `layout_exists` (1758), `Transfers` (1804), `halve` (1811), `family` (1884), `Operates` (1935), `operated_wire` (1969).

**Quién lo usa después** (`grep` en Part005–Part036):
- `Bank.scaled`: Part014:1474. `AtScale` (campos `.enlarged`, `.success`): Part014:1405, 1441; `AtScale` también en Part007.
- `Bank.expandedBound`: Part014:1427–1471 (como `exp((expandedBound C + 2)·log n/(log log n)^4)`) y Part017:550.
- `Control.dense_subset`: Part005:66 y Part029:1682.
- `flat_of_corr`: Part013:1983–1988. `degree_restriction`: Part013:1389. `Flat.conditional`: Part013:1271.
  `recode_hit`: Part013:1600. `Hits`: Part014:137, 166, 1404.
- Sin uso externo encontrado: `universal`, `transfers`, `controls`, `ordinary`, `enlarged_sublinear`,
  `kernel_restriction` y `test_restriction` (se usan dentro del archivo).

## 6. Dónde se pierde cuantitativamente

1. **l. 1469–1475, `trialFactor = 2^648`.** Entra en `expandedBound C ≈ 216·2^648·C`, que es la constante de
   `|Enlarged| ≤ expandedBound·L/(log L)^4`. Part014:1427 la exponencia: `exp((expandedBound C+2)·log n/(log log n)^4)`.
   Es `n^{o(1)}`, pero sólo es chico cuando `(log log n)^4 ≫ 2^656·C`. Constante, no torre.
2. **l. 2045, 2065, 2075, 2121: factor `2^{|I|}`** (y `(2^{|I|})²` en `kernel_restriction`) por desigualdad
   triangular sobre los `2^{|I|}` caracteres de Walsh. Infiero, por la forma de Part014:1427, que `I` es `Enlarged`,
   de tamaño `~ log n/(log log n)^4`: ésta es la exponencial que obliga a que el banco sea sublineal en `L`.
3. **l. 1811, `dense_subset`: factor `e^{1/r}` en el tamaño.** Para desviación `L¹` de grados `r|U|²` se paga
   `|U| ≥ |V|·e^{−1/r}`. Usos (leídos): Part005:63 `variance_subset` lo reexporta con `γ` libre; Part029:1682
   `trial_trim` lo llama con `r = b.r` de `Part029.Scale` (l. 1012–1034), que exige `2r + δ ≤ η²` (hd) y `4ηl ≤ 1`
   (hη'), o sea `r ≤ 1/(32·l²)` y **`e^{1/r} ≥ e^{32·l²}`**, con `l = |L|` el tercer índice de `Scale`; ese factor
   se cobra en `hs: 2·l·size·e^{1/r} ≤ l^j·a`. Qué es `l` en función de `n` no lo leí.
4. **l. 617, 831, 1286: `(h+1)²`** en el término `6K·2^h(h+1)²`. Un `(h+1)` viene de `Shift.cover` (redondeo con
   discrepancia `O(h)`, l. 1083) y otro de `block_cover` (un cubrimiento por nivel de bisección, l. 789). Con
   `2^h = width·mult ≈ L/(log L)^7`, deja `|S| ~ L/(log L)^5` (l. 1609).
5. **l. 1513 contra 1609: un `log L`** entre `|S|` y `|Enlarged|`, por `trials L ~ 2^648·log L` (cota de unión sobre los `|S|` slots, l. 1447).
6. **l. 1626: de `(log L)^24` a `(log L)^6`.** `senders = L/(log L)^24` se usa sólo con exponente 6: holgura de 18 potencias de logaritmo en el término de corrimientos.
7. **l. 1937: `δ → 4δ`** por cada condicionamiento; si se itera `k` veces da `4^k` (no vi iteración dentro del archivo).
8. No hay factoriales ni exponenciales iteradas en este archivo.

## 7. Hasta tres cambios baratos

Ninguno está probado ni compilado: son candidatos de lectura. Ninguno toca los cuellos conocidos
(`tilt_window`, `prior_density`, `pattern_uniform`), que no están en este archivo.

1. **Bajar `trialFactor` (l. 1466–1469).** `Letter := State × Bool → Bool` tiene `2^216` valores y el éxito pide
   acertar una terna, de ahí `2^648`. `half_success` (l. 1445) vale para cualquier alfabeto `A`: sólo importa
   `|A|³`. Si el uso en Part013/014 tolera un alfabeto más chico (no verificado), `expandedBound` baja en hasta 600
   bits. Efecto: sólo el umbral en `n` y la constante dentro de `n^{o(1)}`; no cambia la altura de la torre.
2. **`walsh_error` → Parseval (l. 2041–2060).** La suma sobre caracteres se acota término a término, `2^{|I|}·B`.
   En `kernel_restriction` la hipótesis ya es `L²` (`Σ_x corr² ≤ B` por carácter) y se paga `(2^{|I|})²`; con
   Cauchy–Schwarz/Parseval sobre `J` se esperaría `2^{|I|}`. Mejoraría la constante `expandedBound+2` de
   Part014:1427 en un factor `~2`, no el orden. Hay que rehacer `degree_restriction` (l. 2167) y su uso en Part013:1389.
3. **`dense_subset` (l. 1810–1812).** Da control `L¹` de grados con pérdida `e^{1/r}`. Es el único lugar del
   archivo con una exponencial en un parámetro libre, y Part029 la consume con `r ≤ 1/(32 l²)` (§6.3): pérdida
   `≥ e^{32 l²}` en el tamaño. El potencial `dens + r·log|S|` da control `L¹` con desviación `r|U|` por vértice;
   Part029 sólo necesita `2r + δ ≤ η²`, es decir desviación `~η²`. Candidato: pedir directamente la conclusión
   `L²` (Part005:36 ya convierte `L¹ → L²` perdiendo sólo por `|·| ≤ 1`) con un potencial que pague `e^{O(1/η)}` en
   vez de `e^{O(1/η²)}`. **ABIERTO**: no lo escribí, y falta saber si `l` crece con `n` (si `l` es constante, es sólo constante).

## Qué queda probado

Nada nuevo: es un mapa. Lo que digo que «dice» el archivo está leído en la fuente, con línea.

## Qué no

- Las alturas de umbral de §4 son lectura mía de los `filter_upwards`, sin gate.
- «`I` de `flat_of_corr` es `Enlarged`» (§6.2) es inferencia por la forma de Part014:1427: en Part013:1972–1988
  `I` es una variable genérica y no seguí su instanciación.
- Qué vale `l` (tercer índice de `Part029.Scale`) en función de `n`.
- Los tres cambios de §7 no están escritos ni compilados.

## Primer paso que falla o falta

Leer dónde se instancia `Part029.Scale` (por `grep`: Part029:1859 y 1927, con `size = n^{1−τ/256}` y error
`1/s⁴` o `k^{−1/32}`; qué `l`, `j`, `a`, `r` se eligen) y Part014:1400–1480, para saber si las
pérdidas de §6.1–6.3 llegan a la tasa o sólo a constantes y umbrales.

## Siguiente paso concreto

Cruzar este mapa con los de Part005, Part013 y Part014: seguir `expandedBound` y el `r` de `dense_subset` hasta el
teorema final y anotar en qué `∀ᶠ` de Part014 terminan.

ESTADO: PARCIAL — mapa de lectura; cubiertos 20 ítems principales (unos 45 lemas nombrados) de 116 teoremas y 55 definiciones que tiene el archivo.
