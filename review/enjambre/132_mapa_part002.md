# Encargo 132 · Mapa de `Part002.lean`

**Procedencia.** Un agente (Fable 5.2), sin gate. Mapa de lectura, no prueba.
**Fuente:** `~/howe82/Conjectures/Erdos/P82/Part002.lean` (existe; sólo lectura): 2183 líneas, 158 `theorem`, 42 `def`/`structure`.
**Cobertura real de la lectura:**
- Leído entero, enunciado y prueba: l. 1–500 (30 teoremas) y l. 2064–2183 (7 teoremas).
- Leído sólo el enunciado (y a veces el arranque de la prueba): unos 35 teoremas de l. 500–2063, los citados abajo.
- Del resto (~86 teoremas auxiliares: continuidad, periodicidad, álgebra de `Band`, cálculo de `remInt`, Fubini en la
  bola) sólo vi nombre y línea en el índice. No afirmo nada sobre sus pruebas.

Todo lo de abajo es **leído en la fuente** salvo donde dice «inferido».

## 1. Qué hace el archivo

1. **Matriz de signos aleatoria buena** (`Matrix82`, l. 1–470): para `Z ∈ {−1,0,1}^{t×q}` (diferencia de dos monedas),
   prueba por red + Chernoff que casi toda `Z` es `Good b` (cota de anillo en el toro, norma de operador `O(q)`, norma
   restringida a pocas columnas), siempre que `t ≤ q/(log q)³`.
2. **Versión determinista** (`exists_aux`, l. 345): con `t = 2^h` filas existe `Z` con `N = 10¹⁰·2^h·(h+1)` columnas.
3. **Redondeo por Fourier** (`Round82`, l. 497–1052 y 2064–2183): función de prueba `F Z x n v = ∏_j φ(x_j, n, ⟨Z_j,v⟩)`,
   de banda `8n`; si `∫_{caja} F ≠ 0` entonces existe `c` entero con `|c_j| ≤ m` y `Z c = d` (`integral_extract`).
4. **Concentración log-cóncava en la bola** (`Convexity`, l. 1188–1675): Prékopa–Leindler de punto medio probado a
   mano, por inducción en la dimensión, y de ahí cola gaussiana para funciones Lipschitz bajo potencial fuertemente convexo.
5. **Potencial `cos²`** (l. 1767–2063) y **comparación `F` contra `e^{−potential}`** (l. 2064–2183): lo que Part003
   usa para probar que la integral no se anula.

## 2. Definiciones y lemas principales

| # | Línea | Nombre | Enunciado en una frase |
|---|---|---|---|
| 1 | 20 | `projection_exp` | `av_a exp(s·value x a) ≤ exp(s²|x|²/2)` (subgaussianidad de la proyección de signos). |
| 2 | 68 | `projection_square_exp` | Si `|x|² ≤ 4`, `av exp(value²/16) ≤ momentConstant`. |
| 3 | 100/134 | `lowerTest`, `upperTest` | Funciones test por punto de red, con media `≤ e^{−q/10000}` (111) y `≤ e^{−e^{−b}q}` (147). |
| 4 | 200 | `errorRate t q b` | `(2(100000t+2))^t·(e^{−q/10000}+e^{−q}+e^{−e^{−b}q})`: unión sobre la red. |
| 5 | 241 | `Good b Z` | Cuatro campos: `|Z_ij| ≤ 1`; anillo `q/20000 ≤ Σ_j td(⟨Z_j,x⟩)²` si `|x_i| ≤ ½` y `|x|² ≥ 1/64`; `Σ_j⟨Z_j,x⟩² ≤ opConstant·q·|x|²`; restringida `Σ_{j∈S} ≤ (32(mC+1)e^{−b}q + (32b+2)|S|)|x|²`. |
| 6 | 251 | `good_of_score` | `score b Y < 1 ⇒ Good b (entry Y)` (pasa de la red a todo `x` con lemas de Part001). |
| 7 | 280/291 | `failure_bound`, `exists_good` | `P(¬Good) ≤ errorRate`; si `errorRate < 1` existe `Z` buena. |
| 8 | 317 | `error_lt` | `errorRate(2^h, 10¹⁰·2^h·(h+1), 0) < 1` para todo `h`. |
| 9 | 345 | `exists_aux` | Existe `C > 0` tal que para todo `h` y `|ι| = 2^h` hay `Z : ι × Fin N → {−1,0,1}`, `N ≤ C·2^h(h+1)`, con `2^h ≤ Σ_j|⟨Z_j,u⟩|` para `|u| = 1` y norma de operador `≤ C·N`. |
| 10 | 382 | `choose_radius` | Para todo `ρ > 0` existen `b ≥ 0`, `0 < r ≤ ½` con `32(mC+1)e^{−b} + (32b+2)·2048·opConstant·r² ≤ ρ`. |
| 11 | 403 | `grid_asymptotic` | `∀ᶠ q`, para todo `t ≤ q/(log q)³`: `(2(100000t+2))^t ≤ e^{cq/2}`. |
| 12 | 460 | `eventually_good` | `∀ᶠ q`, para todo `t ≤ q/(log q)³`: `P(¬Good b) < δ`. |
| 13 | 479/490 | `wordEquiv`, `av_word` | Biyección columnas↔palabras de `Bank`; traslada promedios. |
| 14 | 628 | `centered_bound` | Si `|x| ≤ 1`: `‖centered x n u − 1‖ ≤ (n+1)(8|u|)^{n+1}` (binomio truncado a orden `n`). |
| 15 | 843 | `φ_decay` | Si `|x| ≤ 1`, `n ≥ 41`: `‖φ x n u‖ ≤ exp(−4n·td(u)²)`, con `φ = centered·kernel^{7n}`, `kernel = cos²(πu)` (775, 738). |
| 16 | 877 | `φ_support` | `φ x n` es combinación de ondas `wave(k − x)` con `|k| ≤ 8n`. |
| 17 | 1016 | `integral_extract` | Si `Z x = d` (entero), `8n ≤ m` y `∫_{caja ½} F Z x n ≠ 0`, existe `c : κ → ℤ`, `|c_j| ≤ m`, `Z c = d`. |
| 18 | 1157 | `G_lip` | Con norma de operador `B` y restringida `R²` en conjuntos de tamaño `≤ 2048Br²`, `G` (norma del recorte a `1/32`, l. 1088–1103) es `R`-Lipschitz en la bola `r`. |
| 19 | 1494 | `midpoint_integral` | Prékopa–Leindler de punto medio en la bola de `ℝⁿ`: `f(x)g(y) ≤ h(mid)²` ⇒ `∫f·∫g ≤ (∫h)²`. |
| 20 | 1659 | `concentration` | `V` `β`-fuerte y `g` `R`-Lipschitz en la bola: `tailMass(g − mean, a) ≤ 2·mass·exp(−βa²/(4R²))`. |

Además, usados por Part003: `mass_box` (1706, `(2a)^t e^{−C} ≤ mass` si `t a² < r²`), `inside_lower` (1722),
`integral_nonzero` (1746), `potential` (1944, `7n·Σ_j cosPot(⟨Z_j,v⟩)`), `potential_strong` (1998, `β = 14nπ²A`),
`form_concentration` (2053, cola `exp(−βa²/(4t))`), `ratio_good` (2129), `ratio_global` (2152), `pointwise` (2168).

## 3. Constantes numéricas y parámetros

| Línea | Constante | Papel |
|---|---|---|
| 36, 50 | `gauss z = e^{−z²/32}`, `momentConstant = e^{1/16}·Σ_z gauss z` | Momento exponencial cuadrático. Valor numérico **no calculado en el archivo** (inferido: ≈ 10,7). |
| 100–102 | `1/256`, `q/10000` | Umbral del anillo en la red y tasa de `lowerTest` (viene de `small_ball`, Part001:1919). |
| 200 | `100000` | Finura de la red: `mesh = 100000·t + 1` (Part001:1935). |
| 233 | `opConstant = 32(momentConstant+1) + 2` | Norma de operador por columna (inferido: ≈ 376). |
| 243–244 | `1/64`, `q/20000` | Anillo de `Good` (pierde 4 y 2 al salir de la red). |
| 308 | `200004` | `(2(100000t+2))^t ≤ exp(t(200004 + a))` si `t ≤ e^a`. |
| 317, 345 | `10¹⁰` | `N = 10¹⁰·2^h·(h+1)` columnas; `C = max(10¹⁰, opConstant)`. |
| 384 | `2048` | Tamaño del conjunto activo en `choose_radius`/`G_lip` (`1024·B·r²` por punto, l. 1137). |
| 404 | exponente `3` | Ventana `t ≤ q/(log q)³`. |
| 407–408 | `log q ≥ 200004`, `log q ≥ 4/c` | Umbrales del `∀ᶠ`. |
| 538, 544 | `‖τ‖ ≤ 8`, `‖wave 1 u − 1‖ ≤ 8|u|` | `2π` acotado por 8. |
| 775, 801 | `7n = 5n + 2n`, `n ≥ 41` | `5n` potencias de `kernel` absorben el binomio, `2n` dan `e^{−8nu²}`; `41` sale de `(9/10)^{40} ≤ 1/32`. |
| 877 | `8n` | Banda de `φ` (`n` del polinomio + `7n` del núcleo). |
| 1088 | `1/32` | Umbral de recorte de `clip` en `G`. |
| 1862, 1910 | `remInt x ≤ 3x²`, `cosPot u ≤ 7π²u²` | Cota superior del potencial. |
| 1973, 1998 | `49π²n`, `14nπ²A` | Cota superior y convexidad fuerte de `potential`. |
| 2070, 2073 | `err n = (n+1)2^{−(n+1)}`, `loss n = 196nπ²` | Error por columna cerca de 0 y pérdida fuera. |
| 2130 | `exp(q·err n) ≤ 17/16` | Hipótesis que fuerza `n ≳ log₂ q` (inferido). |

Parámetros que **elige** el archivo: `b = max(0, −log(ρ/(2A)))` con `A = 32(mC+1)` y `r = min(½, √(ρ/(2D)))` con
`D = (32b+2)·2048·opConstant` (l. 386–393); `c = min(1/10000, e^{−b})` (l. 429); `s = βa/(2R²)` en Chernoff (l. 1663).
`n`, `m`, `ρ` no se fijan acá: en Part003 `rho = 1/(256e²)/17500` (Part003:92) y `m ≥ 20 log q` (Part003:820).

## 4. Cada `∀ᶠ`

Son **tres**, todos `∀ᶠ q : ℕ in atTop`, con la misma condición interna `∀ t, t ≤ q/(log q)³ → …`:

| Línea | Lema | Conclusión | Umbral efectivo (leído de la prueba) |
|---|---|---|---|
| 404 | `grid_asymptotic` (`c > 0`) | `(2(100000t+2))^t ≤ e^{cq/2}` | `log q ≥ 200004`, `log q ≥ 4/c`, `q > 0`. |
| 428 | `eventually_error` (`b`, `δ > 0`) | `errorRate t q b < δ` | el anterior con `c = min(10⁻⁴, e^{−b})`, más `q > −2 log(δ/3)/c`. |
| 461 | `eventually_good` | `P(¬Good b) < δ` | el de l. 428. |

Las demás apariciones de `Eventually` (l. 1267, 1491, 1640, 1642, 1712, 1713) son `Filter.Eventually.of_forall` o
filtros de medida/entorno dentro de pruebas de análisis: no son umbrales en `n`.

**Tamaño del umbral.** `log q ≥ 200004` es `q ≥ exp(200004)`: una sola exponencial con constante enorme, altura
`exp₁`. Con `c = min(10⁻⁴, e^{−b})` el segundo umbral es `log q ≥ 4·max(10⁴, e^{b})`, dominado por el primero salvo
que `b > log(50001) ≈ 10,8`. `b` sale de `choose_radius` con `ρ = rho` de Part003: inferido `b ≈ log(2A/ρ) ≈ 24`,
o sea `e^b ~ 10¹⁰` y umbral `log q ≳ 10¹¹`. **PARCIAL:** cuenta a mano, sin compilar, con `momentConstant` estimada.
En ningún caso sube de altura de torre: son constantes absolutas.

## 5. Dependencias

**Hacia atrás.** Importa sólo `Part001` (l. 1). Usa de Part001: `av` (1790), `diff` (1828), `entry` (1836),
`value` (1839), `form` (1701), `td` (1666), `small_ball` (1919), `mesh`/`point`/`grid_card` (1935–1945),
`annulus_of_grid` (2016), `upper_of_grid` (2030), `upper_homogeneous` (2155), `torus_support` (1759). De Part000:
`Bank.Word`, `Bank.delta` (393).

**Hacia adelante** (`grep -lw` en `Part0*.lean`):
- `eventually_good` → **Part003:837** (`eventually_rounded`: casi toda familia de palabras es `Bank.Rounded w m (4q/20000)`).
- `exists_aux` → **Part004:1263** (`ordinary`) y **Part004:1281** (`transfers`).
- `integral_extract` → **Part003:389**. `choose_radius` → Part003:824 (`eventual_lift`).
- `form_concentration`, `potential_strong`, `G_lip`, `mass_box`, `inside_lower`, `integral_nonzero`, `pointwise`,
  `F_bound`, `av_word`/`wordEquiv`, `eventually_error`, `opConstant`, `momentConstant` → sólo Part003.
- `concentration` aparece como palabra en Part006, 010, 028, 032, 035: **no verifiqué** que sea este lema
  (puede ser homónimo en otro namespace). `Good` de Part012/013 es otra definición (Part012:1215).
- Sin uso fuera de Part002: `exists_good`, `error_lt`, `active_bound`, `ratio_global`, `midpoint_integral` (internos).

Part002 es, en la práctica, **la biblioteca de Part003** (redondeo) más un lema para Part004 (transferencias).

## 6. Dónde se pierde cuantitativamente

1. **l. 404, ventana `t ≤ q/(log q)³`.** La unión sobre la red cuesta `exp(t(200004 + log q))` (l. 308) contra
   `exp(−cq)`. Hace falta `t·log q ≲ c·q`: alcanzaría `t ≤ c′q/log q`. El cubo regala `(log q)²`.
   La prueba lo usa para absorber las constantes: `2(200004 + log q) ≤ c(log q)³` (l. 421).
2. **l. 407, `log q ≥ 200004`.** Umbral `q ≥ e^{200004}`, puramente por `mesh = 100000t+1` y por la cota cruda
   `200004 ≤ e^{200004}` de l. 312. Es constante, no torre.
3. **l. 317/345, `N = 10¹⁰·2^h(h+1)`.** Factor `10¹⁰` y un `log t` (el `h+1`) sobre el óptimo `N ~ t`. El `h+1`
   viene de la misma unión sobre red con `log(mesh) ~ h`.
4. **l. 200, `e^{−q/10000}`** y **l. 244, `q/20000`**: la constante de anillo `1/20000` pasa a Part003 como
   `Rounded w m (4q/20000)`.
5. **l. 2130/2154, `exp(q·err n) ≤ 17/16`** con `err n = (n+1)2^{−(n+1)}`: obliga `n ≥ log₂ q + log₂log q + O(1)`,
   y por `8n ≤ m` (l. 1017) los coeficientes del redondeo son `|c_j| ≤ m ~ 8 log₂ q` (Part003 pide `m ≥ 20 log q`).
   Es una pérdida **logarítmica en el tamaño de los coeficientes**, no exponencial.
6. **l. 2017, `form_lip` con `R = √t`** y **l. 2053**: cola `exp(−βa²/(4t))`. Con `β = 14nπ²A` y `A ~ q/20000`
   da `exp(−c·n·q·a²/t)`: sólo sirve si `nq/t` es grande, coherente con `t ≤ q/(log q)³`.
7. **l. 1706, `mass_box`**: `mass ≥ (2a)^t e^{−C}` con `t a² < r²`, o sea `a < r/√t`: pérdida `(2r/√t)^t = e^{−Θ(t log t)}`
   en la masa de referencia. Es el único `t log t` en un exponente del archivo.

**No hay** factoriales, torres ni `exp` de `exp` en Part002. Las exponenciales son de una altura y en `q` o `t`
lineal. Los cuellos `exp₄` de la cabecera (`tilt_window`, `prior_density`, `pattern_uniform`) no están en este archivo.

## 7. Cambios baratos

1. **Exponente 3 → 2 en la ventana (l. 404): barato, pero hoy no rinde nada.** Reemplazar `(log q)^3` por
   `(log q)^2` exige sólo `2(200004 + log q) ≤ c(log q)²`, que vale para `log q ≥ max(200004, 6/c)` (inferido,
   cuenta de dos líneas en `grid_asymptotic`, l. 419–423). La firma se repite en Part001:1611 (`eventually_scale`)
   y en Part003:777, 822, 833, 872, 904. **Leído después:** `eventually_scale` consume la ventana sólo a través de
   condiciones lineales en `t` (`scale_tail`, Part001: `10⁶·t ≤ q`; `scale_outer`: `20000·t ≤ q·r²`), así que
   toleraría `t ≤ q/(log q)^{1+ε}`. **Pero la ventana no es cuello aguas abajo:** Part003 instancia
   `t = senders L ≈ L/(log L)^{24}` (l. 622) y `q = width L ≈ L/(log L)^8` (l. 635), o sea `t/q ≈ (log L)^{−16}`,
   y la prueba de `matrix` (Part003:~765) regala `(log L)^{13}` para llegar a `q/(log q)³`. Ensanchar la ventana
   sólo serviría si alguien baja antes el exponente 24 de `senders`; quién fija ese 24 está fuera de este archivo
   (ABIERTO para el mapa de Part003).
2. **Red más gruesa (l. 200, Part001:1935).** `mesh = 100000t+1` y la cota `200004 ≤ e^{200004}` (l. 312) fijan el
   umbral `q ≥ e^{200004}`. Reemplazar l. 312 por `log(2(100000t+2)) ≤ 13 + log t` baja el umbral a `log q ≥ ~13`
   sin tocar la red. Sólo afecta constantes, no la tasa; sirve si alguien quiere `c` explícita («calcular `c`» está
   en la lista de abiertos de la cabecera).
3. **`10¹⁰` en `exists_aux` (l. 317, 345).** Con el cambio 2, `error_lt` cierra con `q ≥ C₁·2^h(h+1)` y `C₁` del
   orden de `10000·(log(200004)+1) ~ 1,4·10⁵` (inferido). Baja la constante `K` de `ordinary`/`transfers` de Part004
   en unos cinco órdenes. De nuevo constante, no tasa.

Ninguno de los tres toca la altura de torre de la lectura candidata.

## Qué queda probado

Nada nuevo: es un mapa. Lo leído en la fuente está en §2–§5 con línea.

## Qué no

- No leí las pruebas de ~120 de los 158 teoremas; de ~86 sólo vi el nombre.
- Los valores numéricos de `momentConstant`, `opConstant`, `b` y los umbrales de §4 son cuentas a mano (PARCIAL).
- `eventually_scale` está en Part001:1611 (no en Part003): leí su enunciado y `scale_tail`/`scale_outer`, no su prueba.
- No verifiqué a qué `concentration` se refieren Part006/010/028/032/035.

## Primer paso que falla o falta

Ningún cambio de §7 toca la tasa: la ventana `q/(log q)³` de Part002 tiene 13 potencias de `log L` de holgura contra
los parámetros `senders`/`width` de Part003. Falta saber qué lema aguas abajo obliga al exponente 24 de `senders`.

## Siguiente paso concreto

En el mapa de Part003: rastrear quién consume `raw L 24`, `raw L 8` y `tol` (`(log)^{80}`, Part003:~619). Si el 24
viene de otro lado que de esta ventana (como parece), Part002 queda descartado como lugar donde atacar la tasa.

ESTADO: PARCIAL — mapa de lectura: 37 de 158 teoremas leídos con prueba, unos 35 más sólo por enunciado y el resto sólo por nombre; tres `∀ᶠ`, todos con `t ≤ q/(log q)³` y umbral de altura `exp₁`; el archivo no es cuello de la tasa.
